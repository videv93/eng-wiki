---
title: "Scaling Production Globally - Solving observability problems for developers (Part-2)"
company: "Achievers"
year: 2022
url: https://achievers.engineering/scaling-production-globally-solving-observability-problems-for-developers-part-2-b5416ce5eb8a
fulltext: true
---
# **Scaling Production Globally**: Solving observability problems for developers (Part-2)

[Running a multi-region Kubernetes service mesh](/scaling-production-globally-service-mesh-face-lift-part-1-30ad6d393d04) brings extra complexity for SRE and developers. Running in a single region has a lot of data alone, but what if you need to scale your platform globally? How do you make sense of all this distributed data? Is it all needed? Most importantly, how do you use the data to solve problems for engineers? At [Achievers](https://achievers.com) we use [New Relic](https://newrelic.com/) as our single pane of glass, to get a bird’s eye view of our global distributed platform.

In this article, I will walk through which [Istio](https://istio.io/) data to use, and what we can do with all these metrics.

# Metrics

## So much data, where do I get started?

I often get frustrated when reviewing new metrics for the first time. 

So many numbers, and often I have a strong internal debate on how to represent data. If you are running Istio, you most likely have [Prometheus metrics](https://docs.newrelic.com/docs/infrastructure/prometheus-integrations/install-configure-openmetrics/install-update-or-uninstall-your-prometheus-openmetrics-integration/) turned on, but may not know *where to begin*. Here is a list of some of the key metrics our team used to get us started with alerting and monitoring Istio:

- The [**counter metric**](https://prometheus.io/docs/concepts/metric_types/) **—** **istio_requests_total**
 
Measures the total number of requests handled by an Istio proxy.
- The [**distribution metric**](https://prometheus.io/docs/practices/histograms/) **—** **istio_request_duration_milliseconds**
 
Measures the time it takes for the Istio proxy to process requests.
- The [**distribution metric**](https://prometheus.io/docs/practices/histograms/) **—** **istio_request_bytes /** i**stio_response_bytes**
 
Measures request and response body sizes.

We use these mostly for troubleshooting and understanding how our platform is operating. You can track where requests are going and coming from, if they are successful or slow, traffic volume, and if requests cross clusters.

The addition of [filters](https://istio.io/latest/docs/reference/config/metrics) can help you further narrow down results. Cross-cluster monitoring means you need to stay on top of upstream and downstream services, along with the added complexity of source and destination clusters. Here are a few of the common filters which help us monitor traffic across our service mesh:

- `reporter`
- `source_workload` / `destination_workload`
- `source_cluster` / `destination_cluster`
- `clusterName`

If your team is planning on monitoring the [4 Golden Signals](https://sre.google/sre-book/monitoring-distributed-systems/) like us, I recommend starting with tracking availability and latency within your mesh.

## Availability

Availability is a great place to begin because it shows the fraction of the time that a service responds successfully. Using *istio\_requests\_total* you can get a lot of useful information, importantly error rate or traffic throughput. This example NRQL query can be used to determine the success rate of a simple HTTP service:

*FROM Metric SELECT percentage(sum(istio\_requests\_total),  WHERE response\_code in ('200') as 'Success rate (%)') WHERE reporter = 'destination' AND namespaceName = 'appName' AND istio\_requests\_total !=0*


## Latency

Using *istio\_request\_duration\_milliseconds\_sum,* we can trace how long it takes a service to return a response from a request. Latency can be useful when troubleshooting overall performance problems upstream, downstream or between services. In this example, the key is to filter based on your service name and clusterName to understand if one cluster is experiencing more latency than others.

*FROM Metric  SELECT (rate(sum(istio\_request\_duration\_milliseconds\_sum), 1 minute) / rate(sum(istio\_request\_duration\_milliseconds\_count), 1 minute)) AS 'Milliseconds'  WHERE reporter = 'destination' AND namespaceName = 'appName' FACET* 

***clusterName*** 
*TIMESERIES*

## Cross-Region

[Istio locality](https://istio.io/latest/docs/tasks/traffic-management/locality-load-balancing/failover/) allows for failover to another region if there is a service failure, or extra resources are required to process requests. Having a single pane of glass can easily spot issues across clusters by filtering on \`*destination\_cluster*\` and \`*source\_cluster*\`. Having metrics from all your clusters in a central location will help improve global visualization and resolve problems quicker.

## Are all Istio Metrics needed?

Achievers uses a mix of a local Istio Prometheus instance and [sends select metrics to New Relic](https://docs.newrelic.com/docs/infrastructure/prometheus-integrations/get-started/send-prometheus-metric-data-new-relic/). *Don’t completely turn off unused metrics*. This data may be useful for local troubleshooting, but may not be needed centrally in your observability provider. Istio can generate a lot of data and you should omit unused metrics from leaving the cluster to save on cost. I recommend you review the metrics you are using and *reduce the sample rate* in non-production environments to cut down on high ingest.

Just because our developers use New Relic for everyday monitoring, doesn’t mean we can’t use out-of-the-box Istio observability tools as well.

# What can we do with the data we send?

Once you have your data and some example queries, you can start *solving problems for your developers*. The SRE team began compiling a list of topics we wanted to solve for our engineers:

- Everyday Observability (Monitoring/Alerting and Dashboards)
- Service Level Management (SLO/SLI Tracking)
- Deployment Confidence (Canary with analysis)

## Everyday observability

Today engineers at Achievers are using New Relic constantly. When we first started deploying microservices, teams didn't know where to begin with observability.

The SRE team gives developers a per-service auto-generated dashboard as part of our self-service tool ([Abattoir](/enter-the-abattoir-ee5e2019f0b3)). This includes standard metrics to monitor for high error rates, error logs, and pod failures, but also a dedicated Istio page. Following the [*4 Golden Signals*](https://sre.google/sre-book/monitoring-distributed-systems/) may be a good starting point for you and your team to create some default alerts or dashboards.

As a developer, I want to move fast. Automate everything. Seeing that our feature teams were ramping up, the SRE team wanted to make observability as easy as we could for developers by automating everything. Most services could be set with a standard set of default alerts based on the golden signals. Often you can guess what your workloads may look like in production. Realistically you may not know until you are actually running in production. [Using this method of sensible defaults](/enter-the-abattoir-ee5e2019f0b3), engineers can move into production quickly with a standard set of monitoring and alerting. A developer has the option to disable the defaults or write a custom policy.

[In the first part of this series, I talk about how we struggled with nodejs applications failing to gracefully shut down after receiving a SIGTERM from Kubernetes](/scaling-production-globally-service-mesh-face-lift-part-1-30ad6d393d04). When the team first noticed this issue, the default dashboards lead engineers to the problem. Using Istio logs and metrics we were able to correlate patterns which pointed us to *503 UC upstream\_reset\_before\_response\_started Istio is on the network layer, and APM is application only*. APM is great, but it could miss issues caused on the network such as a [Kubernetes SIGTERM not making its way down to a child process](https://hackernoon.com/graceful-shutdown-in-nodejs-2f8f59d1c357) prematurely killing connections.

`SELECT reporter, response_code, response_flags` 

FROM Metric 

WHERE response\_code like '5%' 

AND namespaceName = 'appName


No one wants to be scrambling in the middle of the night to solve a production issue. Default dashboards lead to quicker resolution times and can get new features into production faster. Engineers can get a deeper understanding of their microservice and can better visualize patterns centrally.

## Service Level Management

At Achievers, the SRE teams had always been solely on call for the reliability of the platform. Now that engineers own their services in production, they also have a hand in maintaining the steady state for the applications they write. We needed a tool to consolidate our data, and visually represent goals we can track over time.

“Everyone owns reliability, **not solely the SRE Team.**”

— Stefan Kolesnikowicz, Principal Site Reliability Engineer


New Relic already has all of this data, so it only made sense for us to use the [Service Level Management](https://docs.newrelic.com/docs/service-level-management/intro-slm/) feature. Setting a Service Level Objective(SLO) in New Relic allows for tracking success and failures using Service Level Indicator(SLI) and error budgets. I suggest starting services with an **availability** objective first, as it is probably the most impactful metric to clients. If users are not able to successfully visit the service in question, this will severely impact their experience.

Latency is another great SLO to capture.

Often product owners don’t understand why specific maintenance items needed to be prioritized in sprints. Service Level Management gives the ability to visualize the impact of bugs while tracking the reliability of a microservice over time. Product owners have a stake in setting a services SLO. They must agree to slow down or halt feature development if their service level objectives are not being met. Having a dashboard to visualize the indicators and trends can be helpful to get everyone on the same page about reliability.

The adoption of SLOs has been a great next chapter for Achievers engineering. Developers now work in sync with product owners to plan better based on service level objectives.

## Deployment Confidence

Ten years ago I thought “Testing in production” would end in disaster. Now, I highly encourage it. No matter how hard you try, you will never be able to fully mock production traffic. How do we ensure new code doesn’t introduce risk into the platform?

Canary deployments allow for *releasing new code to a subset of users or servers, often directly in production***.** Automatic rollbacks are triggered if your canary begins to see problems. Considering the metric data for Istio was already being ingested, we wanted ArgoCD and New Relic to drive our progressive delivery.

Using the [ArgoCD New Relic Rollout integration](https://argoproj.github.io/argo-rollouts/analysis/newrelic/), we can query New Relic to determine if an application's deployment has introduced errors. Our developers can select from a library of predefined ArgoCD *ClusterAnalysisTemplate* files, or create a custom template to do their canary analysis.

You can take this one step further and leverage [Istio’s traffic shaping](https://istio.io/latest/docs/concepts/traffic-management/) for network-based canaries to get more granular. Canary deployments are just one tool in our toolbox to increase our confidence in code.

# Conclusion

Overall observability in a distributed platform can be difficult, especially when looking at new metrics for the first time. With the help of the 4 Golden signals and automation, our developers can quickly go into production feeling good they have default monitoring and alerting out-of-the-box. Reliability is owned by everyone today. SRE, product owners and developers need to be aligned on SLOs goals. New Relic has been great for Achievers to easily aggregate data and visualize it centrally for all stakeholders.

Whether it's in the form of tracking SLOs, canary deployments analysis, or everyday observability, Istio and New Relic have helped us solve many problems for the Achievers engineering teams. The complexity of a multi-cluster service mesh means centralized observability data is even more critical to the success of a distributed platform.

Please comment below with any questions you may have, or what your experience with multi-cluster Istio observability has been like. 

We would love to hear from you.

**Future stack 2022 presentation video coming soon.**
