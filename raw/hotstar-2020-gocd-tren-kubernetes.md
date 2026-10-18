---
title: "GoCD on Kubernetes"
company: "Disney Hotstar"
year: 2020
url: https://blog.hotstar.com/gocd-on-kubernetes-a4d90212d5f4
fulltext: true
---
# GoCD on Kubernetes

[Jul 14, 2020](/gocd-on-kubernetes-a4d90212d5f4?source=post_page-----a4d90212d5f4--------------------------------)· 6 min read

Automation plays a vital role in ensuring we can release software repeatably and reliably. One of the main goal of the Platform Team at Hotstar is to automate every manual intervention currently being done as part of the deployment process. Automate every step involved right from the moment the code gets merged to trunk, till deploying to production.

To achieve this goal, not just our codebase had to be version controlled, but everything required for the entire process, deployment scripts, infrastructure and application configuration, had to be tracked. This task may look simple, but gets complex as one starts building, especially when there’s a diverse set of tools being used. So we broke this problem down to smaller steps and started working on these steps, one at a time.

## Choice of a good tool

Although Jenkins served the purpose of being a good CI tool, it did not give better visibility to track changes which were flowing across stages or environments. We had to configure our pipelines with version parameters to achieve the ability of rollbacks, which caused confusion as to what is actually deployed. This does not imply that Jenkins is a bad tool, Jenkins has a vast eco-system with numerous plugins built to serve many of the issues we faced, but our requirements from a CI/CD tool was different from what Jenkins had to offer.

So our first step was to evaluate a Continuous Delivery tool which would give us the ability to track changes done by a developer and to track these changes as they flow across build, configure and deploy stages.

**GoCD to rescue**


With GoCD, the shift in perspective was that the deployment job is no longer just a script but also versioned in the form of pipeline instance counter, which meant that there’s always a one-to-one mapping between the artifact version and the pipeline. Gone are the days where one had to note down the production version somewhere in a wiki or ticket. This was made possible because of the fundamentals around which the [GoCD](https://www.gocd.org/) was designed, treating *Pipelines* as first class citizens was exactly what we were looking for. The *value stream mapping* ability of the GoCD allows one to track any upstream changes that has an impact on the current pipeline, allowing one to easily identify the issue when a pipeline fails. ***Elastic Agents*** was another bonus point, as that gave us the ability to spin agents as and when required, instead of keeping the agents running all the time.

## Setting up the GoCD

The next task in hand was to set-up GoCD on Kubernetes. This involved integration between various tools and frameworks, majorly between Kubernetes, [Vault](https://www.hashicorp.com/products/vault/) and GoCD. We used Vault to store all our credentials and application configurations and they were to be made available at the time of deployment.

**Configure Kubernetes backend in Vault**


We configured [Vault](https://www.hashicorp.com/products/vault) as recommended in this official [article](https://www.hashicorp.com/blog/codifying-vault-policies-and-configuration), so our entire rules and polices were driven through code and secrets being backed up in [Consul](https://www.hashicorp.com/products/consul). We also enabled [Kubernetes Auth backend](https://www.vaultproject.io/docs/auth/kubernetes.html) for Vault, so that any container running inside a pod belonging to a particular Service Account in kubernetes cluster could authenticate with Vault and get the necessary secrets configured by the rule. This ability allowed us to map service account to agent profiles so that it can access it’s own share of secrets, eg: `dev` agent to read secrets at path `/secrets/dev` and `prod` agent to read secrets at path `/secrets/prod`

**Complexity involved with Elastic Agents**


What we observed from our previous CI set-up was that agent resources were used inefficiently, they would be idle for most of the time. We wanted to try GoCD [Kubernetes Elastic Agent Plugin](https://github.com/gocd/kubernetes-elastic-agents), which brings up GoCD agents as pods in Kubernetes and terminates them once the job is done. This brought in a new set of complexities, as we had to configure the agent with the necessary credentials before the agent starts its task. We used [init-containers](https://kubernetes.io/docs/concepts/workloads/pods/init-containers/) which authenticated and fetched secrets from Vault, configured the agent container so that it was able to perform it’s task. This involved setting up the right AWS roles required for deployment, setting up the right kubernetes configuration, configuring the right maven settings, and other pre-tasks depending on the agent profile.

We also had different Cluster Profiles configured, which allowed us to launch the elastic agents in a different kubernetes cluster. This proved to be extremely useful as our deployment pipeline had various test simulations that required to be run from multiple geographical regions.

**Deploying and Configure GoCD**


We believe in the concept of [Pipeline as code](https://docs.gocd.org/current/advanced_usage/pipelines_as_code.html), and we went a step ahead and configured the entire GoCD through code. What this means is that, not only did we automate the deployment of GoCD, we also drove configuration of various plugins that we use through code. We used the [APIs](https://api.gocd.org/current/) provided by GoCD to configure the plugin settings and we used [sops](https://github.com/mozilla/sops), a tool which encrypts yaml, json files, which allowed us to check-in plugin secrets into codebase. All that was pending was to deploy the GoCD using the [helm chart](https://github.com/helm/charts/blob/master/stable/gocd/README.md) and run the configuration scripts and Voila! An all new GoCD server is up and ready.

**Pipeline definition**


We used the GoCD [yaml plugin](https://github.com/tomzo/gocd-yaml-config-plugin) which allows one to define their pipeline definition in yaml file tracked via git. This allowed us to version control all our deployment pipelines and gave developers the autonomy to modify their pipeline as needed. We also used the [Preflight-check](https://api.gocd.org/current/#preflight-check-of-config-repo-configurations) API of GoCD to validate the correctness of the pipeline configuration. This was extremely critical since any invalid configuration prevented further changes from getting picked up.

## **Maintenance and Monitoring of GoCD**

Once we had GoCD up and running, the next step was to build tools around basic maintenance operations and to monitor several key metrics.

**Backup GoCD**


Since GoCD will be at the heart of every build and deployment, one concern the team had was around availability and recovery of GoCD. We started with exploring what options GoCD provides with it’s [one click backup](https://docs.gocd.org/current/advanced_usage/one_click_backup.html) feature, but this didn’t backup pipeline artifacts and plugins data out of the box. We had to write a custom kubernetes cron job which takes the snapshot of the volume attached to the GoCD server, and a simple restore wrapper that brought up the GoCD using the latest snapshotted volume when things went bad.

**Monitoring GoCD**


Another challenge for the team was to monitor gocd metrics, especially since we use elastic agents, there was a need to monitor the agent assignment time. Although GoCD provided certain analytics plugins, we wanted these metrics to be streamed to our existing Prometheus set-up so that we can not only visualise these metrics but also set alerts when a threshold is breached. So we wrote our custom GoCD prometheus exporter which used the GoCD apis to fetch agents and various pipeline scheduling information and exposed them as metrics in prometheus format.

## How does this help/ What are the benefits of having this?

The solution that we have come up with

- Gives a better understanding of the flow of work, from development to deployment, also making **Work Visible**.
- Uses agent resources effectively, and agent profiles allowed us to segregate tools and responsibilities respectively.
- Allows us to bootstrap a completely new GoCD server within minutes since both pipeline definition and GoCD configuration is driven via code.
