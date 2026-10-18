---
type: "company"
name: "Expedia"
years: "2018–2020"
sources: 2
---
# Expedia

## Mạch tiến hoá
Bài đánh giá (2018) vì sao chuyển từ Cassandra sang DynamoDB: đổi khả năng tinh chỉnh (latency dưới 1 ms) lấy vận hành và capacity planning đơn giản; kèm danh sách khi nào không nên chuyển [[expedia-2018-cassandra-sang-dynamodb]]. Năm 2020, một bài hướng dẫn nội bộ giải thích vì sao bật HPA trên Kubernetes chưa đồng nghĩa có autoscaling chạy được [[expedia-2020-hpa]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2018 | 3. Quy mô lớn | So sánh Cassandra và DynamoDB: replica, consistency, partition, batch, vận hành, capacity planning. | [[expedia-2018-cassandra-sang-dynamodb]] |
| 2020 | 3. Quy mô lớn | Bài hướng dẫn HPA: target utilization, spike bị trung bình che, trễ khởi động, maxReplicas. | [[expedia-2020-hpa]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[tu-dong-hoa-van-hanh]]
