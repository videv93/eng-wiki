---
type: "company"
name: "Memgraph"
years: "2026–2026"
sources: 3
---
# Memgraph

## Mạch tiến hoá
Memgraph là công ty graph database. Năm 2026 họ bỏ colocation tự giữ máy cho CI và benchmark sang thuê Hetzner, chi phí giảm khoảng một nửa; CI chạy trên vCPU dùng chung, benchmark trên bare metal để giảm nhiễu [[memgraph-2026-chuyen-sang-hetzner]]. Cùng năm, telemetry sản phẩm được dựng quanh S3 làm source of truth, gom thành Parquet hằng đêm và query trong ClickHouse bằng cột JSON [[memgraph-2026-telemetry-stack]]. Vector index được đặt trong cùng storage engine với đồ thị thay vì một kho riêng, và bản 3.8.0 giảm khoảng hai phần ba RAM của nó [[memgraph-2026-single-store-vector-index]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 4. Điều chỉnh | Colocation → Hetzner: chi phí −50%, build nhanh hơn 35%, benchmark trên bare metal (phương sai thấp hơn hơn 10 lần so với vCPU dùng chung). | [[memgraph-2026-chuyen-sang-hetzner]] |
| 2026 | 2. Tăng trưởng | Telemetry sản phẩm: Lambda → S3 thô → Glue gom Parquet theo ngày → ClickHouse cột JSON → Grafana. | [[memgraph-2026-telemetry-stack]] |
| 2026 | 2. Tăng trưởng | (Nhà cung cấp) Vector index trong cùng storage engine: khoá là con trỏ đỉnh, một bản vector; RAM giảm 66–76% ở 3.8.0. | [[memgraph-2026-single-store-vector-index]] |

## Concept liên quan
- [[batching-va-round-trip]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[pipeline-du-lieu-va-analytics]]
- [[tach-compute-va-storage]]
- [[vector-search-va-index-ann]]
