---
type: "company"
name: "Figma"
years: "2017–2024"
sources: 8
---
# Figma

## Mạch tiến hoá
Năm 2017, đợt spam đầu tiên chứng minh giá trị của rate limiter tự viết [[figma-2017-rate-limiting]]. Năm 2019 cả Figma vẫn chạy trên một DB instance theo nguyên tắc KISS, và họ đã nói cần DB scale ngang [[figma-2019-ha-tang-tong-quan]]. Ví dụ kinh điển của lộ trình Postgres. Năm 2020 họ dùng một RDS lớn nhất AWS, traffic DB tăng ~3 lần/năm. Họ mua thêm đường băng bằng replica, PgBouncer và DB mới cho tính năng mới, rồi **tách dọc** ~12 nhóm bảng: tách PgBouncer trước, dùng logical replication có đường rollback [[figma-2023-db-growing-pains]]. Khi một bảng đơn đã vài TB và tỷ hàng, họ **shard ngang** ngay trên RDS Postgres thay vì đổi sang NewSQL: colo, hash khoá shard, view làm shard logic, DBProxy tự viết [[figma-2024-horizontal-sharding]]. Hai lý do lặp lại ở cả hai bài: chuyên môn Postgres sẵn có và áp lực thời gian. Kế hoạch "scale ngang" năm 2019 thực tế đi qua bước tách dọc rẻ hơn trước. Cùng giai đoạn, logic phân quyền (khoảng 20% tải DB) được viết lại thành DSL policy dạng JSON để chạy chung ở HTTP backend và LiveGraph [[figma-2024-permissions-dsl]]. Năm 2020, frontend TypeScript được chuyển dần sang strict null checks theo thứ tự dependency graph, phải phá một vòng phụ thuộc chiếm gần nửa codebase trước [[figma-2020-strict-null-checks]]. Hệ multiplayer (bài 2019) để server định thứ tự thay cho OT [[figma-2019-multiplayer]], năm 2022 được thêm journal để server sập không mất tới một phút làm việc [[figma-2022-multiplayer-journal]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2017 | 1. Khởi đầu | Đợt spam đầu tiên; rate limiter tự viết kiểu sliding window counter trên Redis, shadow ban. | [[figma-2017-rate-limiting]] |
| 2019 | 2. Tăng trưởng | Cả Figma trên một DB instance (KISS); mỗi file một instance Multiplayer; >80% user ngoài Mỹ; kế hoạch LiveGraph. | [[figma-2019-ha-tang-tong-quan]] |
| 2019 | 2. Tăng trưởng | Multiplayer: server định thứ tự, giá trị tới sau thắng ở mức property; mượn ý CRDT, bỏ OT. | [[figma-2019-multiplayer]] |
| 2020 | 2. Tăng trưởng | Một RDS Postgres (CPU >65% giờ cao điểm); lên r5.24xlarge, thêm replica, PgBouncer, DB mới cho tính năng mới. | [[figma-2023-db-growing-pains]] |
| 2020 | 3. Quy mô lớn | Bật strictNullChecks cho khoảng 1.162 file: allowlist theo dependency graph, phá vòng hơn 500 file, rồi denylist. | [[figma-2020-strict-null-checks]] |
| 2021 | 4. Điều chỉnh | Phân quyền: bỏ has_access? trong monolith Ruby, tự viết DSL policy dạng JSON chạy ở Ruby/TypeScript/Go (bài 2024). | [[figma-2024-permissions-dsl]] |
| 2022 | 2. Tăng trưởng | Tách dọc nhóm bảng qua PgBouncer + logical replication; lần cuối (10/2022) dời 50 bảng, mỗi lần ~30 giây ảnh hưởng một phần. | [[figma-2023-db-growing-pains]] |
| 2022 | 3. Quy mô lớn | Journal trên DynamoDB cho multiplayer: 95% thay đổi được lưu trong khoảng 600 ms, thay cho mất tới 60 giây khi sập. | [[figma-2022-multiplayer-journal]] |
| 2023 | 3. Quy mô lớn | Shard ngang bảng đầu tiên (9/2023) sau 9 tháng: colo, view, DBProxy (Go); 10 giây ảnh hưởng một phần. | [[figma-2024-horizontal-sharding]] |

## Concept liên quan
- [[chon-database-theo-workload]]
- [[collaborative-editing]]
- [[connection-pooling-va-database-proxy]]
- [[failover-va-replica]]
- [[giao-dich-phan-tan]]
- [[hot-partition-va-thundering-herd]]
- [[load-shedding-va-backpressure]]
- [[migration-khong-downtime]]
- [[monolith-va-microservices]]
- [[quan-ly-fleet-va-migrate-code]]
- [[realtime-va-fan-out]]
- [[scale-doc-truoc]]
- [[sharding-va-tach-database]]
- [[sinh-id-phan-tan]]
- [[xac-thuc-va-phan-quyen]]
