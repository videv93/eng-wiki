---
title: "Saving Millions : Leveraging EC2 Spots at scale"
company: "Disney Hotstar"
year: 2018
url: https://blog.hotstar.com/saving-millions-leveraging-ec2-spots-at-scale-dbcb573ff557
fulltext: true
---
# Saving Millions : Leveraging EC2 Spots at scale

## What are Amazon EC2 Spot Instances?

A Spot Instance is an unused EC2 instance (chunk of capacity) that is available for less than the On-Demand price. Because Spot Instances enable you to request unused EC2 instances at steep discounts, you can lower your Amazon EC2 costs significantly.

It’s the same hardware & performance just a different pricing model with some risks & greater rewards.


The hourly price for a Spot Instance is called a spot price. The spot price of each instance type in each Availability Zone(AZ) is set by Amazon EC2, and adjusted gradually based on the long-term supply of and demand for Spot Instances. Your Spot Instance runs whenever capacity is available and the maximum price per hour for your request exceeds the spot price.

## Different EC2 pricing models

- On-demand instances — pay as you go.
- Reserved instances — one or three year term with options like no upfront, partial upfront and full upfront.
- Spot instances — EC2 instance price based on long-term trends in supply and demand for Spot instance capacity.

## The Great Pricing Update of re:Invent 2017

- Smooth pricing — no fluctuations in spot pricing
- Optional bidding — biggest relief. You don’t need to be a stock market ninja anymore, to understand daily spot pricing and changes!
- No bidding wars — no bidding above on-demand price / everything is capped at on-demand price.
- Lesser termination — longer running spots.

## **#ProTips**

1. Use diversified allocation strategy in spot fleet with at least 3 different instance types when using 2 AZs and at least 2 instance types when using 3 AZs — this offers highest availability (HA) possible at lowest cost.
2. Until AWS comes up with name tags for spot fleet — store spot fleet ID along with app name in DynamoDB.
3. Since bidding is now optional and you can’t bid over on-demand price — it is best to skip bidding. If you skip bidding, it is always capped at on-demand price.

# **How Hotstar leverages AWS Spot Instances for million scale?**

We always design our **stateless apps and micro-services** for failure and run them on a mixture of on-demand and spot instances in production environment. Ground rules are — *always use diversified spot fleet, store nothing on root volume, ship important data and files to S3 or database regularly, ship logs to central logging servers (helps in postmortem analysis in case you need application logs from a terminated server) and keep an eye on spot termination notice.* Ideally, there is a zero impact even if one of our spot instances is terminated.

Our **machine learning and data science** teams often use big fat machines (for memory or CPU intensive processing) like r4.8xlarge, r4.16xlarge, c5.9xlarge, c5.18xlarge etc. ***Running these machines for just for an hour will cost your roughly the same that you pay for your monthly mobile bill or internet data pack.*** Using spot instances for such use cases helps us save upto 80% over on-demand cost.

On an average, we generate double digit terabytes (TB) of data each day and a lot of them is processed by EMR clusters. At Hotstar, we have two types of **EMR clusters** — persistent and ephemeral. Golden rule irrespective of the cluster type — task nodes should always run on spot instances. We typically scale our task nodes between 20 to 60 nodes depending on processing power required for crunching the data.

- **Persistent clusters** are long running clusters which performs hourly processing have master and data nodes as on-demand and task nodes as spot.
- **Ephemeral clusters** which typically run for few minutes to maximum of 4 hours have all nodes — master, data and task as spot.

**Generating load for million scale** is not a cheap affair. You need 500 plus CPU intensive instances like c4.4xlarge or c4.8xlarge to reach there and sustain for 4 hours to simulate IPL-like traffic pattern. Spot instances for load testing usually helps us save 75–80% depending on the region from where we are running our massive load generation grid. We use these monster machines operating at 75% utilisation to help us with load, stress, scalability and spike testing during our game days.

We believe that spot instances is one such offering by AWS that keeps your finance team as well as your developers happy. The equation for Finance folks is same no. of servers at lesser cost and for Devs — same cost but more performance (bigger instances).


We are getting ready for a slew of upcoming high concurrency events — if infrastructure automation and running spot instances at this scale excites you — we’re hiring!
