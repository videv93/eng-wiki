---
type: "company"
name: "ClickHouse"
years: "2026–2026"
sources: 1
---
# ClickHouse

## Mạch tiến hoá
ClickHouse Cloud có thêm Postgres managed, và với dịch vụ đó WAL archival là thứ bảo đảm khôi phục được. Năm 2026, khi đưa Postgres vào môi trường ít tài nguyên, họ viết lại WAL-G (Go) thành WAL-RUS (Rust) để bộ nhớ dự đoán được, giữ tương thích hai chiều với WAL-G; đây là bài của nhà cung cấp và số liệu do họ tự đo [[clickhouse-2026-wal-rus]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 4. Điều chỉnh | WAL-RUS: viết lại WAL-G bằng Rust cho bộ nhớ dự đoán được, tương thích archive hai chiều. | [[clickhouse-2026-wal-rus]] |

## Concept liên quan
- [[doi-ngon-ngu-va-runtime]]
- [[failover-va-replica]]
