---
title: "Infrastructure Security as a product for Hotstar"
company: "Disney Hotstar"
year: 2020
url: https://blog.hotstar.com/realizing-infrastructure-security-as-a-product-for-hotstar-in-90-120-days-4e24f84b65f0
fulltext: true
---
# Infrastructure Security as a product for Hotstar

*“The Hotstar infrastructure, which is highly scalable, needs to be secure from malicious factors as well. This article discusses the journey of Hotstar’s Security Team in strategising, bringing security solutions as a product for Hotstar, a culture that embraces continuous innovation, learning and experimentation.*

# Hotstar Tech Ecosystem and Culture

At Hotstar, engineers operate what they build and make the best use of tools, platforms created by the DevOps team to deploy and manage their services be it, CI/CD Pipeline, Orchestration, Deployment Portals, Service Availability or Health Dashboards etc. We also embrace the ideology of “*Build for Failure*” to ensure that whether it’s streaming VOD or large scale LIVE events, everything runs smoothly, with very little human intervention needed.

However, a world class infrastructure, needs to have a solid security posture as well. The Hotstar security team is a few months old and has brought into sharp focus numerous items that make us even stronger than we were before!

# Attack Surface and Challenges

To start with, we realized that we were dealing with a fairly broad attack surface:

- 20+ cloud accounts
- Double-digit Kubernetes Clusters

A key focus for us was to ensure that in the preparation for the big upcoming cricket season, we ensured that the team focused on ensuring a high security posture.

From a security point of view, the following were some of the key areas which we doubled down on.

- **Internal Resources that are available for Public/Anonymous Access:** Developers can deploy, operate, manage their services via AWS Console / Kubernetes deployment manifests / Terraform Scripts and we wante dto put in controls on ingress rules for services and resource-based policies for AWS Resources.
- **DNS Misconfigurations:** Developers can create DNS Records which might go into dis-use, however, without a clean-up, it could lead to subdomain takeover issues.
- **Violation of Principle of Least Privilege:** Reviewing various systems that were used to provision access across various tools to developers to ensure that access was retained as needed and only at levels that were required to do the tasks at hand.
- **Secret Management:** Ensure that secrets were handled sensitively
- **Accountability & Auditing:** All assets should have their owners tagged, access policy defined with auditing capability.

Our philosophy has been to create the least friction possible in the current system. It’s easy to stick to a checklist and create process and controls around it but does it solve the security problems? Not in an engineering driven organization. It’s necessary to strike a balance between security and business needs.

Security should be abstracted and shouldn’t be a concern for all developers, that is what we are pushing for, plug security into systems at core.

# How did we strategize?

## “You are responsible for the infra you own and access”

One thing, we admired was the enthusiasm of Team-Leads in encouraging the common guidelines across the organisation, eg: DevOps guidelines, Code-Review Guidelines , etc. Thus, we decided to leverage that enthusiasm and inculcated a new philosophy into Hotstar:

“*You are responsible for the infra you own and access*”


As the security team, we enable engineers with the best guidelines, approaches and tools that they can leverage to secure their services, that bring minimal changes to their current workflows and help keep the security standards of Hotstar high. It’s more like a shared responsibility model between Security Team and Service Owners.

## “Control Line and Mop-Up Strategy”

One of the important parts of our strategization was the cleanup of old misconfigurations/security issues. We followed something we usually call “Control Line and Mop-Up Strategy”. Control-Lines are man-made or natural boundaries that firefighters use to control how fire spreads during wildfire. Mop-Up is done to clean any pending vulnerable spots behind control-line.

With the same philosophy, we decided that for every goal, we try to achieve, the team agrees to a date, after which we start to control/detect problems in real time. Issues found before the agreed to date get fixed right away and post the date, get fixed in the clean-up process.

Farmer trying to protect farm by creating a control line. \[*Source: Google Images\]*

For example:

Goal: “ “Avoiding public access to internal resources in AWS”

Steps Taken:

1. Educate the team about the issue and necessary guide-lines to be followed for Team-Leads and to their respective teams to avoid such issues.
2. Setup continuous monitoring of assets in AWS to detect any new resources being made public via Security Groups, Resource Based Access Policies
3. Mark this date and initiate a comprehensive scan to list all AWS assets in public.
4. Detection of anomalies in Step-1 is a top priority that need to be addressed
5. Step-2 results are classified based on service owners and their team-leads would be asked to fix the issues charted out.

## “HotSpotting and Knocking Down”

For the completeness of our strategy, we follow something called again “HotSpotting and Knocking Down”. Hot-Spotting is a technique employed by Fire-fighters to find most vulnerable spots, where extra attention has to be given and Knocking down is to cut-off/suppress those Hot-Spots”.

