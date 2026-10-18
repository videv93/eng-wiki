---
type: "company"
name: "ClickHouse"
years: "2025–2026"
sources: 3
---
# ClickHouse

## Mạch tiến hoá
ClickHouse Cloud có thêm Postgres managed, và với dịch vụ đó WAL archival là thứ bảo đảm khôi phục được. Năm 2026, khi đưa Postgres vào môi trường ít tài nguyên, họ viết lại WAL-G (Go) thành WAL-RUS (Rust) để bộ nhớ dự đoán được, giữ tương thích hai chiều với WAL-G; đây là bài của nhà cung cấp và số liệu do họ tự đo [[clickhouse-2026-wal-rus]]. Một năm trước đó (2025), ClickHouse kể về hệ log nội bộ LogHouse của chính họ: lên hơn 100 PB, nguồn lớn nhất chuyển từ OpenTelemetry sang một scraper riêng, theo ClickHouse xử lý gấp 20 lần sự kiện với dưới 10% CPU [[clickhouse-2025-observability-100pb]]. Năm 2025, ClickHouse quảng bá connector CDC từ TimescaleDB, cho migrate từng bước hay cho hai kho cùng tồn tại [[clickhouse-2025-cdc-timescale]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2025 | 3. Quy mô lớn | LogHouse lên 100 PB: thay OpenTelemetry bằng SysEx (pull system tables, chép byte nguyên bản) cho nguồn lớn nhất; wide event (bài nhà cung cấp). | [[clickhouse-2025-observability-100pb]] |
| 2025 | 2. Tăng trưởng | (Bài sản phẩm) CDC từ Postgres/TimescaleDB sang ClickHouse: snapshot song song theo ctid, xử lý chunk của hypertable, theo dõi replication slot. | [[clickhouse-2025-cdc-timescale]] |
| 2026 | 4. Điều chỉnh | WAL-RUS: viết lại WAL-G bằng Rust cho bộ nhớ dự đoán được, tương thích archive hai chiều. | [[clickhouse-2026-wal-rus]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[doi-ngon-ngu-va-runtime]]
- [[failover-va-replica]]
- [[migration-khong-downtime]]
- [[observability-va-monitoring]]
- [[pipeline-du-lieu-va-analytics]]
