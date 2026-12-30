---
type: "company"
name: "Medium"
years: "2015–2020"
sources: 5
---
# Medium

## Mạch tiến hoá
Năm 2015 Medium gặp throttle trên DynamoDB dù tổng capacity còn dư, vì capacity bị chia cho các partition ẩn; họ tự dựng access log qua ELK để tìm hot key [[medium-2015-hotspot-dynamodb]]. Đầu 2018 Medium chuyển monolith Node.js có từ 2012 sang microservice một cách có hệ thống, với nguyên tắc mỗi loại dữ liệu chỉ một service sở hữu và một nền tảng chung lo network, RPC, deploy, observability [[medium-2018-microservice-architecture]]. Hai năm sau, email digest hằng ngày chạm trần queue; sửa bằng cách tách queue, bỏ việc vô ích, và rải đều tải tới service gợi ý của team khác [[medium-2020-email-digest]]. Năm 2016, Medium open source công cụ đưa dữ liệu DynamoDB sang Spark để backup và nạp warehouse mà không ăn hết capacity của bảng production [[medium-2016-dynamodb-spark]]. Bài tổng quan stack khoảng 2016 cho thấy hệ lớn lên theo từng vấn đề: Redis trước DynamoDB vì hot key, Aurora và Neo4j cho kiểu truy vấn khác, và khoảng một chục service tách theo tần suất thay đổi chung [[medium-2016-tech-stack]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2012 | 2. Tăng trưởng | Stack lúc ra mắt (Node, DynamoDB, SQS) → khoảng 2016: khoảng một chục service, Redis trước Dynamo vì hot key, Aurora, Neo4j, Redshift + Conduit, CDN nhiều nhà cung cấp giữ hot cache (năm ước lượng). | [[medium-2016-tech-stack]] |
| 2015 | 2. Tăng trưởng | Phát hiện hot key trên DynamoDB bằng access log tự ghi + ELK. | [[medium-2015-hotspot-dynamodb]] |
| 2016 | 2. Tăng trưởng | Data source Spark cho DynamoDB: scan song song có rate limiting, backup ra S3 rồi nạp Redshift/Databricks. | [[medium-2016-dynamodb-spark]] |
| 2018 | 2. Tăng trưởng | Monolith Node.js (từ 2012) chuyển có hệ thống sang microservice: không dùng chung storage, Istio, gRPC, BBFD. | [[medium-2018-microservice-architecture]] |
| 2020 | 2. Tăng trưởng | Email digest chạm trần queue SQS: tách queue, chỉ sinh cho user hoạt động, rải tải tới service gợi ý. | [[medium-2020-email-digest]] |

## Concept liên quan
- [[chon-database-theo-workload]]
- [[event-driven-va-message-queue]]
- [[hot-partition-va-thundering-herd]]
- [[key-value-store]]
- [[load-shedding-va-backpressure]]
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
- [[notification-platform]]
- [[pipeline-du-lieu-va-analytics]]
