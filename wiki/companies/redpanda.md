---
type: "company"
name: "Redpanda"
years: "2025–2026"
sources: 3
---
# Redpanda

## Mạch tiến hoá
Streaming tương thích Kafka, Redpanda Cloud chạy BYOC trên ba cloud. Trong sự cố GCP 12/6/2025, theo Redpanda, hàng trăm cluster không bị ảnh hưởng vì không có metadata hay dịch vụ quan trọng nằm ngoài cluster (cell-based); chỉ alerting thuê ngoài mất thông báo [[redpanda-2025-su-co-gcp]]. Năm 2026 Redpanda giới thiệu hai cách chịu mất region: shadow link sao chép bất đồng bộ giữ nguyên offset [[redpanda-2026-shadow-linking]] và stretch cluster một cụm Raft trải nhiều region, kèm probe để rolling restart theo trạng thái replica thật [[redpanda-2026-stretch-cluster]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2025 | 3. Quy mô lớn | Sự cố GCP: cell-based, NVMe cục bộ, RF ≥ 3; một cluster staging mất node; observability tự host. | [[redpanda-2025-su-co-gcp]] |
| 2026 | 3. Quy mô lớn | Shadow link: sao chép bất đồng bộ giữ offset cho DR, active-passive (bài nhà cung cấp). | [[redpanda-2026-shadow-linking]] |
| 2026 | 3. Quy mô lớn | Stretch cluster: một cụm Raft trải nhiều region (RPO = 0); probe trước/sau restart broker (bài nhà cung cấp). | [[redpanda-2026-stretch-cluster]] |

## Concept liên quan
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[failover-va-replica]]
- [[su-co-va-postmortem]]