To employ these, we use metrics collected during our reconnaissance, assessment and also during “Control Line and Mop-Up Strategy”. This step is helps us to pin-point the focus areas for evangelization sessions, evolve our solutions and as well as become one of the factors in identifying Security Champions across Hotstar and recognize them.

## Automation and Measuring the success of our Strategy

Now how do we decide the growth of security awareness, hygiene, how do we see the progress of correcting the security vulnerabilities/issues. These questions are well-answered by heavy usage of automation and metrics derived based on the results of automation.

In order to bring our strategy to action we relied heavily upon automation. For different use cases, we evaluated different tools and had our own share of success and failure stories. They are awesome tools and kudos to developers and contributors to help the security community with their work. It is just that they did not fit into our ideology and strategy. For eg:

- We evaluated multiple secret detection tools, each tool required its own set of config tweaking, extending to avoid unnecessary false positives. Finally, we went through **detect-secrets** and with minimal fine tuning and extending we got the best results for our needs. This became a base for our project **Tale-Teller**
- We evaluated Scout, Security Monkey, etc for Cloud Security. They were found to be good for monthly auditing or quarterly auditing to know the degree of hardening. But it was high with signal to noise ratio. We also wanted one central tool that does AWS API calls and provides resources snapshot for further tools to perform their analysis to avoid unnecessary AWS API calls being throttled. To this end, an in-house tool, **Praetorian** was created.
- A common simple alerting and monitoring platform was needed that fits Hotstar Vulnerability Management workflows and publishes regular insights for action items.

Numbers do speak the impact. **BumbleBee** platform was created for the same.

*\* All tools mentioned here will be discussed in upcoming blog posts*

# Application of our Strategy on our challenges

## Internal Resources that are available for Public/Anonymous Access

We have our own in-house Automation tool that detects and alerts of any AWS Resource being made public.

Also, it provides a snapshot in details in an HTML Format and publishes metrics of the current public resources that helps in “Control Line and Mop-Up Strategy” and “HotSpotting and Knocking Down” strategies

2 Alerts not being closed, gives “Hot-Spot” for Security Team for further actions.

## DNS Misconfigurations

All new changes to DNS Records are alerted that helps us to be aware of our attack surface and we identified Subdomain takeover issues as “HotSpot”. “Knocking Down” strategy involved continuous assessment of DNS records for possibility of Subdomain Takeover.

Inhouse tool that monitors all DNS Records across all the Route53 and provides insights about the possibility of Subdomain Takeovers based on the presence of resources that DNS Records A, CNAME or ALIAS are pointed to. All possible Subdomain Takeover cases are immediately alerted.

## Secret Management

In-house tool that detects secrets in new commits, it was extended based on [yelp/detect-secrets](https://github.com/Yelp/detect-secrets).

We had multiple org-wide discussions with various team-leads, and multiple assessments to check the gravity of this particular problem and address it. There are proactive controls with pre-commit hooks etc to avoid secrets being committed in Github repositories. But in our case, only 5% of total secrets (excluding false-positives detected with our automation) were critical and were used in production environment.

We came to a common understanding this particular problem seems to be a “HotSpot” and “Knock-Down” strategy involved better planning for evangelisation. Now we are in “Mop-Up” stage where we are clearing old secrets and rotating the keys.

This spike helped us to analyze that certain team deviated from best practises. We worked with the Team-Lead to fix it.

## Violation of Principle of least Privilege

DevOps helped us create access management portal wherein Developers can raise requests for timed access of resources via AWS Console, Bastion Host and databases. We discussed and came up with access to AWS Management Console with base-line permissions. Further permissions can be requested for a period of time and would require different levels of approvals from Team Lead or Security based on the request.

This also provided audit capabilities for us to know what resources that an engineer has access to at a given duration.

Here we had to employ “HotSpot” as well as “Knock Down” strategy as credentials leakage could be disastrous and hence we had to introduce MFA for all users.

## Auditing and Accountability:

We extensively use AWS CloudTrail, AWS Config and Logs from Access Management Portals. Analysis of these logs again provides us insights what are our “HotSpots” and what strategy needs to be applied. We are still evolving in this area and analysis is being done to move towards Zero-Trust Architecture at AWS.

In a short period of time, we have been able to vastly improve our security stance with extensive collaboration with all teams. Our strategy of evangelization backed with data and tooling has paid dividends.

In 2020, we have bigger goals and bigger problems to solve such as improving and having security automation around IAM Security, Caching Problems, BCDR Game Plan, Security at Host, Kubernetes, Docker etc. and more.

In addition to Infrastructure Security, we look after Application Security with SDLC Model and working towards Shift Left ideology. To be part of this journey, please visit [https://tech.hotstar.com](https://tech.hotstar.com) for exciting roles that are open with the security org!

*with inputs from Prasanna Kumar*
