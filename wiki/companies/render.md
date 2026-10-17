---
type: "company"
name: "Render"
years: "2024–2025"
sources: 2
---
# Render

## Mạch tiến hoá
Nền tảng PaaS sống sót sự cố AWS us-east-1 (10/2025) nhờ các quyết định nhiều năm: chỉ dùng dịch vụ AWS nền tảng, tự chạy Kubernetes với control plane ngoài us-east-1, và né us-east-1 cho hạ tầng lõi [[render-2025-song-sot-su-co-aws]]. Năm 2024 Render thêm HA cho Postgres managed: standby bất đồng bộ trên phần cứng tách biệt, failover tự động dưới một phút [[render-2024-ha-postgresql]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2024 | 2. Tăng trưởng | HA cho Postgres managed: standby bất đồng bộ, failover tự động sau 30 giây. | [[render-2024-ha-postgresql]] |
| 2025 | 3. Quy mô lớn | Sự cố AWS us-east-1: workload chạy tiếp; giữ min ASG, ưu tiên khách trả phí; thiếu kênh liên lạc dự phòng. | [[render-2025-song-sot-su-co-aws]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[do-tin-cay-va-multi-region]]
- [[failover-va-replica]]
- [[su-co-va-postmortem]]
