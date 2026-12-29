---
type: "company"
name: "Inngest"
years: "2023–2026"
sources: 9
---
# Inngest

## Mạch tiến hoá
Năm 2026 Inngest chuyển queue từ Valkey (trong RAM, single-threaded) sang FoundationDB: làm phẳng mô hình từ ba cấp xuống hai, shard logic khoảng 20.000 account, dời account giữa shard, công bằng giữa tenant bằng scan có trọng số [[inngest-2026-migrate-foundationdb]]. Phần 1 kể vì sao: Valkey hết RAM là cả cluster sập, có thể mất dữ liệu, single-threaded nên không bảo đảm công bằng; họ đã vá khoảng 2 năm trước khi kết luận đó là bài toán storage engine [[inngest-2026-foundationdb-phan-1]]. Tháng 9/2026, một lệnh hard delete account cascade qua hàng chục bảng cùng các retry đã làm cạn PgBouncer dùng chung, cả nền tảng mất DB hai đợt [[inngest-2026-su-co-thang-9]]. Trước đó, tháng 10/2024, một loạt nâng cấp queue cho ra bảy incident; họ shard queue và dời account giữa shard theo lô [[inngest-2024-queue-retrospective-thang-10]]. Bài khái niệm năm 2023 mô tả workflow engine giấu queue khỏi developer [[inngest-2023-durable-workflow-khong-can-queue]]. Ở frontend, đầu 2026 dashboard và dev server rời Next.js sang TanStack Start [[inngest-2026-bo-nextjs-sang-tanstack-start]]. Cùng năm 2026, cron scheduler được chuyển từ polling database sang chính queue của họ [[inngest-2026-cron-bang-queue]]. Đầu 2024, Inngest mô tả queue công bằng cho nhiều tenant mà họ tự xây [[inngest-2024-queue-cong-bang]]. Giữa 2024, họ shard Redis bằng cách chỉ cho run mới sang cluster mới [[inngest-2024-shard-redis]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2023 | 2. Tăng trưởng | Workflow engine: step bền, sleep, waitForEvent, cancelOn; mỗi hàm hai queue, worker shared-nothing. | [[inngest-2023-durable-workflow-khong-can-queue]] |
| 2024 | 3. Quy mô lớn | Khoảng 2 năm vá Valkey (shard theo bậc giá, Constraint API, key queue v1/v2) trước khi quyết định đổi DB. | [[inngest-2026-foundationdb-phan-1]] |
| 2024 | 2. Tăng trưởng | Tháng 10/2024: bảy incident khi nâng cấp queue (Key Queues, NATS, hot queue shard); dời account giữa shard. | [[inngest-2024-queue-retrospective-thang-10]] |
| 2024 | 2. Tăng trưởng | Trạng thái function run sang Redis Cluster nhiều node trong một tuần, không downtime. | [[inngest-2024-shard-redis]] |
| 2024 | 2. Tăng trưởng | Queue hai tầng: mỗi function một queue, worker chọn việc bằng xáo trộn có trọng số. | [[inngest-2024-queue-cong-bang]] |
| 2026 | 3. Quy mô lớn | Queue Valkey → FoundationDB: hai cấp, logical shard, dời account, weighted + sequential scan. | [[inngest-2026-migrate-foundationdb]] |
| 2026 | 3. Quy mô lớn | Incident 18/9: hard delete cascade + retry giữ lock làm cạn PgBouncer dùng chung; chuyển sang soft delete, cô lập pool. | [[inngest-2026-su-co-thang-9]] |
| 2026 | 2. Tăng trưởng | Frontend bỏ Next.js sang TanStack Start chuyển một lần; load trang dev từ 10–12 giây còn 2–3 giây. | [[inngest-2026-bo-nextjs-sang-tanstack-start]] |
| 2026 | 3. Quy mô lớn | Bỏ polling database cho cron: mỗi cron giữ một job chờ trong queue bền và tự đặt lần kế tiếp. | [[inngest-2026-cron-bang-queue]] |

## Concept liên quan
- [[chon-database-theo-workload]]
- [[connection-pooling-va-database-proxy]]
- [[cron-va-scheduling]]
- [[data-retention-va-xoa-du-lieu]]
- [[event-driven-va-message-queue]]
- [[hot-partition-va-thundering-herd]]
- [[job-queue-va-workflow]]
- [[kien-truc-frontend]]
- [[load-shedding-va-backpressure]]
- [[migration-khong-downtime]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[sharding-va-tach-database]]
- [[su-co-va-postmortem]]
