---
title: "Tech Stack"
company: "Medium"
year: 2016
url: https://medium.engineering/the-stack-that-helped-medium-drive-2-6-millennia-of-reading-time-e56801f7c492
fulltext: true
---
# The Stack That Helped Medium Drive 2.6 Millennia of Reading Time

## Originally posted on [StackShare](http://stackshare.io/medium/the-stack-that-helped-medium-scale-to-2-6-millennia-of-reading-time)

--

## **Background**

Medium is a network. It’s a place to share stories and ideas that matter — it’s where you move thinking forward, and people have spent 1.4 billion minutes — or 2.6 millennia — reading on Medium.

We get over 25 million unique readers every month and tens of thousands of posts published each week. But we want Medium to be a place where the measure of success isn’t views, but viewpoints. Where the quality of the idea matters, not the author’s qualifications. A place where conversation pushes ideas forward and words still matter.

I lead the engineering team. I was previously a Staff Software Engineer at Google, where I worked on Google+ and Gmail, and co-founded the Closure project. In past lives I’ve raced snowboards, jumped out of planes, and lived in the jungle.

## **The Team**

I couldn’t be prouder of this team. It’s an awesome bunch of talented, curious, mindful individuals who come together to do great work.

We operate in cross-functional, mission-driven teams, so while some people specialize, everyone should feel able to touch any part of the stack. We believe that exposure to different disciplines makes you a stronger engineer. I wrote about [our other values here](https://medium.com/medium-eng/engineering-values-7143c0db0bd6).

The teams have a lot of flexibility in how they organize around their work, but as a company we set quarterly goals and encourage iterative sprints. We use GitHub for code reviews and bug tracking and Google Apps for email, docs, and spreadsheets. We’re heavy users of Slack — and slack bots — and many teams use Trello.

## Initial Stack

We deployed to [EC2](http://stackshare.io/amazon-ec2) from the start. The main app servers were written in [Node.js](http://stackshare.io/nodejs), and we migrated to [DynamoDB](http://stackshare.io/amazon-dynamodb) for the public launch.

There was a node server that we used for image processing, delegating to [GraphicsMagick](http://stackshare.io/graphicsmagick) for the actual hard work. And another server acted as a [SQS](http://stackshare.io/amazon-sqs) queue processor for background tasks.

We used [SES](http://stackshare.io/amazon-ses) for email, [S3](http://stackshare.io/amazon-s3) for static assets, [CloudFront](http://stackshare.io/amazon-cloudfront) as CDN, and [nginx](http://stackshare.io/nginx) as a reverse proxy. We used [Datadog](http://stackshare.io/datadog) for monitoring and [PagerDuty](http://stackshare.io/pagerduty) for alerting.

The site used TinyMCE as a foundation for the editor. Before launch we were already using the [Closure Compiler](http://stackshare.io/closure-compiler) and some portions of the [Closure Library](http://stackshare.io/closure-library), but [Handlebars](http://stackshare.io/handlebars) for templates.

## Current Stack

For a site as seemingly simple as Medium, it may be surprising how much complexity is behind the scenes. It’s just a blog, right? You could probably knock something out using Rails in a couple of days. :)

Anyway, enough snark. Let’s start at the bottom.

**Production Environment**

We are on [Amazon’s Virtual Private Cloud](http://stackshare.io/amazon-vpc). We use [Ansible](http://stackshare.io/ansible) for system management, which allows us to keep our configuration under source control and easily roll out changes in a controlled way.

We have a service-oriented architecture, running about a dozen production services (depending on how you count them and some more micro than others). The primary choice as to whether to deploy a separate service is the specificity of the work it performs, how likely dependent changes are to be made across service boundaries, and the resource utilization characteristics.

Our main app servers are still written in [Node](http://stackshare.io/nodejs), which allows us to share code between server and client, something we use quite heavily with the editor and post transformations. Node has worked pretty well for us, but performance problems have emerged where we block the event loop. To alleviate this, we run multiple instances per machine and route expensive endpoints to specific instances, thus isolating them. We’ve also hooked into the V8 runtime to get insights into what ticks are taking a long time; generally it’s due to object reification during JSON deserialization.

We have several auxiliary services written in [Go](http://stackshare.io/go). We’ve found Go very easy to build, package, and deploy. We like the type-safety without the verbosity and JVM tuning of [Java](http://stackshare.io/java). Personally, I’m a fan of using opinionated languages in a team environment; it improves consistency, reduces ambiguity, and ultimately gives you less rope to hang yourself.

We now serve static assets using [CloudFlare](http://stackshare.io/cloudflare), though we send 5% of traffic to [Fastly](http://stackshare.io/fastly) and 5% to [CloudFront](http://stackshare.io/amazon-cloudfront) to keep their caches warm should we need to cut over in an emergency. Recently we turned up CloudFlare for application traffic as well — primarily for DDOS protection but we’ve been happy with the performance gains.

We use a combination of [Nginx](http://stackshare.io/nginx) and [HAProxy](http://stackshare.io/haproxy) as reverse proxies and load balancers, to satisfy the Venn Diagram of features we need.

We still use [Datadog](http://stackshare.io/datadog) for monitoring and [PagerDuty](http://stackshare.io/pagerduty) for alerts, but we now heavily use ELK ([Elasticsearch](http://stackshare.io/elasticsearch), [Logstash](http://stackshare.io/logstash), [Kibana](http://stackshare.io/kibana)) for debugging production issues.

**Databases**

[DynamoDB](http://stackshare.io/amazon-dynamodb) is still our primary datastore, but it hasn’t been completely smooth sailing. One of the perennial issues we’ve hit is the [hotkey issue](https://medium.com/medium-eng/how-medium-detects-hotspots-in-dynamodb-using-elasticsearch-logstash-and-kibana-aaa3d6632cfd) during viral events or fanouts for million-follower users. We have a [Redis](http://stackshare.io/redis) cache cluster sitting in front of Dynamo, which mitigates these issues with reads. Optimizing for developer convenience and production stability have often seemed at odds, but we’re working to close the gap.

We’re starting to use [Amazon Aurora](http://stackshare.io/amazon-rds-for-aurora) for some newer data, which allows more flexible querying and filtering than Dynamo.

We use [Neo4J](http://stackshare.io/neo4j) to store relations between the entities that represent the Medium network, running a master with two replicas. People, posts, tags, and collections are nodes in the graphs. Edges are created on entity creation and when people perform actions such as follow, recommend, and highlight. We walk the graph to filter and recommend posts.

**Data Platform**

From early on we’ve been very data hungry, investing in our analytics infrastructure to help us make business and product decisions. More recently we’re able to use the same data pipelines to feed back into production systems to power data-driven features such as Explore*.*

We use [Amazon Redshift](http://stackshare.io/amazon-redshift) as our data warehouse, providing the scalable storage and processing system our other tools build on. We continuously import our core data set (e.g. users, posts) from Dynamo into Redshift, and event logs (e.g. post viewed, post scrolled) from S3 to Redshift.

Jobs are scheduled by Conduit, an internal tool that manages scheduling, data dependencies, and monitoring. We use an assertion-based scheduling model, where jobs will only be executed if their dependencies are satisfied (e.g. daily job that depends on an entire day of event logs). In production this has proved indispensable — data producers are decoupled from their consumers, simplifying configuration, and the system is very predictable and debuggable.

While SQL queries running in Redshift work well for us, we need to get data into and out of Redshift. We’ve increasingly turned to [Apache Spark](http://stackshare.io/spark) for ETL because of its flexibility and ability to scale with our growth. Over time Spark will likely become the tool of choice for our data pipelines.

We use [Protocol Buffers](https://developers.google.com/protocol-buffers/) for our schemas (and schema evolution rules) to keep all layers of the distributed system in sync, including mobile apps, web service, and data warehouse. Using custom options, we annotate our schemas with configuration details like table name and indexes, and validation constraints like max length for strings, or acceptable ranges for numbers.

People need to remain in sync too so mobile and web app developers can all log the same way, and Product Scientists can interpret fields, in the same way. We help our people work with data by treating the schemas as the spec, rigorously documenting messages and fields and publishing generated documentation from the *.proto* files.

**Images**

Our image server is now written in [Go](http://stackshare.io/go) and uses a waterfall strategy for serving processed images. The servers use [groupcache](https://github.com/golang/groupcache), which provides a memcache alternative while helping to reduce duplicated work across the fleet. The in-memory cache is backed by a persistent S3 cache; then images are processed on demand. This gives our designers the flexibility to change image presentation and optimize for different platforms without having to do large batch jobs to generate resized images.

While it’s now mainly used for resizing and cropping, earlier versions of the site allowed for color washes, blurring, and other image effects. Processing animated gifs has been a huge pain for reasons that should be another post.

**TextShots**

The fun TextShots feature is powered by a small Go server that interfaces with [PhantomJS](http://stackshare.io/phantomjs) as a renderer process.

I always imagined switching the rendering engine to use something like Pango, but in practice, the ability to lay out the image in HTML is way more flexible and convenient. And the frequency at which the feature is used means we can handle the throughput quite easily.

**Custom Domains**

We allow people to set up custom domains for their Medium publications. We wanted single sign-on and HTTPS everywhere, so it wasn’t super trivial to get working. We have a set of dedicated HAProxy servers that manage certs and route traffic to the main fleet of application servers. There is some manual work required when setting up a domain, but we’ve automated large swathes of it through a custom integration with Namecheap. The cert provisioning and publication linking is handled by a dedicated service.

**Web Frontend**

On the web, we tend to want to stay close to the metal. We have our own Single Page Application framework that uses [Closure](https://developers.google.com/closure/library/?hl=en) as a standard library. We use Closure Templates for rendering on both the client and the server, and we use the Closure Compiler to minify the code and split it into modules. The editor is the most complex part of our web app, which [Nick](https://medium.com/medium-eng/why-contenteditable-is-terrible-122d8a40e480) has written about.

**iOS**

Both our apps are native, making minimal use of web views.

On iOS, we use a mixture of homegrown frameworks and built-in components. In our network layer, we use NSURLSession for making requests and Mantle for parsing JSON into models. We have a caching layer built on top of NSKeyedArchiver. We have a generic way to render items in a list with a common styling, which allows us to quickly build new lists with different types of content. The post view is built with a UICollectionView with a custom layout. We use shared components to render the full post and the post preview.

Every commit is built and pushed to Medium employees, so that we can try out the app as quickly as possible. The cadence of our release to the appstore is beholden to the review cycle, but we try to keep pushing as fast as we can, even if there are only minimal updates.

For tests, we use XCTest and OCMock.

**Android**

On Android, we stay current with the very latest editions of the SDK and support libraries. We don’t use any comprehensive frameworks, preferring instead to establish consistent patterns for repeated problems. We use [guava](https://github.com/google/guava) for all the things missing from Java. But otherwise, we tend to use [3rd party tools that aim to solve more narrow problems](https://medium.com/medium-eng/medium-android-tools-f827bb96b8e4). We define our API responses using protocol buffers and then generate the objects we use in the app.

We use [mockito](http://mockito.org/) and [robolectric](http://robolectric.org/). We write high-level tests that spin up activities and poke around — we create basic versions of these when we first add a screen or to prepare for refactoring. They grow as we reproduce bugs to shield against regression. We write low-level tests to exercise the particulars of a single class — we create these as we build out new features and they help us reason about how our classes interact.

Every commit is automatically pushed to the play store as an alpha build, which goes out to Medium staff right away. (This includes another flavor of the app, for [our internal version of Medium — Hatch](https://medium.com/inside/hatching-inside-medium-5ae60292d655)). Most Fridays we promote the latest alpha to [our beta group](https://medium.com/@caramev/welcome-to-the-android-beta-4ca716ef65e4) and have them play with things over the weekend. Then, on Monday, we promote it from beta to production. Since the latest code is always ready for release, when we find a bad bug, we get the fix out to production immediately. When we’re worried about a new feature, we let the beta group play with things a little longer; when we’re excited, we release even more frequently.

**A|B Testing & Feature Flags**

All our clients use server-supplied feature flags, called [variants](http://github.com/Medium/variants), for A|B testing and guarding unfinished features.

**Misc**

There are a lot of other things on the fringe of the product that I haven’t mentioned above: [Algolia](http://stackshare.io/algolia) has allowed us to iterate quickly on search-related functionality, [SendGrid](http://stackshare.io/sendgrid) for inbound and outbound email, [Urban Airship](http://stackshare.io/urban-airship) for notifications, [SQS](http://stackshare.io/amazon-sqs) for queue processing, [Bloomd](https://github.com/armon/bloomd) for bloom filters, [PubSubHubbub](https://github.com/pubsubhubbub/PubSubHubbub) and [Superfeedr](https://superfeedr.com/) for RSS, etc. etc.

## Build, Test, Deploy Workflow

We embrace continuous integration and delivery, pushing on green as fast as possible. [Jenkins](http://stackshare.io/jenkins) manages all those processes.

Historically we’ve used Make for our build system, but we’re migrating to [Pants](http://stackshare.io/pants) for newer projects.

We have a combination of [unit tests](https://github.com/caolan/nodeunit) and [HTTP level functional tests](https://github.com/Medium/falkor). All commits have to pass tests before they can be merged. We worked with the team at Box to use [Cluster Runner](https://github.com/box/ClusterRunner) to distribute the tests and make this fast. There’s nice integration with [GitHub](http://stackshare.io/github).

We deploy to a staging environment as quickly as we can — currently about 15 minutes — and successful builds are then used as candidates for production. The main app servers normally deploy around five times a day, but sometimes as many as 10 times.

We do blue/green deploys. For production we send traffic to a canary instance, and the release process monitors error rates before proceeding with the deploy. Rollbacks are internal DNS flips.

## **What’s Next?**

So much! There’s a lot to do to refine the core product and make the reading and writing better. We’re also starting to work on monetization features for authors and publishers. This is a green field project, and we’re approaching the problem space with open minds. We think the future needs new mechanisms for funding content, and we want to make sure our features incentivize quality content and value to the network.

## Join Us

Generally we’re always interested in talking with mission-driven engineers who have experience working in the consumer space. We’re not prescriptive about what languages you know, since we think that good engineers can quickly learn new disciplines, but you should be [curious, aware, resolute, and empathetic](https://medium.com/engineering-leadership/software-engineer-traits-fbf5dee9289c). That said, experience with iOS, Android, Node, or Go would give you a head start.

We’re growing our [Product Science team](https://medium.com/@tc/analytics-engineer-cefea925aecd), so are looking for people with experience building data pipelines and large analytical systems.

And I’m looking for engineering leaders to help scale the team. They should be interested in organizational theory, be willing to get their hands dirty, and be proponents of servant leadership.

You can find out more about [Medium Engineering here](http://medium.com/medium-eng).
