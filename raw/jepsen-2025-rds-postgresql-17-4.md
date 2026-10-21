---
title: "Amazon RDS for PostgreSQL 17.4"
company: "Jepsen"
year: 2025
url: https://jepsen.io/analyses/amazon-rds-for-postgresql-17.4
fulltext: true
---
# 1 Update, 2025-05-03

AWS’s Sergey Melnik, along with [HN commenters](https://news.ycombinator.com/item?id=43843790) matashii and Ants Aasma, have identified the cause of Long Fork in PostgreSQL clusters. As described [a 2013 mailing list post](https://www.postgresql.org/message-id/flat/CA%2BCSw_uNoGCy8p17fxPhMUC%2B-TWspLEPYLhfJeTm1GdWgVDxRA%40mail.gmail.com), the order in which a PostgreSQL primary makes transactions visible is determined by an in-memory lock. Secondaries, however, make transactions visible based on their order in the Write-Ahead Log (WAL). The lock order and WAL order can be different, which causes primaries and secondaries to disagree on the apparent order of transactions. Melnik has written a [post on the AWS blog](https://aws.amazon.com/blogs/database/understanding-transaction-visibility-in-postgresql-clusters-with-read-replicas/) explaining this behavior. Jepsen encourages both AWS and PostgreSQL to document this issue while they work to fix it.

# 2 Background

[PostgreSQL](https://www.postgresql.org/) is a popular open source general-purpose SQL database. It uses multiversion concurrency control (MVCC) to provide [three levels of transaction isolation](https://www.postgresql.org/docs/17/transaction-iso.html). PostgreSQL’s “Read Uncommitted” and “Read Committed” are both [Read Committed](https://jepsen.io/consistency/models/read-committed). The “Repeatable Read” level actually provides [Snapshot Isolation](https://jepsen.io/consistency/models/snapshot-isolation), not [Repeatable Read](https://jepsen.io/consistency/models/repeatable-read). “Serializable” provides [Serializability](https://jepsen.io/consistency/models/serializable).

[Amazon RDS for PostgreSQL](https://aws.amazon.com/rds/postgresql/) is an AWS service which provides managed PostgreSQL clusters. RDS automates provisioning, storage management, replication, backups, upgrades, and more. [Multi-AZ deployments](https://aws.amazon.com/rds/features/multi-az/) distribute database nodes across multiple availability zones, reducing the probability of correlated failure. RDS uses synchronous replication to ensure that transactions are durable both on primary and (at least one) secondary instances before acknowledging.

From a user perspective, Amazon RDS for PostgreSQL provides a pair of URLs which speak the PostgreSQL wire protocol: a primary endpoint for read-write transactions, and a reader endpoint for read-only transactions. The primary endpoint supports all PostgreSQL isolation levels, while secondaries do not support Serializable. The strongest level supported across all nodes is therefore Snapshot Isolation (which PostgreSQL terms “Repeatable Read”).

# 3 Test Design

We adapted Jepsen’s [test library for PostgreSQL](https://github.com/jepsen-io/postgres/tree/225203dd64ad5e5e4fe481ccb8b180b7d0d99f9d/postgres) for use with Amazon RDS for PostgreSQL with a [small wrapper program](https://github.com/jepsen-io/postgres/tree/225203dd64ad5e5e4fe481ccb8b180b7d0d99f9d/rds). For each round of tests, we [provisioned an RDS cluster](https://github.com/jepsen-io/rds/blob/13cada8381b7cde00bca3adfb005a66613656039/src/jepsen/rds.clj#L284-L377) using AWS’s [`CreateDBCluster`](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_CreateDBCluster.html) API, using `gp3` storage and `db.m6id.large` instances. We then launched a single EC2 node to run our tests, and provided it with the main and read-only endpoints of the RDS cluster. We performed no fault injection, and triggered no failovers.

As in [our previous work on PostgreSQL](https://jepsen.io/analyses/postgresql-12.3#test-design), our [primary workload](https://github.com/jepsen-io/postgres/blob/225203dd64ad5e5e4fe481ccb8b180b7d0d99f9d/postgres/src/jepsen/postgres/workload/append.clj) consisted of transactions over lists of unique integers. We stored each list in a single row, encoded as a `TEXT` field of comma-separated values. Transactions could either read a list by primary key, or append a unique integer to a list using `CONCAT`. This workload allowed our [Elle checker](https://github.com/jepsen-io/elle) to verify a variety of isolation levels, mainly by inferring dataflow dependencies between transactions and finding cycles in the resulting graph.

# 4 Results

Under healthy conditions, with moderate concurrency, Amazon RDS for PostgreSQL 17.4 exhibited [G-nonadjacent](https://jepsen.io/consistency/phenomena/g-nonadjacent) cycles every few minutes. Consider [this two-minute test run](https://s3.amazonaws.com/jepsen.io/analyses/amazon-rds-for-postgresql-17.4/20250406T172435-long-fork.zip), which performed approximately 150 write transactions per second, along with 1600 read-only transactions per second. It contains the following cycle of four transactions:


From top to bottom, call these transactions *T*<sub>1</sub>, *T*<sub>2</sub>, *T*<sub>3</sub>, and *T*<sub>4</sub>. *T*<sub>1</sub> appended 9 to row 89, resulting in the list `[4 9]`, which *T*<sub>2</sub> observed. *T*<sub>3</sub> appended 11 to row 90, resulting in the list `[11]`. That version was overwritten by *T*<sub>4</sub>, which appended `3` to row `90`, and read the resulting list `[11, 3]`. While *T*<sub>2</sub> observed *T*<sub>1</sub>’s append to row 89, it failed to observe *T*<sub>3</sub>’s append to row 90. Symmetrically, *T*<sub>4</sub> observed *T*<sub>3</sub>’s append to row 90, but failed to observe *T*<sub>1</sub>’s append to 89.

Since this cycle includes [read-write dependencies](https://jepsen.io/consistency/dependencies) which are not adjacent to each other, this cycle is G-nonadjacent, a violation of Snapshot Isolation. This behavior should not occur in standard PostgreSQL at “Repeatable Read” and we have not observed it there.

To understand why this cycle is illegal, recall that in [Snapshot Isolation](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/tr-95-51.pdf), every transaction (apparently) operates on a snapshot of the database taken at some start timestamp *s*. That transaction’s effects are made visible to others at some later commit timestamp *c*. In order for *T*<sub>2</sub> to read *T*<sub>1</sub>’s append, its start timestamp must have followed *T*<sub>1</sub>’s commit timestamp: *c*<sub>1</sub> \< *s*<sub>2</sub>. Since *T*<sub>2</sub> did not observe *T*<sub>3</sub>’s append, *s*<sub>2</sub> \< *c*<sub>3</sub>. Since *T*<sub>4</sub> overwrote (and observed) *T*<sub>3</sub>, *c*<sub>3</sub> \< *s*<sub>4</sub>. But *T*<sub>4</sub> did not observe *T*<sub>1</sub>’s append, so *s*<sub>4</sub> \< *c*<sub>1</sub>. We have a contradiction! There is no way these timestamps can each precede each other.

This cycle is also an example of [Long Fork](https://jepsen.io/consistency/phenomena/long-fork). The first and second transactions compose one logical fork of the state. The third and fourth comprise a second. Each fork updates a different row, but neither fork observes the other’s effects. Curiously, we did *not* observe [Short Fork](https://jepsen.io/consistency/phenomena/a5b), also known as Write Skew. This suggests that Amazon RDS for PostgreSQL might provide [Parallel Snapshot Isolation](https://www.cs.princeton.edu/courses/archive/fall13/cos518/papers/walter.pdf), a slightly weaker consistency model.

We observed a variety of G-nonadjacent anomalies, including those linked only by write-read edges, as well as several with more than four transactions. They occurred in every PostgreSQL version we tested, from 13.15 (the oldest version which AWS supported) to 17.4 (the newest).

# 5 Discussion

From the presence of Long Fork and other G-nonadjacent cycles, we conclude that Amazon RDS for PostgreSQL multi-AZ clusters do not ensure Snapshot Isolation. Instead, they may provide Parallel Snapshot Isolation, a slightly weaker model. In this respect Amazon RDS for PostgreSQL multi-AZ clusters offer weaker safety semantics than a single-node PostgreSQL system, which, [in our previous testing](https://jepsen.io/analyses/postgresql-12.3), appeared to provide Strong Snapshot Isolation.

Users of Amazon RDS for PostgreSQL may wish to examine their transaction structures with an eye towards Long Fork, or design experiments to verify whether their intended invariants are preserved. A read transactions may disagree with other transactions as to the order in which transactions were executed. Since these anomalies appear to involve queries against read-only secondaries, it may be possible to recover Snapshot Isolation by only using the writer endpoint, or ensuring that every safety-critical transaction includes at least one write.

This report is the product of a cursory exploration—we have not investigated Amazon RDS for PostgreSQL behavior in detail. As always, Jepsen takes an experimental approach to safety verification: we can prove the presence of bugs, but not their absence. While we make extensive efforts to find problems, we cannot prove correctness.

*Our thanks to [Irene Kannyo](https://www.irenekannyo.com/) for her editorial support. Thanks also to Sergey Melnik, matashii, and Ants Aasma for helping to identify the cause of this issue after the release of this report, This work was performed independently by Jepsen, without compensation, and conducted in accordance with the [Jepsen ethics policy](https://jepsen.io/analyses/ethics).*
