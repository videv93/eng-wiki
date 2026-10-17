---
type: "company"
name: "Walmart"
years: "2017–2019"
sources: 2
---
# Walmart

## Mạch tiến hoá
Nhiều team ở Walmart dùng Cassandra làm nguồn chính (hàng chục tới hàng trăm nghìn ops/giây). Năm bài học (2017): shard key nhân tạo chống partition lệch, tách Solr khỏi Cassandra, không đọc/ghi cả hàng, cẩn thận với collection (tombstone), tinh chỉnh driver [[walmart-2017-scale-cassandra]]. Năm 2019, hệ fulfillment được thiết kế DR theo Ring: replication async, phát lại log thay đổi để về trạng thái nhất quán, app chịu được backend gián đoạn [[walmart-2019-bcdr-microservices]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2017 | 2. Tăng trưởng | Năm cái bẫy khi scale Cassandra: shard key cho partition, SolrCloud riêng, ghi theo trường, Set thay List, driver. | [[walmart-2017-scale-cassandra]] |
| 2019 | 3. Quy mô lớn | DR cho fulfillment microservice: replication async, phát lại Entity Mutation Log, GSLB, app chịu gián đoạn. | [[walmart-2019-bcdr-microservices]] |

## Concept liên quan
- [[chon-database-theo-workload]]
- [[do-tin-cay-va-multi-region]]
- [[failover-va-replica]]
- [[giao-dich-phan-tan]]
- [[hot-partition-va-thundering-herd]]
