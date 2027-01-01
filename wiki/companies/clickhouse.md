---
type: "company"
name: "ClickHouse"
years: "2023–2026"
sources: 10
---
# ClickHouse

## Mạch tiến hoá
ClickHouse Cloud có thêm Postgres managed, và với dịch vụ đó WAL archival là thứ bảo đảm khôi phục được. Năm 2026, khi đưa Postgres vào môi trường ít tài nguyên, họ viết lại WAL-G (Go) thành WAL-RUS (Rust) để bộ nhớ dự đoán được, giữ tương thích hai chiều với WAL-G; đây là bài của nhà cung cấp và số liệu do họ tự đo [[clickhouse-2026-wal-rus]]. Một năm trước đó (2025), ClickHouse kể về hệ log nội bộ LogHouse của chính họ: lên hơn 100 PB, nguồn lớn nhất chuyển từ OpenTelemetry sang một scraper riêng, theo ClickHouse xử lý gấp 20 lần sự kiện với dưới 10% CPU [[clickhouse-2025-observability-100pb]]. Năm 2025, ClickHouse quảng bá connector CDC từ TimescaleDB, cho migrate từng bước hay cho hai kho cùng tồn tại [[clickhouse-2025-cdc-timescale]]. Một bài 2026 kể lại hệ của khách hàng LinkedIn: tracing rồi metadata metric trên ClickHouse, migrate trong suốt nhờ gateway [[clickhouse-2026-linkedin-tracing-sang-metric]]. Về hệ nội bộ, DWH của chính ClickHouse bắt đầu năm 2022 bằng batch theo giờ, ghi idempotent và insert đủ quorum [[clickhouse-2023-internal-data-warehouse]]; một năm sau nó lên 470 TB nén, thêm dbt, tách DAG khổng lồ và dữ liệu gần thời gian thực [[clickhouse-2024-data-warehouse-mot-nam-sau]]. Năm 2025 họ tự viết kubenetmon để đo chi phí network theo workload vì không công cụ nào có cả số byte lẫn ngữ cảnh [[clickhouse-2025-kubenetmon]]. Năm 2026, schema log/trace thừa hưởng từ OpenTelemetry của ClickStack được làm lại theo benchmark lặp lại được [[clickhouse-2026-clickstack-nhanh-5-lan]]. Năm 2024, bài cập nhật về observability dựa trên SQL nêu chỗ yếu của kiểu Map cho thuộc tính động và các bài học triển khai cho khách [[clickhouse-2024-tien-hoa-observability-sql]]. Năm 2026, native protocol gom các packet nhỏ ở cuối query để bớt một round-trip [[clickhouse-2026-tail-latency-32ms]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2022 | 2. Tăng trưởng | DWH nội bộ: batch theo giờ qua S3, không CDC, ReplacingMergeTree + insert_quorum=3, một DAG chính; khoảng 40.000 query/ngày, 13 TB nén (2023). | [[clickhouse-2023-internal-data-warehouse]] |
| 2024 | 3. Quy mô lớn | (Khách LinkedIn) Tracing trên ClickHouse: 0,8 nghìn tỉ span/ngày ở 1% mẫu; 2025–2026 gom metadata 13 tỉ metric từ ba hệ về một shard sau gateway. | [[clickhouse-2026-linkedin-tracing-sang-metric]] |
| 2024 | 2. Tăng trưởng | DWH một năm sau: 19 nguồn, 470 TB nén; dbt, tách DAG lớn thành 9 tiến trình; thêm dữ liệu gần thời gian thực; định tách compute theo workload. | [[clickhouse-2024-data-warehouse-mot-nam-sau]] |
| 2024 | 3. Quy mô lớn | Observability dựa trên SQL một năm sau: kiểu JSON viết lại thay Map cho thuộc tính OTel, materialized view, TimeSeries engine thử nghiệm cho Prometheus. | [[clickhouse-2024-tien-hoa-observability-sql]] |
| 2025 | 3. Quy mô lớn | LogHouse lên 100 PB: thay OpenTelemetry bằng SysEx (pull system tables, chép byte nguyên bản) cho nguồn lớn nhất; wide event (bài nhà cung cấp). | [[clickhouse-2025-observability-100pb]] |
| 2025 | 2. Tăng trưởng | (Bài sản phẩm) CDC từ Postgres/TimescaleDB sang ClickHouse: snapshot song song theo ctid, xử lý chunk của hypertable, theo dõi replication slot. | [[clickhouse-2025-cdc-timescale]] |
| 2025 | 3. Quy mô lớn | kubenetmon: đo lưu lượng từng kết nối bằng conntrack, gắn nhãn Kubernetes ở server stateless, SummingMergeTree; tìm ra egress và cross-AZ đắt. | [[clickhouse-2025-kubenetmon]] |
| 2026 | 4. Điều chỉnh | WAL-RUS: viết lại WAL-G bằng Rust cho bộ nhớ dự đoán được, tương thích archive hai chiều. | [[clickhouse-2026-wal-rus]] |
| 2026 | 3. Quy mô lớn | ClickStack: benchmark cố định rồi đổi primary key (bucket 5 phút), text index thay bloom filter, index cho Map, rollup autocomplete; query nhanh hơn 5 lần. | [[clickhouse-2026-clickstack-nhanh-5-lan]] |
| 2026 | 3. Quy mô lớn | Gom packet cuối query, bớt một round-trip sau lúc kết nối nằm yên. | [[clickhouse-2026-tail-latency-32ms]] |

## Concept liên quan
- [[backup-va-restore]]
- [[batching-va-round-trip]]
- [[chi-phi-ha-tang]]
- [[dns-va-network]]
- [[doi-ngon-ngu-va-runtime]]
- [[failover-va-replica]]
- [[migration-khong-downtime]]
- [[observability-va-monitoring]]
- [[olap-va-query-engine]]
- [[pipeline-du-lieu-va-analytics]]
- [[query-planner-va-hieu-nang-truy-van]]
- [[tach-compute-va-storage]]
- [[timeout-va-tail-latency]]
- [[tracing-phan-tan]]
- [[transport-protocol]]
- [[xac-thuc-va-phan-quyen]]
