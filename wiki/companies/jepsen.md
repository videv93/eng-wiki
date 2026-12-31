---
type: "company"
name: "Jepsen"
years: "2013–2025"
sources: 7
---
# Jepsen

## Mạch tiến hoá
Jepsen là dự án kiểm thử độc lập về tính an toàn của database và hệ phân tán, không phải một công ty kể về hệ của mình; báo cáo 6/2020 áp công cụ Elle lên PostgreSQL một node và tìm ra chế độ "serializable" không serializable vì một bug có từ 2011, điều mà bộ test chọn tay lâu năm bỏ sót [[jepsen-2020-postgresql-12-3]]. Báo cáo 12/2023 về MySQL 8.0.34 cho thấy "Repeatable Read" mặc định của InnoDB yếu hơn tên gọi (lost update, đọc không lặp lại được) và "Serializable" của RDS vi phạm serializability khi đọc từ replica [[jepsen-2023-mysql-8-0-34]]: cùng một tên mức isolation, mỗi hệ một ngữ nghĩa. Các báo cáo khác cho thấy cùng một mẫu qua hơn một thập kỷ: năm 2013, thiết kế replication của Kafka 0.8 mất một nửa số ghi đã ack khi ISR co về một node [[jepsen-2013-kafka-0-8]], và Cassandra mất ghi khi sửa cell do last-write-wins [[jepsen-2013-cassandra-2-0]]; năm 2022 Redpanda ghi trùng với cấu hình mặc định [[jepsen-2022-redpanda-21-10-1]]; năm 2025 RDS for PostgreSQL vi phạm Snapshot Isolation khi đọc từ replica [[jepsen-2025-rds-postgresql-17-4]] và NATS mất dữ liệu khi crash cấp OS vì fsync lười [[jepsen-2025-nats-2-12-1]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2013 | 3. Quy mô lớn | Kafka 0.8 (thiết kế replication): ISR co về một node rồi chạy leader election, mất 520/987 ghi đã ack. | [[jepsen-2013-kafka-0-8]] |
| 2013 | 3. Quy mô lớn | Cassandra 2.0.0: last-write-wins mất 28% ghi khi sửa cell, row isolation theo xác suất, lightweight transaction mất 1–5% ghi. | [[jepsen-2013-cassandra-2-0]] |
| 2020 | 3. Quy mô lớn | PostgreSQL 12.3: repeatable read là snapshot isolation; serializable có G2-item do bug phát hiện xung đột (có từ 2011), vá trong bản phụ 8/2020. | [[jepsen-2020-postgresql-12-3]] |
| 2022 | 3. Quy mô lớn | Redpanda 21.10.1: 10 vấn đề (ghi trùng mặc định, aborted read, mất ghi transaction); transaction Kafka không cô lập ghi. | [[jepsen-2022-redpanda-21-10-1]] |
| 2023 | 3. Quy mô lớn | MySQL 8.0.34: Repeatable Read cho G2-item, G-single, lost update, lỗi nhất quán nội bộ trên một node khoẻ; RDS Serializable vi phạm khi replica không giữ thứ tự commit. | [[jepsen-2023-mysql-8-0-34]] |
| 2025 | 3. Quy mô lớn | RDS for PostgreSQL Multi-AZ: Long Fork khi đọc từ replica do thứ tự visibility của primary và WAL khác nhau. | [[jepsen-2025-rds-postgresql-17-4]] |
| 2025 | 3. Quy mô lớn | NATS 2.12.1: fsync mỗi 2 phút + crash OS hoặc file hỏng gây mất message đã ack và split-brain. | [[jepsen-2025-nats-2-12-1]] |

## Concept liên quan
- [[chon-database-theo-workload]]
- [[consensus-va-consistency]]
- [[event-driven-va-message-queue]]
- [[failover-va-replica]]
- [[giao-dich-phan-tan]]
- [[idempotency-va-dedup]]
- [[kiem-thu-do-tin-cay]]
