---
type: "company"
name: "Wix"
years: "2015–2022"
sources: 9
---
# Wix

## Mạch tiến hoá
Năm 2015 Wix dùng MySQL như một kho key/value (blob, không join, không transaction, GUID do client sinh) cho bảng phân giải URL → site, active-active 3 DC, đọc khoảng 1 ms; theo Wix, "MySQL là NoSQL tốt hơn" [[wix-2015-mysql-thay-nosql]]. Năm 2021, Wix Inbox chuyển dữ liệu chat từ Cassandra tự quản (hot spot theo chatroom) sang DynamoDB bằng ba cách tuỳ thuộc tính dữ liệu [[wix-2021-3-cach-migrate-db]]. Năm 2022, sau khi bỏ cách dựng cache từ Kafka compact topic (khởi động pod quá chậm), họ làm thư viện cache chung trên DynamoDB Global Table với CDC phát qua Kafka [[wix-2022-cache-cross-region]]. Năm 2020, team data-streams tổng kết sáu mẫu event-driven trên Kafka cho hơn 1.400 microservice [[wix-2020-6-event-driven-patterns-phan-1]] [[wix-2020-6-event-driven-patterns-phan-2]]. Về CI/CD, cổng Lifecycle nối build, artifact, production và monitoring cho khoảng 1.000 developer (2020) [[wix-2020-sap-xep-ci-cd]]. Năm 2021, Wix kể cách đưa hàng triệu site lên cache nhiều tầng bằng việc tách dữ liệu riêng của khách khỏi HTML [[wix-2021-hieu-nang-website-ha-tang]], và cách chạy code backend của người dùng trên pool warm pod [[wix-2021-velo-nhieu-container]]. Cũng năm 2015, hệ experiment PETRI (A/B test và feature toggle dùng chung cơ chế) được viết lại và open source; incident tương thích tiến với loại filter mới dẫn tới quy tắc "loại lạ thì thí nghiệm vô hiệu" [[wix-2015-petri-ab-testing]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2015 | 2. Tăng trưởng | MySQL làm key/value cho routes/sites (khoảng 100 triệu bản ghi), active-active 3 DC, đọc khoảng 1 ms. | [[wix-2015-mysql-thay-nosql]] |
| 2015 | 2. Tăng trưởng | PETRI, hệ experiment thế hệ ba (A/B + feature toggle), open source; client cũ kẹt khi gặp loại filter mới, sửa bằng UnrecognizedFilter. | [[wix-2015-petri-ab-testing]] |
| 2019 | 3. Quy mô lớn | Hiệu năng site: SSR, cache HTML ở hơn 15 region (Varnish + Kafka), tách dữ liệu khách ra endpoint riêng, ETag, CDN, Brotli; CWV tốt tăng 10 lần (bài 2021). | [[wix-2021-hieu-nang-website-ha-tang]] |
| 2020 | 3. Quy mô lớn | Phần 1 của sáu mẫu event-driven trên Kafka (hơn 1.400 microservice): consume and project, event-driven tới trình duyệt, KV trong RAM bằng compacted topic. | [[wix-2020-6-event-driven-patterns-phan-1]] |
| 2020 | 3. Quy mô lớn | Phần 2: schedule and forget, events in transactions (exactly-once), atomic KV store đếm batch. | [[wix-2020-6-event-driven-patterns-phan-2]] |
| 2020 | 2. Tăng trưởng | Cổng CI Lifecycle: từ TeamCity + FTP tay (khoảng 2011) lên khoảng 1.000 developer; SNAPSHOT → RC → GA, microservice nghe event qua Kafka. | [[wix-2020-sap-xep-ci-cd]] |
| 2021 | 3. Quy mô lớn | Cassandra → DynamoDB: migrate theo vòng đời, lặp toàn bộ (bỏ), tăng dần theo phòng chat. | [[wix-2021-3-cach-migrate-db]] |
| 2021 | 3. Quy mô lớn | Velo trên Kore (Kubernetes): pool warm pod gắn tạm theo site, site lớn thêm từng pod một. | [[wix-2021-velo-nhieu-container]] |
| 2022 | 3. Quy mô lớn | Thư viện cache xuyên region: DynamoDB Global Table + CDC qua Kafka cập nhật cache trong pod ở mọi region. | [[wix-2022-cache-cross-region]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[cdn-va-edge]]
- [[chon-database-theo-workload]]
- [[ci-va-build-quy-mo-lon]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[giao-dich-phan-tan]]
- [[hot-partition-va-thundering-herd]]
- [[idempotency-va-dedup]]
- [[key-value-store]]
- [[kien-truc-frontend]]
- [[migration-khong-downtime]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-noi-bo-cho-service]]
- [[scale-doc-truoc]]
- [[sinh-id-phan-tan]]
- [[thu-nghiem-ab-va-experimentation]]
