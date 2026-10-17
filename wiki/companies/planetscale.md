---
type: "company"
name: "PlanetScale"
years: "2025–2026"
sources: 4
---
# PlanetScale

## Mạch tiến hoá
Nhà cung cấp DB managed (Vitess, Postgres). Trong sự cố AWS us-east-1 tháng 10/2025, tách control plane khỏi data plane giúp DB của khách chạy tiếp khi control plane sập [[planetscale-2025-su-co-aws-us-east-1]]. Bài lịch sử shard Postgres (2026) là góc nhìn của nhà cung cấp, dẫn tới sản phẩm Neki [[planetscale-2026-lich-su-shard-postgres]]. Một bài khái niệm khác (2025) so sánh CDC và HA giữa Postgres và MySQL [[planetscale-2025-postgres-ha-cdc]]. Năm 2026 PlanetScale thêm Traffic Control: load shedding ngay trong extension Postgres [[planetscale-2026-traffic-control]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2025 | 3. Quy mô lớn | Sự cố AWS us-east-1: control plane sập, data plane chạy tiếp; giữ máy, bin-pack vtgate, reparent tránh phân vùng mạng. | [[planetscale-2025-su-co-aws-us-east-1]] |
| 2025 | 3. Quy mô lớn | Bài khái niệm: logical slot của Postgres ràng buộc failover với CDC; GTID của MySQL thì không. | [[planetscale-2025-postgres-ha-cdc]] |
| 2026 | 4. Điều chỉnh | Tổng quan lịch sử shard (Vitess, PL/Proxy, Citus, Spanner) và lập luận cho shard tường minh trên Postgres thật. | [[planetscale-2026-lich-su-shard-postgres]] |
| 2026 | 3. Quy mô lớn | Database Traffic Control: chặn query trước khi chạy theo budget, leaky bucket đảo ngược. | [[planetscale-2026-traffic-control]] |

## Concept liên quan
- [[chon-database-theo-workload]]
- [[do-tin-cay-va-multi-region]]
- [[failover-va-replica]]
- [[load-shedding-va-backpressure]]
- [[sharding-va-tach-database]]
- [[su-co-va-postmortem]]
