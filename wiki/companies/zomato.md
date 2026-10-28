---
type: "company"
name: "Zomato"
years: "2016–2016"
sources: 1
---
# Zomato

## Mạch tiến hoá
Năm 2016 Zomato chuyển Food Feed từ Redis (thiếu HA phân tán khi đó) sang Cassandra; lần đầu thất bại vì EBS giới hạn IO, rollback, chuyển sang ổ cục bộ rồi migrate không downtime [[zomato-2016-feed-redis-sang-cassandra]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2016 | 2. Tăng trưởng | Feed Redis → Cassandra (2 DC × 3 node, khoảng 60 triệu key); dual write; EBS là nút cổ chai. | [[zomato-2016-feed-redis-sang-cassandra]] |

## Concept liên quan
- [[chon-database-theo-workload]]
- [[migration-khong-downtime]]
- [[realtime-va-fan-out]]
