---
title: "Evolving Reddit's ML Model Deployment and Serving Architecture"
company: "Reddit"
year: 2021
url: https://www.reddit.com/r/RedditEng/comments/q14tsw/evolving_reddits_ml_model_deployment_and_serving/
fulltext: true
---
# Evolving Reddit’s ML Model Deployment and Serving Architecture

*Written by Garrett Hoffman*

**Background**

Reddit’s machine learning systems serve thousands of online inference requests per second to power personalized experiences for users across product surface areas such as feeds, video, push notifications and email.

As ML at Reddit has grown over the last few years — both in terms of the prevalence of ML within the product and the number of Machine Learning Engineers and Data Scientists working on ML to deploy more complex models — it has become apparent that some of our existing machine learning systems and infrastructure were failing to adequately scale to address the evolving needs of of company.

We decided it was time for a redesign and wanted to share that journey with you! In this blog we will introduce the legacy architecture for ML model deployment and serving, dive deep into the limitations of that system, discuss the goals we aimed to achieve with our redesign, and go through the resulting architecture of the redesigned system.

**Legacy Minsky / Gazette Architecture**

Minsky is an internal [baseplate.py](https://github.com/reddit/baseplate.py) (Reddit’s python web services framework) thrift service owned by Reddit’s Machine Learning team that serves data or derivations of data related to content relevance heuristics — such as similarity between subreddits, a subreddits topic or a users propensity for a given subreddit — from various data stores such as Cassandra or in process caches. Clients of Minsky use this data to improve Redditor’s experiences with the most relevant content. Over the last few years a set of new ML capabilities, referred to as Gazette, were built into Minsky. [Gazette is responsible for serving ML model inferences for personalization tasks along with configuration based schema resolution and feature fetching / transformation](https://www.reddit.com/r/RedditEng/comments/neknjg/evolving_beyond_100_billion_recommendations_a_day/).

Minsky / Gazette is deployed on legacy Reddit infrastructure using puppet managed server bootstrapping and deployment rollouts managed by an internal tool called [rollingpin](https://github.com/reddit/rollingpin). Application instances are deployed across a cluster of EC2 instances managed by an autoscaling group with 4 instances of the Minsky / Gazette thrift server launched on each instance within independent processes. Einhorn is then used to load balance requests from clients across the 4 Minsky / Gazette processes. There is no virtualization between the instances of Minsky / Gazette on a single EC2 instance so all instances share the same CPU and RAM.


ML Models are deployed as embedded model classes inside of the Minsky / Gazette application server. When adding a new model a MLEs must perform a fairly manual and somewhat toil filled process and ultimately contribute application code to download the model, load it into memory at application start time, update relevant data schemas and implement the model class that transforms and marshals data. Models are deployed in a monolithic fashion — all models are deployed across all instances of Minsky / Gazette across all EC2 instances in the cluster.

Model features are either passed in the request or fetched from one or more of our feature stores — Cassandra or Memcached. Minsky / Gazette leverages mcrouter to reduce tail latency for some features by deploying a local instance of memcached on each EC2 instance in the cluster that all 4 Minsky / Gazette instances can utilize for short lived local caching of feature data.

While this system has enabled us to successfully scale ML inference serving and make a meaningful impact in applying ML to Popular, Home Feed, Video, Push Notifications and Email, the current system imposes a considerable amount of limitations:

*Performance*

By building Gazette into Minsky we have CPU intensive ML Inference endpoints co-located with simple IO intensive data access endpoints. Because of this request volume to ML inference endpoints can degrade the performance of other RPCs in Minsky due to prolonged wait times for context switching / event loop thrash.

Additionally, ML models are deployed across multiple application instances running on the same host with no virtualization between them. meaning they share CPU cores. Models can benefit from concurrency across multiple cores, however, multiple models running on the same hardware contend for these resources and we can’t fully leverage the parallelism that our ML libraries provide for us to achieve greater performance.

*Scalability*

Because all models are deployed across all instances the complexity — often correlated to the size of models — of the models we can deploy is severely limited. All models must fit in RAM meaning we need a lot of very very large instances to deploy large models.

Additionally, some models serve more traffic than others but these models are not independently scalable since all models are replicated across all instances.

*Maintainability / Developer Experience*

Since all models are embedded in the application server all model dependencies are shared. In order for newer models to leverage new library versions or new frameworks we must ensure backwards compatibility for all existing models.

Because adding new models requires contributing new application code it can lead to bespoke implementations across different models that actually do the same thing. This leads to leaks in some of our abstractions and creates more opportunities to introduce bugs.

*Reliability*

Because models are deployed in the same process, an exception in a single model will crash the entire application and can have an impact across all models. This puts additional risk around the deployment of new models.

Additionally, the fact that deploys are rolled out using Reddit’s legacy puppet infrastructure means that new code is rolled out to a static pool of hosts. This can sometimes lead to some hard to debug roll out issues.

*Observability*

Because models are all deployed within the same application it can sometimes be complex or difficult to clearly understand the “model state” — that is, the state of what is expected to be deployed vs. what has actually been deployed.

**Redesign Goals**

The goal of the redesign was to modernize our ML Inference serving systems in order to

- Improve the scalability of the system
- Deploy more complex models
- Have the ability to better optimize individual model performance
- Improve reliability and observability of the system and model deployments
- Improve the developer experience by distinguishing model deployment code from ML platform code

We aimed to achieve this by

- Separating out the ML Inference related RPCs (“Gazette”) from Minsky into a separate service deployed with Reddit’s kubernetes infrastructure
- Deploying models as distributed pools running as isolated deployment such that each model can run in its own process, be provisioned with isolated resources and be independently scalable
- Refactoring the ML Inference APIs to have a stronger abstraction, be uniform across clients and be isolated from any client specific business logic.

**Gazette Inference Service**

What resulted from our re-design is *Gazette Inference Service* — the first of many new ML systems that we are currently working on that will be part of the broader Gazette ML Platform ecosystem.

Gazette Inference Service is a [baseplate.go](https://pkg.go.dev/github.com/reddit/baseplate.go) (Reddit’s golang web services framework) thrift service whose single responsibility is serving ML inference requests to it’s clients. It is deployed with Reddit’s modern kubernetes infrastructure.

The service has a single endpoint, *Predict*, that all clients send requests against. These requests indicate the model name and version to perform inference with, the list of records to perform inference on and any features that need to be passed with the request. Once the request is received, Gazette Inference Service will resolve the schema of the model based on its local schema registry and fetch any necessary features from our data stores.

In order to preserve the performance optimization we got in the previous system from local caching of feature data we deploy a memcached daemonset in order to have a node local cache on each kubernetes node that can be used by all Gazette Inference Service pods on that node. With standard kubernetes networking, requests from the model server to the memcached daemonset would not be guaranteed to be sent to the instance running on the local node. However, working with our SRE we enabled topological aware routing on the daemonset which means that if possible, requests will be routed to pods on the same node.

Once features are fetched, our records and features are transformed into a *FeatureFrame* — our thrift representation of a data table. Now, instead of performing inference in the same process like we did previously within Minsky / Gazette, Gazette Inference Service routes inference requests to a remote Model Server Pool that is serving the model specified in the request.

A model server pool is an instantiation of a baseplate.py thrift service that wraps a specified model. For version one of Gazette Inference Service we currently only support deploying Tensorflow savedmodel artifacts, however, we are already working on support for additional frameworks. This model server application is not deployed directly, but is instead containerized with docker and packaged for deployment on kubernetes using helm. A MLE can deploy a new model server by simply committing a model configuration file to the Gazette Inference Service codebase. This configuration specifies metadata about the model, the path of the model artifact the MLE wishes to deploy, the model schema which includes things like default values and the data source of the feature, what image version of the model server the MLE wishes to use, and configuration for resources allocation and autoscaling. Gazette Inference Service uses these same configuration files to build its internal model and schema registries.


Overall the redesign and the resulting Gazette Inference Service addresses all of the limitations imposed by the previous system which were identified above:

*Performance*

Now that ML Inference has been ripped out of Minsky there is no longer event loop thrash in Minsky from the competing CPU and IO bound workloads of ML inference and data fetching — maximizing the performance of the non ML inference endpoints remaining in Minsky.

With the distributed model server pools ML model resources are completely isolated and no longer contend with each other, allowing ML models to fully utilize all of their allocated resources. While the distributed model pools introduce an additional network hop into the system we mitigate this by enabling the same topology aware network routing on our model server deployments that we used for the local memcached daemonset.

As an added bonus, because the new service is written in go we will get better overall performance from our server as go is much better at handling concurrency.

*Scalability*

Because all models are now deployed as independent deployments on kubernetes we have the ability to allocate resources independently. We can also allocate arbitrarily large amounts of RAM, potentially even deploying one model on an entire kubernetes node if necessary.

Additionally, the model isolation we get from the remote model server pools and kubernetes enables us to scale models that receive different amounts of traffic independently and automatically.

*Maintainability / Developer Experience*

The dependency issues we have by deploying multiple models in a single process is resolved by the isolation of models via the model server pool and the ability to version the model server image as dependencies are updated.

The developer experience for MLEs deploying models on Gazette is now vastly improved. There is a complete distinction between ML platform systems and code to build on top of those systems. Developers deploying models no longer need to write application code within the system in order to do so.

*Reliability*

Isolated model server pool deployments also address models to be fault tolerant to crashes in other models. Deploying a new model should introduce no marginal risk to the existing set of deployed models.

Additionally, now that we are on kubernetes we no longer need to worry about rollout issues associated with our legacy puppet infrastructure.

*Observability*

Finally, model state is now completely observable through the new system. First, the model configuration files represent the desired deployed state of models. Additionally, the actual deployed model state is more observable as it is no longer internal to a single application but is rather the kubernetes state associated with all current model deployments which is easily viable through kubernetes tooling.

**What’s Next for Gazette**

We are currently in the process of migrating all existing models out of Minsky and into Gazette Inference Service as well as spinning up some new models with new internal partners like our Safety team. As we continue to iterate on Gazette Inference Service we are looking to support new frameworks and decouple model server deployments from Inference Service deployments via remote model and schema registries.

At the same time the team is actively developing additional components of the broader Gazette ML Platform ecosystem. We are building out more robust systems for self service ML model training. We are redesigning our ML feature pipelines, storage and serving architectures to scale to 1 billion users. Among all of this new development we are collaborating internally and externally to build the automation and integration between all of these components to provide the best experience possible for MLEs and DSs doing ML at Reddit.

If you’d like to be part of building the future of ML at Reddit or developing incredible ML driven user experiences for Redditors, we are hiring! Check out our careers page, [here](https://www.redditinc.com/careers)!
