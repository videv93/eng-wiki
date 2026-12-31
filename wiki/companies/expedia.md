---
type: "company"
name: "Expedia"
years: "2016–2020"
sources: 5
---
# Expedia

## Mạch tiến hoá
Bài đánh giá (2018) vì sao chuyển từ Cassandra sang DynamoDB: đổi khả năng tinh chỉnh (latency dưới 1 ms) lấy vận hành và capacity planning đơn giản; kèm danh sách khi nào không nên chuyển [[expedia-2018-cassandra-sang-dynamodb]]. Năm 2020, một bài hướng dẫn nội bộ giải thích vì sao bật HPA trên Kubernetes chưa đồng nghĩa có autoscaling chạy được [[expedia-2020-hpa]]. Sớm hơn cả hai, năm 2016 team Media Services kể bài học sau một năm đưa pipeline xử lý ảnh lên AWS, trong đó có việc rời DynamoDB sang Aurora vì tải đột biến, chiều ngược lại với câu chuyện 2018 [[expedia-2016-aws-data-pipeline]]. Năm 2018 một team đặt xác thực ở API Gateway đứng trước ứng dụng, chờ tới khi AWS có NLB để nối vào VPC [[expedia-2018-api-gateway-authn-authz]]. Cùng năm, một bài hướng dẫn nội bộ đưa ra cách chọn partition key trên DynamoDB từ access pattern [[expedia-2018-dynamodb-data-modeling]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2016 | 2. Tăng trưởng | Pipeline xử lý ảnh lên AWS: SQS visibility timeout gây xử lý trùng, S3 không có thư mục thật, rời DynamoDB sang Aurora vì tải đột biến. | [[expedia-2016-aws-data-pipeline]] |
| 2018 | 3. Quy mô lớn | So sánh Cassandra và DynamoDB: replica, consistency, partition, batch, vận hành, capacity planning. | [[expedia-2018-cassandra-sang-dynamodb]] |
| 2018 | 2. Tăng trưởng | Một team đặt xác thực ở API Gateway (SigV4) trước app Fargate qua NLB + VPC Link, giữ logic xác thực ngoài code. | [[expedia-2018-api-gateway-authn-authz]] |
| 2018 | 3. Quy mô lớn | Hướng dẫn data modeling trên DynamoDB: liệt kê query trước khi chọn partition key, write sharding cho hot key, giá của global tables và on-demand (2018). | [[expedia-2018-dynamodb-data-modeling]] |
| 2020 | 3. Quy mô lớn | Bài hướng dẫn HPA: target utilization, spike bị trung bình che, trễ khởi động, maxReplicas. | [[expedia-2020-hpa]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[event-driven-va-message-queue]]
- [[hot-partition-va-thundering-herd]]
- [[key-value-store]]
- [[mo-hinh-hoa-du-lieu]]
- [[tu-dong-hoa-van-hanh]]
- [[xac-thuc-va-phan-quyen]]
