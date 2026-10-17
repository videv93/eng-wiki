---
type: "company"
name: "Redpanda"
years: "2025–2025"
sources: 1
---
# Redpanda

## Mạch tiến hoá
Streaming tương thích Kafka, Redpanda Cloud chạy BYOC trên ba cloud. Trong sự cố GCP 12/6/2025, theo Redpanda, hàng trăm cluster không bị ảnh hưởng vì không có metadata hay dịch vụ quan trọng nằm ngoài cluster (cell-based); chỉ alerting thuê ngoài mất thông báo [[redpanda-2025-su-co-gcp]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2025 | 3. Quy mô lớn | Sự cố GCP: cell-based, NVMe cục bộ, RF ≥ 3; một cluster staging mất node; observability tự host. | [[redpanda-2025-su-co-gcp]] |

## Concept liên quan
- [[do-tin-cay-va-multi-region]]
- [[su-co-va-postmortem]]
