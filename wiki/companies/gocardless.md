---
type: "company"
name: "GoCardless"
years: "2015–2020"
sources: 6
---
# GoCardless

## Mạch tiến hoá
Công ty thanh toán chạy Postgres trên bare-metal. Hai bài cho thấy hai mặt của độ tin cậy DB: một migration schema "vô hại" gây 15 giây downtime vì queue lock [[gocardless-2015-postgres-migration-khong-downtime]], và một lần primary hỏng mà Pacemaker không promote được, gây 1 giờ 50 phút downtime [[gocardless-2017-incident-postgres]]. Năm 2020, một chứng chỉ TLS của Vault (phụ thuộc của gần mọi service) không được nạp lại sau khi gia hạn, kéo sập toàn bộ dịch vụ 22 phút [[gocardless-2020-su-co-vault-tls]]. Bài học về queue lock dẫn tới Nandi (khoảng 2020), một compiler migration chỉ cho phép thao tác an toàn [[gocardless-2020-postgres-migration-rails]]. Năm 2019, khi DB khoảng 2 TB, một incident hiệu năng dẫn GoCardless vào bên trong query planner: thống kê sai làm planner chọn quét cả bảng [[gocardless-2019-postgres-query-planner]]. Cuối 2020, một đội kể cách nén tin Pub/Sub để giảm chi phí khi migrate log [[gocardless-2020-nen-pubsub]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2015 | 2. Tăng trưởng | Incident 15 giây do lock AccessExclusive khi thêm foreign key; dùng lock_timeout, chia nhỏ DDL. | [[gocardless-2015-postgres-migration-khong-downtime]] |
| 2017 | 2. Tăng trưởng | Sập 1h50 vì Pacemaker không promote; dựng cluster mới, chuyển bằng PgBouncer tạm dừng query. | [[gocardless-2017-incident-postgres]] |
| 2019 | 2. Tăng trưởng | Query LIMIT 1 trên bảng gần nửa tỉ dòng đột ngột chậm: n_distinct ước thiếu hai bậc do ANALYZE lấy mẫu theo page; tăng statistics target lên 5.000. | [[gocardless-2019-postgres-query-planner]] |
| 2020 | 3. Quy mô lớn | Sập 22 phút: chứng chỉ TLS của Vault đã gia hạn nhưng chưa được nạp; envconsul kéo chết app khi gia hạn lease thất bại. | [[gocardless-2020-su-co-vault-tls]] |
| 2020 | 3. Quy mô lớn | Nandi: DSL migration chỉ cho thao tác an toàn về lock, phân tích tĩnh, gần 600 migration. | [[gocardless-2020-postgres-migration-rails]] |
| 2020 | 2. Tăng trưởng | Nén log JSON qua Pub/Sub còn 12%; nén WAL để replica khỏi đứng. | [[gocardless-2020-nen-pubsub]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[compression]]
- [[connection-pooling-va-database-proxy]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[failover-va-replica]]
- [[migration-khong-downtime]]
- [[query-planner-va-hieu-nang-truy-van]]
- [[su-co-va-postmortem]]
- [[tu-dong-hoa-van-hanh]]
