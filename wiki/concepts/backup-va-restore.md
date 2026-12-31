---
type: concept
name: Backup và restore
sources: [meta-2011-mysql-backup-xtrabackup, meta-2013-mysql-automated-backups, dropbox-2014-outage-post-mortem, meta-2016-mysql-backup-validation, quora-2016-chiu-tham-hoa, gitlab-2017-postmortem-mat-du-lieu-db, zalando-2017-backup-kafka-zookeeper, gitlab-2019-delayed-replication, shopify-2019-mysql-backup-snapshot, planetscale-2024-backup-theo-shard, uber-2024-myrocks-differential-backup, uber-2025-continuous-backup-restore, clickhouse-2026-wal-rus, neon-2026-restore-theo-branch, planetscale-2026-postgres-backups, planetscale-2026-backup-song-song-postgres]
---
# Backup và restore

## Bài toán
Replica cứu được máy chết, không cứu được lệnh xoá nhầm, vì lệnh đó sang mọi replica gần như ngay. Lúc ấy chỉ còn backup. Nhưng có file backup chưa phải là restore được, và dữ liệu càng lớn thì cả hai chiều càng chậm. Ba con số cần biết: mất tối đa bao nhiêu dữ liệu (RPO), mất bao lâu để chạy lại (RTO), và **lần cuối restore thử thành công là khi nào**.

## Diễn tiến theo thời gian
- **2011 · Facebook:** từ `mysqldump` sang XtraBackup: full mỗi tuần, incremental mỗi ngày, không chồng incremental lên incremental để chuỗi restore không quá hai bước. [[meta-2011-mysql-backup-xtrabackup]]
- **2013 · Facebook:** quay lại backup logic nhưng tự động nhiều chặng, từ rack tới Hadoop tới region khác; restore thử liên tục; điểm alert tăng theo tuổi của backup thiếu. [[meta-2013-mysql-automated-backups]]
- **2014 · Dropbox:** script cài lại OS trúng cả master lẫn replica; restore từ backup, chức năng chính về sau khoảng 3 giờ nhưng database lớn mất gần hai ngày. [[dropbox-2014-outage-post-mortem]]
- **2016 · Facebook:** hệ restore thử riêng, đi đủ năm bước tới replay binlog; GTID mới chỉ ra đúng transaction cần bắt đầu. [[meta-2016-mysql-backup-validation]]
- **2016 · Quora:** diễn tập mất sạch production, dựng lại cả site từ backup ở region khác trong chưa tới 5 giờ. [[quora-2016-chiu-tham-hoa]]
- **2017 · GitLab:** xoá nhầm dữ liệu trên primary; năm cơ chế dự phòng thì không cái nào chạy đúng như nghĩ, cứu được nhờ một snapshot làm tay 6 giờ trước. [[gitlab-2017-postmortem-mat-du-lieu-db]]
- **2017 · Zalando:** file backup ZooKeeper còn nguyên mà cluster mới không nhận; thứ tự restore sai thì broker cũng không khởi động được. [[zalando-2017-backup-kafka-zookeeper]]
- **2019 · GitLab:** một replica cố ý trễ 8 giờ; cứu dữ liệu xoá nhầm trong 90 phút mà không phải tải base backup. [[gitlab-2019-delayed-replication]]
- **2019 · Shopify:** thay file bằng snapshot đĩa mỗi 15 phút; RTO từ hơn 6 giờ xuống dưới 30 phút; mỗi ngày dựng lại hơn một petabyte để kiểm tra. [[shopify-2019-mysql-backup-snapshot]]
- **2024 · PlanetScale:** mỗi shard tự backup trên máy tạm; 20 TB trong 1 giờ 39 phút thay vì ước tính 63 giờ. [[planetscale-2024-backup-theo-shard]]
- **2024 · Uber:** SSTable bất biến gom vào một pool chung, mỗi backup là một manifest; giảm 45% dung lượng, nhưng giới hạn số backup dựa vào một pool. [[uber-2024-myrocks-differential-backup]]
- **2025 · Uber:** một scheduler chung cho backup và một cho restore thử, trên mọi loại database; RPO từ 7–21 ngày xuống 4–24 giờ. [[uber-2025-continuous-backup-restore]]
- **2026 · ClickHouse:** viết lại công cụ lưu WAL bằng Rust để bộ nhớ của tiến trình backup đoán trước được. [[clickhouse-2026-wal-rus]]
- **2026 · Neon:** storage giữ lịch sử nên restore là tạo một branch tại thời điểm cần, không phải chép dữ liệu về. [[neon-2026-restore-theo-branch]]
- **2026 · PlanetScale:** so ba cách backup của Postgres; `pg_dump` giữ snapshot quá lâu có thể đẩy database lớn tới transaction wraparound. [[planetscale-2026-postgres-backups]]
- **2026 · PlanetScale:** backup Postgres chia shard lấy WAL từ archive, chỉ xin primary vài phút cuối; cũng chính đường này dùng để thay node và đổi cỡ máy. [[planetscale-2026-backup-song-song-postgres]]

