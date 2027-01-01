---
type: "company"
name: "PlanetScale"
years: "2020–2026"
sources: 12
---
# PlanetScale

## Mạch tiến hoá
Nhà cung cấp DB managed (Vitess, Postgres). Trong incident AWS us-east-1 tháng 10/2025, tách control plane khỏi data plane giúp DB của khách chạy tiếp khi control plane sập [[planetscale-2025-su-co-aws-us-east-1]]. Bài lịch sử shard Postgres (2026) là góc nhìn của nhà cung cấp, dẫn tới sản phẩm Neki [[planetscale-2026-lich-su-shard-postgres]]. Một bài khái niệm khác (2025) so sánh CDC và HA giữa Postgres và MySQL [[planetscale-2025-postgres-ha-cdc]]. Năm 2026 PlanetScale thêm Traffic Control: load shedding ngay trong extension Postgres [[planetscale-2026-traffic-control]]. Năm 2026 PlanetScale còn giải thích cách họ backup Postgres (continuous archiving mỗi 12 giờ, chụp trên node dùng một lần) và vì sao chia shard cũng để restore nhanh [[planetscale-2026-postgres-backups]]. Một bài 2026 giải thích operator của họ như vòng điều khiển: sự kiện chỉ để đánh thức, quyết định dựa trên trạng thái hiện tại [[planetscale-2026-k8s-feedback-loops]]. Năm 2026 họ còn giải thích cấu trúc inverted index và những gì phải giải khi đưa full-text search vào Postgres [[planetscale-2026-postgres-search-engine]]. Trên Vitess, settings pool thay reserved connection để câu SET của ORM không làm cạn connection [[planetscale-2023-vitess-settings-pool]]. Với Postgres, họ khuyên thiết kế schema để xoá bằng `DROP TABLE` thay cho `DELETE` [[planetscale-2026-drop-table-thay-delete]]. Từ 2020, một bài phân tích của họ chỉ ra semi-sync không ngăn được split-brain [[planetscale-2020-semi-sync-split-brain]]. Năm 2024, PlanetScale kể cách backup MySQL song song theo shard [[planetscale-2024-backup-theo-shard]]. Năm 2026, cách đó được đưa sang Postgres chia shard, và dùng luôn để thay node [[planetscale-2026-backup-song-song-postgres]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020 | 3. Quy mô lớn | Phân tích semi-sync: giữ được dữ liệu nhưng không ngăn split-brain. | [[planetscale-2020-semi-sync-split-brain]] |
| 2023 | 3. Quy mô lớn | Connection pool của Vitess: từ bỏ qua SET, reserved connection, tới settings pool (v15.0, sau flag). | [[planetscale-2023-vitess-settings-pool]] |
| 2024 | 3. Quy mô lớn | Mỗi shard MySQL tự backup trên máy tạm; 20 TB trong 1 giờ 39 phút. | [[planetscale-2024-backup-theo-shard]] |
| 2025 | 3. Quy mô lớn | Incident AWS us-east-1: control plane sập, data plane chạy tiếp; giữ máy, bin-pack vtgate, reparent tránh network partition. | [[planetscale-2025-su-co-aws-us-east-1]] |
| 2025 | 3. Quy mô lớn | Bài khái niệm: logical slot của Postgres ràng buộc failover với CDC; GTID của MySQL thì không. | [[planetscale-2025-postgres-ha-cdc]] |
| 2026 | 4. Điều chỉnh | Tổng quan lịch sử shard (Vitess, PL/Proxy, Citus, Spanner) và lập luận cho shard tường minh trên Postgres thật. | [[planetscale-2026-lich-su-shard-postgres]] |
| 2026 | 3. Quy mô lớn | Database Traffic Control: chặn query trước khi chạy theo budget, leaky bucket đảo ngược. | [[planetscale-2026-traffic-control]] |
| 2026 | 3. Quy mô lớn | Bài giải thích backup Postgres: pg_dump, file system, continuous archiving (wal-g, full page write); backup mỗi 12 giờ trên node dùng một lần; Neki backup theo shard. | [[planetscale-2026-postgres-backups]] |
| 2026 | 3. Quy mô lớn | Bài giải thích: operator Postgres/MySQL là feedback controller level-triggered; snapshot quan sát, status ghi cuối, sự kiện qua ngưỡng, resync. | [[planetscale-2026-k8s-feedback-loops]] |
| 2026 | 2. Tăng trưởng | Giải phẫu inverted index và cái giá khi nhúng vào Postgres (WAL, MVCC, VACUUM, merge nền), đi kèm extension TIN. | [[planetscale-2026-postgres-search-engine]] |
| 2026 | 2. Tăng trưởng | Hướng dẫn xoá lượng lớn trên Postgres: partition để `DROP`, chép phần giữ lại rồi `TRUNCATE`, hoặc `DELETE` theo lô. | [[planetscale-2026-drop-table-thay-delete]] |
| 2026 | 3. Quy mô lớn | Backup Postgres chia shard: WAL lấy từ archive, chỉ xin primary vài phút cuối. | [[planetscale-2026-backup-song-song-postgres]] |

## Concept liên quan
- [[backup-va-restore]]
- [[cdc-va-lakehouse]]
- [[chon-database-theo-workload]]
- [[connection-pooling-va-database-proxy]]
- [[consensus-va-consistency]]
- [[data-retention-va-xoa-du-lieu]]
- [[do-tin-cay-va-multi-region]]
- [[failover-va-replica]]
- [[ha-tang-tim-kiem]]
- [[load-shedding-va-backpressure]]
- [[nen-tang-noi-bo-cho-service]]
- [[sharding-va-tach-database]]
- [[su-co-va-postmortem]]
- [[tu-dong-hoa-van-hanh]]
