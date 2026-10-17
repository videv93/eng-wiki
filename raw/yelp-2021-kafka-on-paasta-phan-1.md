---
title: "Kafka on PaaSTA: Running Kafka on Kubernetes at Yelp (Part One)"
company: "Yelp"
year: 2021
url: https://engineeringblog.yelp.com/2021/12/kafka-on-paasta-part-one.html
fulltext: true
---
# Kafka on PaaSTA: Running Kafka on Kubernetes at Yelp (Part 1 - Architecture)

- 
        
  Lennart Rudolph, Software Engineer
- Dec 15, 2021

Yelp’s [Kafka](https://kafka.apache.org/) infrastructure ingests tens of billions of messages each day to facilitate data driven decisions and power business-critical pipelines and services. We have recently made some improvements to our Kafka deployment architecture by running some of our clusters on [PaaSTA](https://engineeringblog.yelp.com/2015/11/introducing-paasta-an-open-platform-as-a-service.html), Yelp’s own Platform as a Service. Our [Kubernetes](https://kubernetes.io/) (k8s) based deployment leverages a custom Kubernetes [operator](https://kubernetes.io/docs/concepts/extend-kubernetes/operator/) for Kafka, as well as [Cruise Control](https://github.com/linkedin/cruise-control) for lifecycle management.

## Architectural Motivations and Improvements

In the past, all of our Kafka clusters ran on dedicated [EC2](https://aws.amazon.com/pm/ec2/) instances on AWS. Kafka was deployed directly on these hosts and configuration management was highly reliant on our centralized [Puppet](https://puppet.com/) repository. The deployment model was somewhat cumbersome and creating a new cluster took over two hours on average. We set out to develop a new deployment model with the following goals in mind:

- Reduce the dependency on slow Puppet runs.
- Promote adoption of PaaSTA internally and leverage its CLI tools to improve productivity.
- Improve maintainability of our lifecycle management system.
- Simplify the process of performing OS host level upgrades and Kafka version upgrades.
- Streamline the creation of new Kafka clusters (aligned with how we deploy services).
- Expedite broker decommissions and simplify recovery process when hosts fail. Having the ability to re-attach EBS volumes also allows us to avoid unnecessarily consuming network resources, which helps save money.

Yelp had previously developed practices for running [stateful applications](https://kubernetes.io/docs/tutorials/stateful-application/) on Kubernetes (e.g. [Cassandra on PaaSTA](https://engineeringblog.yelp.com/2020/11/orchestrating-cassandra-on-kubernetes-with-operators.html) and [Flink on PaaSTA](https://engineeringblog.yelp.com/2020/10/flink-on-paasta.html)), so PaaSTA was a natural choice for this use case.

The new deployment architecture leverages PaaSTA pools–or groups of hosts–for its underlying infrastructure. Kafka broker [pods](https://kubernetes.io/docs/concepts/workloads/pods/) are scheduled on Kubernetes [nodes](https://kubernetes.io/docs/concepts/architecture/nodes/) in these pools, and the broker pods have detachable [EBS](https://aws.amazon.com/ebs/) volumes. Two key components of the new architecture are the Kafka operator and Cruise Control, both of which we will describe in more detail later. We deploy instances of our in-house Kafka Kubernetes operator and various sidecar services on PaaSTA, and one instance of Cruise Control is also deployed on PaaSTA for each Kafka cluster.

Two crucial distinctions between the new architecture and the old architecture are that Kafka now runs within a [Docker](https://www.docker.com/) container, and our configuration management approach no longer relies on Puppet. Configuration management is now in accord with the PaaSTA-based configuration management solution in which [Jenkins](https://www.jenkins.io/) propagates YAML file changes whenever they are committed to our service config repository. As a result of this architectural overhaul, we’re now able to leverage existing PaaSTA CLI tooling to see the status of clusters, read logs, and restart clusters. Another major benefit is that we’re now able to provision new Kafka clusters by providing the requisite configuration (see below), and this approach has allowed us to *halve the time taken* to deploy a new Kafka cluster from scratch.

## The New Architecture in Detail

One primary component of the new architecture is the Kafka Kubernetes operator which helps us manage the state of the Kafka cluster. While we still rely on external [ZooKeeper](https://zookeeper.apache.org/) clusters to maintain cluster metadata, message data is still persisted to the disks of Kafka brokers. Since Kafka consumers rely on persistent storage to be able to retrieve this data, Kafka is considered a stateful application in the context of Kubernetes. Kubernetes natively exposes abstractions for managing stateful applications (e.g. [StatefulSets](https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/)), but Kubernetes has no notion of Kafka-specific constructs by default. As such, we needed additional functionality beyond that of the standard Kubernetes API to maintain our instances. In the parlance of Kubernetes, an *operator* is a custom controller which allows us to expose this application-specific functionality.

The operator is in charge of establishing when Kubernetes needs to perform an action on the cluster. It has a reconcile loop in which it observes the state of custom cluster resources and reconciles any discrepancies by interacting with the Kubernetes API and by calling APIs exposed by another key architectural component: Cruise Control.

[Cruise Control](https://github.com/linkedin/cruise-control) is an open-source Kafka cluster management system developed by LinkedIn. Its goal is to reduce the overhead associated with maintaining large Kafka clusters. Each Kafka cluster has its own dedicated instance of Cruise Control, and each cluster’s operator interacts with its Cruise Control instance to perform lifecycle management operations such as checking the health of the cluster, rebalancing topic partitions and adding/removing brokers.

The paradigm used by Cruise Control is in many ways similar to the one used by the operator. Cruise Control monitors the state of the Kafka cluster, generates an internal model, scans for anomalous goal violations, and attempts to resolve any observed anomalies. It exposes APIs for various administrative tasks and the aforementioned lifecycle management operations. These APIs serve as a replacement for our prior ad hoc lifecycle management implementations which we used for EC2-backed brokers to perform conditional rebalance operations or interact with AWS resources like [SNS](https://aws.amazon.com/sns) and [SQS](https://aws.amazon.com/sqs/). Consolidating these into one service has helped to simplify our lifecycle management stack.

Putting these components together, we arrive at a cluster architecture in which we define a Custom Resource Definition (CRD) through our internal config management system and couple it with a custom Kafka Docker image. The Kafka Kubernetes operator uses the config, CRD, and the Docker image in its interaction with the Kubernetes API to generate a KafkaCluster Custom Resource on a Kubernetes master. This allows us to schedule Kafka pods on Kubernetes nodes, and the operator oversees and maintains the health of the cluster through both the Kubernetes API and the APIs exposed by the Cruise Control service. Humans can observe the cluster and interact with it through the Cruise Control UI or PaaSTA CLI tools.

Finally, we’d like to illustrate the overall flow of operations with an example scenario. Consider the case of scaling down the size of the cluster by removing a broker. A developer updates the cluster’s config and decrements the broker count, which in turn updates the Kafka cluster’s CRD. As part of the reconcile loop the operator recognizes that the desired cluster state differs from the actual state represented in the StatefulSet, so it asks Cruise Control to remove a broker. Information about the removal task is returned by the Cruise Control API, and the operator annotates the decommissioning pod with metadata about this task. While Cruise Control performs the process of moving partitions away from the broker to be decommissioned, the operator routinely checks the status of the decommission by issuing requests to Cruise Control. Once the task is marked as completed, the operator removes the pod and the internal state of the cluster spec has been reconciled.

## What comes next?

After designing this architecture we built tooling and constructed a process for seamlessly migrating Kafka clusters from EC2 to PaaSTA. As of this post we have migrated many of our clusters to PaaSTA, and we’ve deployed new clusters using the architecture detailed here. We’re also continuing to tune our hardware selection to accommodate different attributes of our clusters. Stay tuned for another installation in this series where we will share our migration process!

## Acknowledgements

Many thanks to Mohammad Haseeb for contributing to the architecture and implementation of this work, as well as for providing the architecture figures. I would also like to thank Brian Sang and Flavien Raynaud for their many contributions to this project. Finally, I’d like to thank Blake Larkin, Catlyn Kong, Eric Hernandez, Landon Sterk, Mohammad Haseeb, Riya Charaya, and Ryan Irwin for their insightful review comments and guidance in writing this post.

### Principal Platform Software Engineer (Data Streams) at Yelp

Want to build next-generation streaming data infrastructure?

[View Job](https://www.yelp.careers/us/en/job/a04be5e0-7421-48c7-8a4a-9c02b9c758cd/Principal-Platform-Software-Engineer-Data-Streams-Remote?lever-source=engineering_blog)