## Các lựa chọn và đánh đổi
| Cách | Được | Mất | Nguồn |
|---|---|---|---|
| Dump logic | Không phụ thuộc version, page hỏng không lọt theo | Chậm, tranh tài nguyên với query | [[meta-2013-mysql-automated-backups]] [[planetscale-2026-postgres-backups]] |
| Chép file cộng log | Có point-in-time recovery | Restore phải replay log | [[planetscale-2026-postgres-backups]] |
| Snapshot đĩa của cloud | Restore nhanh nhất trong các cách chép | Đắt hơn, chỉ ở một cloud, không tự kiểm tra | [[shopify-2019-mysql-backup-snapshot]] |
| Dùng lại file bất biến | Ít dung lượng, tải lên nhanh | Một file hỏng ảnh hưởng nhiều backup | [[uber-2024-myrocks-differential-backup]] |
| Replica cố ý trễ | Cứu xoá nhầm nhanh | Chỉ khi phát hiện trong khoảng trễ | [[gitlab-2019-delayed-replication]] |
| Storage giữ lịch sử | Restore không phải chép | Phụ thuộc vào một kiến trúc storage riêng | [[neon-2026-restore-theo-branch]] |

## Quy tắc rút ra
1. **Backup chỉ tính là có khi đã restore thử, tự động và thường xuyên.** [[gitlab-2017-postmortem-mat-du-lieu-db]] [[meta-2016-mysql-backup-validation]] [[uber-2025-continuous-backup-restore]]
2. **Đưa restore vào việc hằng ngày.** Dựng replica, thay node hay tạo backup mới từ backup cũ đều là một lần restore thật. [[shopify-2019-mysql-backup-snapshot]] [[planetscale-2026-backup-song-song-postgres]]
3. **Đừng để backup chạm primary quá mức cần.** Dùng máy tạm và log trong archive. [[planetscale-2026-backup-song-song-postgres]]
4. **Giữ chuỗi phụ thuộc giữa các backup ngắn và có trần.** [[meta-2011-mysql-backup-xtrabackup]] [[uber-2024-myrocks-differential-backup]]
5. **Chia nhỏ đơn vị backup trước khi nó dài bằng chu kỳ.** [[planetscale-2024-backup-theo-shard]]
6. **Xếp lịch backup theo tải thật của network và host.** [[uber-2025-continuous-backup-restore]]
7. **Diễn tập cả thứ tự dựng lại,** vì kho trạng thái, quota và script phụ là chỗ kẹt. [[quora-2016-chiu-tham-hoa]] [[zalando-2017-backup-kafka-zookeeper]]
8. **Alert theo tuổi của backup tốt gần nhất,** không theo job có chạy hay không. [[meta-2013-mysql-automated-backups]] [[gitlab-2017-postmortem-mat-du-lieu-db]]

## Câu hỏi mở
- Uber và Shopify không nêu tỉ lệ restore thử thất bại, nên chưa biết việc này thường bắt được lỗi gì.
- Chưa có nguồn kể restore nhiều hệ (database, search, queue) về cùng một thời điểm nhất quán.
- Facebook năm 2013 backup kiểu logical nhưng vẫn dùng bản chép binary để dựng replica mới ([[meta-2013-mysql-automated-backups]]); chưa có nguồn nào so chi phí giữ cả hai đường với một đường.
- Liên hệ: [[failover-va-replica]], [[su-co-va-postmortem]], [[do-tin-cay-va-multi-region]], [[data-retention-va-xoa-du-lieu]], [[tach-compute-va-storage]], [[storage-engine]].
- Liên hệ: [[object-storage-va-file-system]] (xoá file sớm thì backup metadata cũ hết dùng được).
