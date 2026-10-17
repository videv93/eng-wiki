---
title: "The Great K8S Migration, 2020"
company: "Reddit"
year: 2020
url: https://redditblog.com/2020/10/12/the-great-k8s-migration/
fulltext: true
---
**By Alice Wen (u/PineapplePizzaPlease) and Courtney Wang (u/wangofchung)**

Reddit just celebrated its 15th Cake Day! As with anything in its teenage years, behaviors and circumstances change. Reddit’s system architecture is no different. With more users throughout the years, we’ve hired more engineers, which translates to more deployments and more intricate codebases. By consolidating and evolving our Infrastructure to be consistent within Reddit, engineers are now able to abstract away some processes and focus primarily on their services, thanks to Kubernetes.

## Services Before Kubernetes

Let’s begin by going over the structure of service deployments outside of Kubernetes. These deployments run on VMs in EC2 Auto-Scaling Group, in which you can see a few components (see diagram above) that make up the service framework that developers use. 


The Application process handles all of the request/response and business-level logic of the service. In order to better utilize the CPU resources of EC2 VMs, we run multiple copies of Application servers, per VM, and manage them with [Einhorn](https://github.com/stripe/einhorn) to fulfill multiple requests.

Sidecar processes abstract the common dependencies that Reddit applications need – telemetry for sending metrics and event data, live configuration fetching for experiment coordination and secrets, and service discovery for managing service-to-service communications. These processes coordinate communication with shared systems that are accessible by all services. We manage service deployments in this model by using Terraform to declare the underlying AWS resources and Puppet to manage the bootstrapping of the service EC2 host from a shared base AMI.

There are a few other pieces not discussed here, but the key takeaway is that the sidecar model of deploying these dependencies keeps the application lightweight by focusing on a specific task and also allows for isolated development of other sidecars without impacting all services.

## Services on Kubernetes

Developers have grown to rely on the models from EC2-based deployments for their application, so maintaining these abstractions was critical when architecting a standard service workload on Kubernetes. The above shows what a standard service workload looks like. Another peek at the diagram and we can also see some dependencies and their communication with services outside of the Kubernetes cluster.

Each service runs in its own Namespace, allowing us to easily map team permissions for services that share an underlying cluster. The Kubernetes Deployment and ReplicaSet constructs mapped nicely to our previously understood notions of Auto-Scaling Groups. A ReplicaSet manages a set of Pods, where each pod runs one instance of the Application and some sidecars.

In EC2 VMs, all of the sidecars run alongside the Application. When re-architecting to Kubernetes, we wanted to rethink some of the colocation to make deployments more efficient where we could. One major consideration was the interface between some of the sidecars and the Application. In the first iteration, we opted to reduce the complexity of the workload configuration by running sidecars that needed shared underlying resources as containers within the same Pod. This enabled us to support simpler Kubernetes workload configurations for the first pass of service rollouts. Removing friction like Terraform and Puppet also made it much easier to deploy common services like metrics aggregators on a per-service level, allowing developers to specifically configure their metrics for our monitoring and alerting systems.

There’s a lot more that goes into how these workloads are defined and managed from an infrastructure perspective, so keep an eye out for future posts about this! For now, let’s dive into a case study for an internal Reddit service.

## A K8S Migration Story

In Reddit Ads, we have a backend service called Campaign Management (CM), which makes up a key part of our [Ads platform](https://ads.reddit.com/). On the Ads platform, advertisers can create and modify their campaigns. For historic reasons, the Reddit Ads system designs have stayed pretty distinct and isolated from consumer Reddit. So, when services on reddit.com transitioned to Kubernetes, Ads fell behind. However, to initiate the standardization of Kubernetes services in Ads, our  team decided to migrate CM onto Kubernetes, which also enabled us to leverage internal Infrastructure tools like [Starlark](https://github.com/bazelbuild/starlark) resource generation. We enlisted the help of teams all over Reddit to get the job done.

**Setup Components**

First, we needed to add components to our project to integrate with the new Kubernetes workflow, including:

1. Setting up a [container environment](https://docs.aws.amazon.com/AmazonECR/latest/userguide/Repositories.html) for the Application (using [Docker](https://www.docker.com/resources/what-container))
2. Configuring a [build and deployment system](https://spinnaker.io/concepts/) for deploying to a Kubernetes cluster
3. Writing Kubernetes resource definitions for the components CM would need

**Setting Up the Application Environment**

Reddit services default to run development and production containers with [Docker](https://www.docker.com/resources/what-container), and we save Docker images on an [Amazon EC2 Container Registry](https://aws.amazon.com/ecr/). For our CM migration, we configured our repo to push any docker images to the new ECR environment.

**Configuring the Deployment Process**

[Drone](https://docs.drone.io/) is Reddit’s [Continuous Integration (CI)](<https://www.atlassian.com/continuous-delivery/continuous-integration#:~:text=Continuous%20integration%20(CI)%20is%20the,new%20code's%20correctness%20before%20integration.>) system. Drone uploads resources for deployments and prompt downstream events. In our service’s Drone configuration file, we defined actions and events that should be triggered. For instance, when someone commits to the repository, Drone runs the linter and executes tests.

The actual deployment pipeline configuration is detailed in a [Starlark](https://github.com/bazelbuild/starlark) file. This pipeline file tells Spinnaker where and how to connect Kubernetes resources during a deployment.

**Add K8S Resource Generation**

In order to run on Kubernetes, we transformed the application into a [Kubernetes workload](https://kubernetes.io/docs/concepts/workloads/). This is where we declared sidecars, jobs, consumers, autoscaling numbers, and other application resources and requirements for our environments. Before this service migration, each Kubernetes service consisted of a [helm chart](https://kubernetes.io/blog/2016/10/helm-charts-making-it-simple-to-package-and-deploy-apps-on-kubernetes/) that defined the service workload, which was tedious to understand and update for minor changes. Coincidentally, at the time of our migration, Reddit Infrastructure was in its early stages of adopting an automatic resource generator known as [Starlark](https://github.com/bazelbuild/starlark). Starlark allowed us to easily and Pythonicly define our Kubernetes YAML in a manifest file.

**Connecting Existing Services**

The CM service talks with many other services in the Reddit ecosystem:

- Ads API which is our ads platform routing middleman
- Billing which sends out invoices and bills advertisers’ funding instruments
- Ads Serving which selects ads to show to users
- Ads Reporting which reports on how campaigns are performing

Because the CM service was live in production, we updated all connection paths, in real time, to point to this new K8S service. The Ads platform spans different teams and environments, so we had to account for Kubernetes services in same and different clusters, service discovery for services that were still on a legacy environment, and finally [cron jobs](https://en.wikipedia.org/wiki/Cron). This was no stress-free feat.

The first service we decided to migrate was our Ads API. Because our team worked directly with it and had permissions, we could access the cluster to view logs, and perform other kubernetes commands from it. Unfortunately, during this migration, we did run into a snafu where the service discovery was not set correctly since the Ads API was on a different cluster than where CM is deployed to, but we reverted and deployed a fix within minutes. With the Ads API migrated over, we decided to migrate billing next.

From the CM – API migration, we learned that we should try hitting a CM endpoint from the receiving service to confirm that the connection is discoverable. As the API and billing services are served from the same clusters, we could easily replicate the previous process. Hence, we looped in a Billing Team member who successfully hit an endpoint and we seamlessly connected them to the new K8S CM service.

To migrate the Ads Serving and Reporting jobs, we collaborated with Ads Infra to configure and determine the correct host and ports to expose for CM. This task was tricky because our team was not familiar with ads-specific infrastructure, let alone with other team’s code which is written in different programming languages. Deciphering new-to-us codebases and where to make our changes was challenging in itself. Then, we had to figure out how to deploy the changes without taking down the ads serving pipeline. Fortunately, we worked with relevant service owners and devised a plan, which included saving the job configurations before and after our changes, so we could easily revert if needed.

It truly takes a village. Throughout this entire migration, we received help from main Infra, Ads Infra, Ads Serving, and the Billing teams. Without these cross-team conversations and check ins, we could have experienced longer downtimes and considerable monetary consequences.

## What’s Next

A major advantage of Kubernetes is abstracting away parts of a system for an engineer. As Reddit operates more services on Kubernetes, each service owner will be able to more efficiently work and debug their code on their own. In the near future, we hope to see all other web services at Reddit adopt and run on this shared platform.

## Extra Credit

For more insight on the Evolution of Code Deploys pre-K8S, check out this [blog post](https://redditblog.com/2017/06/02/the-evolution-of-code-deploys-at-reddit/).

**Special Thanks To…**

*Chisom Igwe for Kubernetes and infrastructure configuration help during the CM migration, Jayme Howard from Ads Infrastructure for Ads specific systems knowledge, and Braden Groom for answering questions about Campaign Management and being a wonderful mentor.*
