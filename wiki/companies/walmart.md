---
type: "company"
name: "Walmart"
years: "2017–2017"
sources: 1
---
# Walmart

## Mạch tiến hoá
Nhiều team ở Walmart dùng Cassandra làm nguồn chính (hàng chục tới hàng trăm nghìn ops/giây). Năm bài học (2017): shard key nhân tạo chống partition lệch, tách Solr khỏi Cassandra, không đọc/ghi cả hàng, cẩn thận với collection (tombstone), tinh chỉnh driver [[walmart-2017-scale-cassandra]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2017 | 2. Tăng trưởng | Năm cái bẫy khi scale Cassandra: shard key cho partition, SolrCloud riêng, ghi theo trường, Set thay List, driver. | [[walmart-2017-scale-cassandra]] |

## Concept liên quan
- [[chon-database-theo-workload]]
- [[hot-partition-va-thundering-herd]]
