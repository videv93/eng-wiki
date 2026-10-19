---
type: "company"
name: "Wix"
years: "2015–2022"
sources: 6
---
# Wix

## Mạch tiến hoá
Năm 2015 Wix dùng MySQL như một kho key/value (blob, không join, không transaction, GUID do client sinh) cho bảng phân giải URL → site, active-active 3 DC, đọc khoảng 1 ms; theo Wix, "MySQL là NoSQL tốt hơn" [[wix-2015-mysql-thay-nosql]]. Năm 2021, Wix Inbox chuyển dữ liệu chat từ Cassandra tự quản (hot spot theo chatroom) sang DynamoDB bằng ba cách tuỳ thuộc tính dữ liệu [[wix-2021-3-cach-migrate-db]]. Năm 2022, sau khi bỏ cách dựng cache từ Kafka compact topic (khởi động pod quá chậm), họ làm thư viện cache chung trên DynamoDB Global Table với CDC phát qua Kafka [[wix-2022-cache-cross-region]]. Năm 2020, team data-streams tổng kết sáu mẫu event-driven trên Kafka cho hơn 1.400 microservice [[wix-2020-6-event-driven-patterns-phan-1]] [[wix-2020-6-event-driven-patterns-phan-2]]. Về CI/CD, cổng Lifecycle nối build, artifact, production và monitoring cho khoảng 1.000 developer (2020) [[wix-2020-sap-xep-ci-cd]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2015 | 2. Tăng trưởng | MySQL làm key/value cho routes/sites (khoảng 100 triệu bản ghi), active-active 3 DC, đọc khoảng 1 ms. | [[wix-2015-mysql-thay-nosql]] |
| 2020 | 3. Quy mô lớn | Phần 1 của sáu mẫu event-driven trên Kafka (hơn 1.400 microservice): consume and project, event-driven tới trình duyệt, KV trong RAM bằng compacted topic. | [[wix-2020-6-event-driven-patterns-phan-1]] |
| 2020 | 3. Quy mô lớn | Phần 2: schedule and forget, events in transactions (exactly-once), atomic KV store đếm batch. | [[wix-2020-6-event-driven-patterns-phan-2]] |
| 2020 | 2. Tăng trưởng | Cổng CI Lifecycle: từ TeamCity + FTP tay (khoảng 2011) lên khoảng 1.000 developer; SNAPSHOT → RC → GA, microservice nghe event qua Kafka. | [[wix-2020-sap-xep-ci-cd]] |
| 2021 | 3. Quy mô lớn | Cassandra → DynamoDB: migrate theo vòng đời, lặp toàn bộ (bỏ), tăng dần theo phòng chat. | [[wix-2021-3-cach-migrate-db]] |
| 2022 | 3. Quy mô lớn | Thư viện cache xuyên region: DynamoDB Global Table + CDC qua Kafka cập nhật cache trong pod ở mọi region. | [[wix-2022-cache-cross-region]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[chon-database-theo-workload]]
- [[ci-va-build-quy-mo-lon]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[giao-dich-phan-tan]]
- [[hot-partition-va-thundering-herd]]
- [[migration-khong-downtime]]
- [[nen-tang-noi-bo-cho-service]]
- [[scale-doc-truoc]]
- [[sinh-id-phan-tan]]
