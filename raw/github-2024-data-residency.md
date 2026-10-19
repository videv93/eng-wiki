---
title: "GitHub Enterprise Cloud with data residency"
company: "GitHub"
year: 2024
url: https://github.blog/engineering/engineering-principles/github-enterprise-cloud-with-data-residency/
fulltext: true
---
If you’re excited about Enterprise Cloud with data residency, [please join us at GitHub Universe 2024](https://githubuniverse.com/?utm_source=Blog&utm_medium=GitHub&utm_campaign=proxima) to learn more and hear from other companies how they’ve used this to accelerate software development and innovation.

# GitHub Enterprise Cloud with data residency: How we built the next evolution of GitHub Enterprise using GitHub

How we used GitHub to build GitHub Enterprise Cloud with data residency.

Today, [we announced that GitHub Enterprise Cloud will offer data residency](https://github.com/newsroom/press-releases/data-residency-in-the-eu), starting with the European Union (EU) on October 29, 2024, to address a critical desire from customers and enable an optimal, unified experience on GitHub for our customers.

## [Data residency and what it means for developers](#data-residency-and-what-it-means-for-developers)

We’ve heard for years from enterprises that being able to control where their data resides is critical for them. With data residency, organizations can now store their GitHub code and repository data in their preferred geographical region. With this need met, even more developers across the globe can build on the world’s AI-powered developer platform.

Enterprise Cloud with data residency provides enhanced user control and unique namespaces on ghe.com isolated from the open source cloud on github.com. It’s built on the security, business continuity, and disaster recovery capabilities of Microsoft Azure.

This is a huge milestone for our customers and for GitHub–a multi-year effort that required extensive time, effort, and dedication across the company. We’re excited to share a behind-the-scenes look at how we leveraged GitHub to develop the next evolution of Enterprise Cloud.

## [Designing the architecture for the next evolution of GitHub Enterprise](#designing-the-architecture-for-the-next-evolution-of-github-enterprise)

This effort started in summer of 2022 with a proof of concept (PoC) and involved teams across GitHub. We carefully considered which architecture would enable us to be successful. After iterating with different approaches, we decided to build the new offering as a feature set that extends Enterprise Cloud. This approach would allow us to be consistently in sync with features on github.com and provide the performance, reliability, and security that our customers expect. For hosting, we effectively leveraged Microsoft Azure’s scale, security, and regional footprint to produce a reliable and secured product with data residency built-in, without having to build new data centers ourselves.

As the home for all developers, developer experience is critically important for us. We recognized early on that consistency was important, so we sought to minimize differences in developing for Enterprise Cloud and Enterprise Cloud with data residency. To this end, the architecture across both is very similar, reducing complexity, risk, and development costs. The deployment model is familiar to our developers: it builds off of GitHub Actions. Also, changes to github.com and Enterprise Cloud with data residency are deployed minutes apart as part of a unified pipeline.

To accomplish this, we had to organize the work, modify our build and deployment systems, and validate the quality of the platform. We were able to do all three of these by using GitHub.

## [Organizing with GitHub Issues and Projects](#organizing-with-github-issues-and-projects)

To organize the project, we used GitHub [Issues](https://docs.github.com/enterprise-cloud@latest/issues/tracking-your-work-with-issues/about-issues) and [Projects](https://docs.github.com/enterprise-cloud@latest/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects), taking advantage of [multiple views](https://docs.github.com/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/changing-the-layout-of-a-view) to effectively drive work across multiple projects, more than 100 teams, and over 2,000 issues. Different stakeholders and teams could take advantage of these views to focus on the information most relevant to them. Our talented technical project management team helped coordinate updates and used the filtering and [slicing](https://docs.github.com/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-table-layout#slicing-by-field-values) capabilities of Projects to present continuously updated information for each milestone in an easily consumable way.

We also used upcoming features like [issues hierarchy](https://github.com/github/roadmap/issues/927) to help us understand relationships between issues, and [issue types](https://github.com/github/roadmap/issues/837) to help clearly classify issues across repositories. As part of using these features internally we were able to give feedback to the teams working on them and refine the final product. Keep an eye out for future announcements for issues hierarchy and issue types coming soon!

All of these powerful features helped us keep the initiative on track. We were able to clearly understand potential risk areas and partner across multiple teams to resolve blockers and complex dependencies, keeping the project effectively moving forward across multiple years.

## [Building Enterprise Cloud with data residency using GitHub](#building-enterprise-cloud-with-data-residency-using-github)

[GitHub has always been built using GitHub](https://www.youtube.com/watch?v=PMSoHPuD8G8). We wanted to continue this practice to set ourselves up for success with the new data residency feature. To this end, we continued leveraging [GitHub Codespaces](https://docs.github.com/codespaces/overview) for development and [GitHub Actions](https://docs.github.com/enterprise-cloud@latest/actions) for continuous integration (CI). In addition, we added deployment targets for new regions. This produced a development, testing, and CI model that required no changes for our developers and a deployment process that was tightly integrated into the existing flow.

We have previously discussed our [deploy then merge](https://github.blog/enterprise-software/devops/improving-how-we-deploy-github/) model, where we deploy branches before merging into the main branch. We expanded this approach to include successful deployments to Enterprise Cloud data residency targets before changes could be merged and considered complete, continuing to use the existing [GitHub merge queue](https://github.blog/engineering/engineering-principles/how-github-uses-merge-queue-to-ship-hundreds-of-changes-every-day/). A visualization of our monolithic deployment pipeline is shown in the figure below.

We start by deploying to environments used by GitHub employees in parallel. This includes the internal environment for Enterprise Cloud with data residency discussed more in the next section. As we use GitHub every day to build GitHub, this step helps us catch issues as employees use the product before it impacts our customers. After automated and manual testing, we proceed to roll out to “Canary.” Canary is the name for the stage where we configure our load balancers to gradually direct an increasing percentage of github.com traffic to the updated version of the code in a staged manner. Additional testing occurs in between each stage. Once we successfully deploy the updated version of github.com to all users, we then deploy and validate Enterprise Cloud with data residency in the EU before finishing the process and merging the pull request.

Ensuring all deployments are successful before we merge means changes are deployed in sync across all Enterprise Cloud environments and monitored effectively. Note that in addition to deployments, we also use feature flags to gradually roll out changes to groups of customers to reduce risk. If a deployment to any target fails, we roll back the change completely. Once we have understood the failure and are ready to deploy again, the entire process starts from the beginning with the merge queue.

Finally, to maintain consistency across all teams and services, we created automation to generate deployment pipelines for over 100 services so, as new targets are introduced, each service automatically deploys to the new environment in a consistent order.

## [Using Enterprise Cloud with data residency ourselves](#using-enterprise-cloud-with-data-residency-ourselves)

To create the best possible product, we also prioritized using it ourselves and stood up an isolated environment for this purpose. Using our [GitHub migration tooling](https://docs.github.com/migrations/overview/migration-paths-to-github), we moved the day-to-day development for the team working on [GitHub Enterprise Importer](https://docs.github.com/migrations/using-github-enterprise-importer/understanding-github-enterprise-importer/about-github-enterprise-importer) to that environment, and invested in updating our build, deploy, and development environments to support working from the data resident environment. Since its creation, we have deployed to this environment over 8,000 times. This gave us invaluable feedback about the experience of working in the product with issues, pull requests, and actions that we were able to address early in the development process. We were also able to iterate on our status page tooling and internal Service Level Objective (SLO) process with the new environment in mind. The team is continuing to work in this environment today and runs over 1,000 actions jobs a month. This is a testament to the stability and quality we’ve been able to deliver and our commitment to this feature.

## [What’s next](#whats-next)

We are proud that we’ve been able to evolve Enterprise Cloud to offer data residency while using GitHub to organize, build, deploy, and test it. We’re excited to unlock GitHub for even more developers and for you to experience what we have built, starting on October 29, 2024 in the EU, with more regions on the way.

## Tags:

## Written by

## Related posts

### 
					[Staying Evergreen: How we automated secure access and repo hygiene in a shared org](https://github.blog/engineering/platform-security/staying-evergreen-how-we-automated-secure-access-and-repo-hygiene-in-a-shared-org/)				

Put native GitHub features to work to review outside collaborator access and archive stale repositories.

### 
					[From 2,500 requests to 24: Rebuilding star history without the stargazers](https://github.blog/engineering/architecture-optimization/from-2500-requests-to-24-rebuilding-star-history-without-the-stargazers/)				

Our new repo star history API now provides trends without returning individual identities or requiring unbounded database work. These are the engineering tradeoffs we made.

### 
					[Building Git infrastructure for agent-scale development](https://github.blog/engineering/architecture-optimization/building-git-infrastructure-for-agent-scale-development/)				

We’re rebuilding GitHub’s Git infrastructure while GitHub keeps running, creating a foundation for agent-scale software development.
