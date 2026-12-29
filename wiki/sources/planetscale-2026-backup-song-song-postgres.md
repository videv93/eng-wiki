---
type: "source"
company: "PlanetScale"
year: 2026
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://planetscale.com/blog/massively-parallel-postgres-backups"
tags: "Postgres, WAL archive, wal-g, pg_basebackup, Neki"
concepts: ["backup-va-restore", "sharding-va-tach-database", "failover-va-replica"]
fulltext: true
---
# Backup Postgres đã chia shard: lấy WAL từ S3, chỉ xin primary vài phút cuối (PlanetScale, 2026)

**[[planetscale]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://planetscale.com/blog/massively-parallel-postgres-backups)

> Bài của nhà cung cấp. Các mốc 22 giờ, 2,8 giờ và 42 phút là phép tính minh hoạ của họ, không phải số đo.

## Bối cảnh
Neki là Postgres chia shard của PlanetScale: mỗi shard là một primary Postgres bình thường. Mục tiêu là backup mỗi 12 giờ mà query production không chậm đi.

## Thay đổi chính
Mỗi shard có một máy tạm, chạy cùng lúc:
1. Máy tạm restore bản backup trước từ S3.
2. Nó replay WAL của 12 giờ qua. Phần lớn lấy từ **WAL archive trên S3**, nơi mỗi shard có luồng riêng.
3. WAL chỉ lên S3 khi đầy một segment hoặc sau 5 phút. Vì vậy vài phút cuối được stream thẳng từ primary.
4. Tới mốc T thì dừng replay, mã hoá, tải bản mới lên và trả máy.

Lấy hết WAL từ primary thì vừa nặng cho production, vừa có thể thiếu: primary không giữ đủ 12 giờ.

Lần đầu chưa có backup cũ thì gieo bằng `pg_basebackup`. Bản đó không được tải lên trực tiếp mà vẫn đi qua `wal-g`, để mọi backup có cùng định dạng và cùng cách restore.

## Vì sao chia shard quyết định
Với 32 TB dữ liệu (20 TB sau nén) và 500 MB/s mỗi máy, tải về rồi tải lên mất khoảng 22 giờ. Hai lần mỗi ngày sẽ chồng lên nhau và phá RPO. Chia 8 shard còn 2,8 giờ, 32 shard còn 42 phút. Theo PlanetScale, database cỡ petabyte backup với hơn 50 GB/s.

## Backup là đường vận hành hằng ngày
Database dùng NVMe cục bộ không gắn đĩa sang máy khác được. Đổi cỡ máy hay thay node chết đều đi cùng một đường: máy mới restore từ backup, đuổi WAL, làm standby, rồi switchover nếu cần. Với hàng trăm shard, node hỏng là chuyện hằng tuần.

## Cái giá
Tốn máy tạm và chép trọn dữ liệu hai chiều mỗi chu kỳ. PlanetScale chấp nhận vì primary ít bị chạm, và mỗi chu kỳ chứng minh bản trước restore được.

## Bài học cho SWE
- Khi cần đuổi kịp một database đang chạy thì lấy log từ archive trước, primary sau cùng (vì phần dài nhất không cần tới primary).
- Khi thay node thì dùng đúng đường restore của backup (vì đường chạy hằng tuần mới đáng tin lúc có incident).

## Liên quan
- [[backup-va-restore]] · [[sharding-va-tach-database]] · [[failover-va-replica]]
- [[planetscale-2026-postgres-backups]] (ba cách backup của Postgres) · [[planetscale-2024-backup-theo-shard]]
