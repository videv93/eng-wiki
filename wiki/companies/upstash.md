---
type: "company"
name: "Upstash"
years: "2026–2026"
sources: 3
---
# Upstash

## Mạch tiến hoá
Nhà cung cấp Redis serverless. Sau vụ mất một AZ của AWS tháng 5/2026, họ mô tả failover multi-AZ: bầu replica có số thứ tự ghi cao nhất, từ chối promote bản thiếu, trộn sau split-brain, backpressure lên ghi khi replica trễ, read-your-writes khi đọc replica [[upstash-2026-redis-khi-mat-az]]. QStash (2026) thêm backpressure theo bộ nhớ và chặn tạm endpoint treo của khách [[upstash-2026-qstash-tin-cay]]. Upstash cũng mô tả lớp giám sát từ bên ngoài: mỗi replica một check, và sự cố chỉ đóng khi check bên ngoài xanh lại [[upstash-2026-uptime-monitoring]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 3. Quy mô lớn | Multi-AZ Redis: bầu theo sequence, tạm dừng ghi nếu không có bản đủ mới, DNS biết HA, đọc cục bộ theo AZ. | [[upstash-2026-redis-khi-mat-az]] |
| 2026 | 3. Quy mô lớn | QStash: pool Redis, process đối xứng; dừng fetch khi gần OOM, HostBlocker, log SQLite → Elasticsearch. | [[upstash-2026-qstash-tin-cay]] |
| 2026 | 3. Quy mô lớn | Giám sát từ bên ngoài: check từng replica mỗi phút từ 18 nơi, benchmark latency, QStash check bằng message thật. | [[upstash-2026-uptime-monitoring]] |

## Concept liên quan
- [[event-driven-va-message-queue]]
- [[failover-va-replica]]
- [[load-shedding-va-backpressure]]
- [[migration-khong-downtime]]
- [[observability-va-monitoring]]
- [[scale-doc-truoc]]
- [[su-co-va-postmortem]]
- [[tu-dong-hoa-van-hanh]]
- [[xu-ly-su-co-va-on-call]]
