---
type: "company"
name: "Doximity"
years: "2022–2026"
sources: 5
---
# Doximity

## Mạch tiến hoá
Mọi app Rails dùng Kafka qua gem nội bộ dox-messaging. Năm 2022 họ thay ruby-kafka (heartbeat chung thread, gây rebalancing storm) bằng rdkafka trên librdkafka mà giữ nguyên interface; qua đợt segfault khi rollout, throughput consumer tăng vài lần [[doximity-2022-ruby-kafka]]. Năm 2026 họ thêm CDC để dữ liệu warehouse tươi trong vài phút mà vẫn giữ snapshot batch làm mốc khởi tạo, phục hồi và đối chiếu [[doximity-2026-batch-sang-near-real-time]]. Năm 2025, deploy pipeline dữ liệu được tách khỏi image Airflow bằng manifest trên S3 và một service sync mỗi phút [[doximity-2025-deploy-data-pipeline]]. Tháng 9/2026, newsfeed iOS được chuyển sang SwiftUI không có ngày chuyển nhờ feed server-driven và logic tách khỏi view [[doximity-2026-newsfeed-ios-sang-swiftui]]. Cùng năm 2022, graph DB Neo4j được đưa vào sau Kafka: ghi bất đồng bộ, idempotent, chịu được thứ tự lệch, để lỗi của kho phụ không rollback transaction web [[doximity-2022-tich-hop-neo4j]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2022 | 2. Tăng trưởng | dox-messaging: ruby-kafka → rdkafka; producer registry lazy-load; consumer tối thiểu 400.000 message/phút. | [[doximity-2022-ruby-kafka]] |
| 2022 | 2. Tăng trưởng | Neo4j cạnh Rails: đọc trực tiếp, ghi qua Kafka với upsert idempotent, node stub cho thứ tự lệch, compacted topic (bài 8/2022). | [[doximity-2022-tich-hop-neo4j]] |
| 2025 | 2. Tăng trưởng | Deploy DAG Airflow (hơn 900 DAG): bỏ build vào image + restart, xuất bản lên S3 + manifest, sync mỗi phút; deploy từ 20–30 phút còn khoảng 1 phút. | [[doximity-2025-deploy-data-pipeline]] |
| 2026 | 3. Quy mô lớn | CDC (Debezium → Kafka → Snowflake) bên cạnh snapshot batch: khởi tạo từ snapshot, view base + delta, delete tổng hợp cho cascade; 95% sự kiện dưới 8 phút. | [[doximity-2026-batch-sang-near-real-time]] |
| 2026 | 4. Điều chỉnh | Newsfeed iOS UIKit → SwiftUI tăng dần: section trước trong cell UIKit, rồi đảo cầu nối; rollout theo phần trăm người dùng (bài 9/2026). | [[doximity-2026-newsfeed-ios-sang-swiftui]] |

## Concept liên quan
- [[cdc-va-lakehouse]]
- [[chon-database-theo-workload]]
- [[deploy-va-release-an-toan]]
- [[event-driven-va-message-queue]]
- [[kien-truc-frontend]]
- [[migration-khong-downtime]]
- [[nen-tang-noi-bo-cho-service]]
- [[pipeline-du-lieu-va-analytics]]
- [[stream-processing]]
