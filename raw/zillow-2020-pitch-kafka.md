---
title: "How to Pitch Apache Kafka"
company: "Zillow"
year: 2020
url: https://www.zillow.com/tech/how-to-pitch-apache-kafka/
fulltext: true
---
Imagine you are a senior engineer working in a company that’s running its tech stack on top of AWS. Your tech organization is probably using a variety of AWS services including some messaging services like [SQS, SNS](https://sookocheff.com/post/messaging/publish-subscribe-messaging-using-sqs/) and Kinesis. As someone who reads technical blog posts once in a while you realize Apache Kafka is pretty popular technology for event streaming. You read it is supporting [lower latencies, higher throughput](https://medium.com/flo-engineering/kinesis-vs-kafka-6709c968813), longer retention periods, [used in the largest tech organizations](https://blog.softwaremill.com/who-and-why-uses-apache-kafka-10fd8c781f4d) and one of [most popular Apache projects](https://www.cbronline.com/list/top-five-apache-software-projects-in-2019). You hop into your (now virtual) Architect / CTO / VP seat and tell her you should use Kafka. Following a quick POC you report back that, yes the throughput is great, but you couldn’t support it yourself because of its complexity and the many knobs you need to turn to make it work properly. That’s pretty much where it stays and you let it go.

### Being on Both Sides

That is pretty much what I went through from the architect side at my previous company as I did not think it was justified to add a few engineers for better technical performance. I simply did not see the ROI. When you focus your argument solely on technical benefits (of any technology) to decision makers at a company, you are not doing any favors to yourself and you will miss out. Ask yourself what is the impact on your organization, what are the challenges your organization faces with data and what people are investing their time on when they should be innovating on data.

Working on Zillow Group’s Data Platform for the past couple of years, looking at the broader challenges of the Data Engineering group, it was time for me to be on the other side, pitching to managers and executives the value of Kafka. I’ve researched it more thoroughly this time and what business value it would bring.

### Cloud Providers are only Half Magic

See, the democratization of infrastructure by cloud providers made it easy to just [spin up the service you need](https://docs.aws.amazon.com/streams/latest/dev/amazon-kinesis-streams.html#:~:text=Creating%20a%20Stream,Line%20Interface%20%28AWS%20CLI%29.&text=Sign%20in%20to%20the%20AWS,.amazon.com%2Fkinesis%20.), winning over on-premises solutions not only from a cost point of view but also from a developer experience one. Consider a case where my team needs to generate data about Users’ interactions with their “Saved Homes” and send it to our push notification system. The team decides to provision a Kinesis stream to do that. How would other people in the company know that we did that? Where would they go look for such data (especially when using multiple AWS accounts)? How would they know the meta information about the data (schema, description, interoperability, quality guarantees, availability information, partitioning scheme and much more)?

For a vast number of companies, data is the number one asset and source of innovation. Democratizing data infrastructure without a standardized way for defining metadata, common ingestion/consumption patterns and quality guarantees can slow down the innovation from data or make dependencies a nightmare.

Think about the poor team trying to find the data in the sea of Kinesis streams (oh hello AWS Console UI 🙁 ) and AWS accounts used in the company. Once they do find it, how would they know the format of the data? How would they know what field “is\_tyrd” means? What would their production service do once the schema changes? Many RCAs have been born simply because of that. In reality, as the company grows, so do the complexities of its data pipelines. It’s no longer a producer consumer relationship, but rather many producers, many middle steps, intermediary consumers who are also producers, joins, transformations and aggregations, which may end up in a failing customer report (at best) or bad data impacting the company revenue.


All of that doesn’t really have a lot to do with either Kinesis or Kafka, but mostly about understanding that the cloud providers’ level of abstraction and “platform” ecosystem is simply not enough as it is to help mid-size/large companies innovate on data.

### It is the Ecosystem Stupid

With Kafka, first and foremost, you have an ecosystem led by the [Confluent Schema Registry](https://docs.confluent.io/current/schema-registry/index.html). The combination of validation-on-write and schema evolution has a huge impact on data consumers. Using the Schema Registry (assuming compatibility mode) guarantees your consumers that they will not crash due to de-serialization errors. Producers can feel comfortable evolving their schemas without that risk of impacting downstream, and the registry itself provides a way for all interested parties to understand the data. At least at the schema level.


Kafka Connect is another important piece of the ecosystem. While AWS services are great at integrating between themselves, they are less than great with integrating with everything else. The closed garden simply doesn’t allow the community to come together and build those integrations. While Kinesis has [integration capabilities using DMS](https://aws.amazon.com/blogs/database/load-cdc-data-from-relational-databases-to-amazon-kinesis-using-database-migration-service/) it is well shy of the [Kafka Connect ecosystem of integrations](https://www.confluent.io/hub/), and connecting your data streams to other systems in an easy and common way is another key to getting more from your data.

A more technical piece of the ecosystem I’ll discuss is the client library. The Kinesis Producer Library is a daemon C++ process that is somewhat of a black box which is harder to debug and maintain of going rogue. The Kinesis Consumer Library is coupled with DynamoDB for offset management – which is another component to worry about (getting throughput exceptions for example). In my last two companies we have actually implemented our own, thinner (simpler) version of the Kinesis Producer Library. In that sense it is again the open source community and the popularity of Kafka that helps in having more mature clients (with the bonus of offsets being stored within Kafka).

And then you get to a somewhat infamous point around AWS Kinesis – its read limits. A Kinesis shard [allows you to make up to 5 read transactions per second](https://docs.aws.amazon.com/streams/latest/dev/service-sizes-and-limits.html). On top of the inherent latency that limit introduces, it is the coupling of different consumers that is most bothersome. The entire premise of streaming talks about decoupling business areas in a way to reduce coordination and just have data as an API. Sharing throughput across consumers mandates one to be aware of the other to make sure consumers are not eating away each other’s throughput. You can mitigate that challenge through [Kinesis Enhanced Fan-Out](https://docs.aws.amazon.com/streams/latest/dev/enhanced-consumers.html) but it does cost a [fair bit more](https://aws.amazon.com/kinesis/data-streams/pricing/). Kafka on the other hand is bound by resources rather than explicit limits. If your network, memory, CPU and disk can handle additional consumers, no such coordination is needed. Worth noting that Kinesis being a managed service has to tune to fit the majority of the customer workload requirements (one size fits all), while with your own Kafka you can tailor fit it.

### Great, Kafka. Now What?

But know (and let your executives know) that all this good stuff is not enough to reach a nirvana of data innovation, which is why our investment in Kafka included a Streaming Platform team.

The goal for the team is to make Kafka the central nervous system of events across Zillow Group. We got inspiration from companies like [PayPal](https://www.youtube.com/watch?v=b2FEwxDi93E) and [Expedia](https://medium.com/expedia-group-tech/the-need-for-a-stream-registry-intro-c33881bc113) and set these decisions:

- **We’ll delight our customers by meeting them where they are**-Most of Zillow Group is using [Terraform](https://www.terraform.io/) for its Infrastructure as Code solution. We have decided to build a Terraform provider for our platform. This also helps us to balance out between decentralization (not having a central team that needs to approve every production topic) and control (think how you prevent someone from creating a 10000 partitions topic).
- **We will invest heavily in metadata for discoverability** The provisioning experience will include all necessary metadata to discover ownership, description, data privacy info, data lineage and schema information (Kafka only allows linking schemas by naming conventions). We will connect the metadata with our company’s Data Portal which helps people navigate through the entire catalog of data and removes tribal knowledge dependency.
- **We will help our customers adopt Kafka by removing the need to get into the complex details whenever possible –** A configuration service that injects whatever producer/consumer configs you may require is helping achieve that, along with a set of client libraries for the most common use cases.
- **We will build company wide data ingestion patterns** – mostly using Kafka Connect, but also by integrating with our [Data Streaming Platform service which proxies Kafka](https://www.zillow.com/tech/building-a-data-streaming-platform/).
- **We will connect with our Data Governance team as they build Data Contracts and Anomaly detection services** – to be able to provide guarantees about the data within Kafka, and prevent the scenario of data engineers chasing upstream teams to understand what went wrong with the data.

Lastly, before your pitch, get to know the numbers. How much does your organization spend on those AWS services? how much (time/effort/$$) it spends on the pain points I mentioned? Go ahead and research your different deployment options, from vanilla Kafka, [Confluent](https://www.confluent.io/) (on-premise and cloud) and the newer [AWS MSK](https://aws.amazon.com/msk/).

Good luck with your pitch!

  *Also published on [Medium](https://medium.com/@Zillowtechhub/how-to-pitch-apache-kafka-e4493b8bd949).*
