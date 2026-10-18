---
type: "company"
name: "Redis"
years: "2026–2026"
sources: 1
---
# Redis

## Mạch tiến hoá
Nguồn duy nhất của Redis (công ty) trong wiki là bài về atomic slot migration ở Redis 8.4: Redis Cluster dời hash slot giữa shard bằng cách chép snapshot của cả slot kèm luồng delta rồi chuyển quyền một lần, thay cho việc `MIGRATE` từng key với redirect, lệnh nhiều key lỗi và trạng thái lơ lửng khi hỏng giữa chừng; theo benchmark của Redis, nhanh tới 30 lần [[redis-2026-atomic-slot-migration]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 3. Quy mô lớn | (Nhà cung cấp) Atomic slot migration (Redis 8.4): chép cả slot + delta, chuyển quyền nguyên tử; scale 3 → 4 shard trong 6,4 giây, nhanh tới 30 lần. | [[redis-2026-atomic-slot-migration]] |

## Concept liên quan
- [[hot-partition-va-thundering-herd]]
- [[migration-khong-downtime]]
- [[sharding-va-tach-database]]
