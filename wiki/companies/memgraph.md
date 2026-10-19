---
type: "company"
name: "Memgraph"
years: "2026–2026"
sources: 2
---
# Memgraph

## Mạch tiến hoá
Nguồn duy nhất của Memgraph (công ty database) trong wiki: năm 2026 họ bỏ colocation tự giữ máy cho CI và benchmark sang thuê Hetzner, chi phí giảm khoảng một nửa; CI chạy trên vCPU dùng chung, benchmark trên bare metal để giảm nhiễu [[memgraph-2026-chuyen-sang-hetzner]]. Cùng năm, telemetry sản phẩm được dựng quanh S3 làm nguồn sự thật, gom thành Parquet hằng đêm và query trong ClickHouse bằng cột JSON [[memgraph-2026-telemetry-stack]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 4. Điều chỉnh | Colocation → Hetzner: chi phí −50%, build nhanh hơn 35%, benchmark trên bare metal (phương sai thấp hơn hơn 10 lần so với vCPU dùng chung). | [[memgraph-2026-chuyen-sang-hetzner]] |
| 2026 | 2. Tăng trưởng | Telemetry sản phẩm: Lambda → S3 thô → Glue gom Parquet theo ngày → ClickHouse cột JSON → Grafana. | [[memgraph-2026-telemetry-stack]] |

## Concept liên quan
- [[batching-va-round-trip]]
- [[chi-phi-ha-tang]]
- [[pipeline-du-lieu-va-analytics]]
- [[tach-compute-va-storage]]
