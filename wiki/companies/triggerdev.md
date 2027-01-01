---
type: "company"
name: "Trigger.dev"
years: "2024–2026"
sources: 7
---
# Trigger.dev

## Mạch tiến hoá
Nền tảng background job chạy trên Postgres. Năm 2024 vacuum bị chặn vì xmin horizon kẹt làm bảng queue (Graphile Worker) đầy dead tuple và CPU 99%; failover mới gỡ được [[triggerdev-2024-xmin-horizon-vacuum]]. Năm 2026, để nâng cấp cluster Aurora 56 TB mà không downtime, họ để dữ liệu nguội ở lại, đưa run mới và control plane sang PlanetScale, định tuyến theo ID [[triggerdev-2026-nang-cap-db-56tb]]. Năm 2026 có hai postmortem: ClickHouse managed tự nâng cấp làm runs list và log suy giảm sáu tiếng (đường thực thi không bị ảnh hưởng) [[triggerdev-2026-su-co-runs-list]], và một tính năng mới làm lộ bug sync khiến biến môi trường bị xoá [[triggerdev-2026-su-co-vercel-env]]. Năm 2025 họ dựng realtime bằng chính WAL của Postgres (replication slot qua ElectricSQL) và long poll thay vì WebSocket [[triggerdev-2025-realtime-20000-update]]. Cũng năm 2026, broker warm start chuyển từ Node.js sang Bun sau bốn vòng profile, gấp 5 lần throughput, kèm một memory leak chỉ có ở mô hình HTTP của Bun [[triggerdev-2026-node-sang-bun]]. Đầu 2026, họ cho khách viết SQL trên ClickHouse dùng chung qua một ngôn ngữ riêng [[triggerdev-2026-trql-clickhouse]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2024 | 2. Tăng trưởng | Incident CPU 99%: dead tuple trong queue trên Postgres, vacuum kẹt; failover dưới 60 giây. | [[triggerdev-2024-xmin-horizon-vacuum]] |
| 2025 | 3. Quy mô lớn | Realtime: replication slot Postgres qua ElectricSQL + long poll thay WebSocket; JWT có scope; rate limit Redis Lua; 20.000 cập nhật/giây. | [[triggerdev-2025-realtime-20000-update]] |
| 2026 | 3. Quy mô lớn | 56 TB, 250 GB/ngày: tách nóng/lạnh, ID mới định tuyến, PgBouncer cutover (lần 1 thất bại, lần 2 thành công). | [[triggerdev-2026-nang-cap-db-56tb]] |
| 2026 | 3. Quy mô lớn | Incident ClickHouse: nâng cấp managed + giới hạn merge hard-code; tách instance đọc, cảnh báo số part. | [[triggerdev-2026-su-co-runs-list]] |
| 2026 | 3. Quy mô lớn | Sync Vercel ghi đè biến môi trường bằng chuỗi rỗng (121 tổ chức); khôi phục từ bản sao DB. | [[triggerdev-2026-su-co-vercel-env]] |
| 2026 | 3. Quy mô lớn | Broker warm start Node.js → Bun: bỏ SQLite trong RAM, dọn hot path, binary biên dịch; 5 lần throughput; leak do Promise<Response> không settle. | [[triggerdev-2026-node-sang-bun]] |
| 2026 | 3. Quy mô lớn | TRQL: khách viết SQL trên ClickHouse dùng chung. | [[triggerdev-2026-trql-clickhouse]] |

## Concept liên quan
- [[chon-database-theo-workload]]
- [[connection-pooling-va-database-proxy]]
- [[deploy-va-release-an-toan]]
- [[doi-ngon-ngu-va-runtime]]
- [[event-driven-va-message-queue]]
- [[giao-dich-phan-tan]]
- [[load-shedding-va-backpressure]]
- [[migration-khong-downtime]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[olap-va-query-engine]]
- [[realtime-va-fan-out]]
- [[scale-doc-truoc]]
- [[sharding-va-tach-database]]
- [[su-co-va-postmortem]]
