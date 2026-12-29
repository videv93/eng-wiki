---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-08-31 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 60)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2016/08/31/core-infra/myrocks-a-space-and-write-optimized-mysql-database/"
tags: "MyRocks, RocksDB, InnoDB, MySQL storage engine, Write amplification, Compression, UDB, Shadow query"
concepts: ["chon-database-theo-workload", "migration-khong-downtime", "storage-engine"]
fulltext: true
---
# MyRocks: A space- and write-optimized MySQL database (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2016/08/31/core-infra/myrocks-a-space-and-write-optimized-mysql-database/)

> Số liệu là "theo Facebook", năm 2016. Phần migration hoàn tất của UDB ở [[meta-2017-innodb-sang-myrocks]].

## Bối cảnh
- Facebook muốn giữ MySQL (dễ tự động hoá backup, failover, đổi schema; semi-synchronous replication không mất dữ liệu), nhưng InnoDB trên flash phí dung lượng và ghi nhiều. InnoDB nén đã giảm UDB khoảng 40%, nhưng page nén cố định (16 KB nén còn 5 KB vẫn chiếm 8 KB), 13 byte metadata không nén mỗi record, doublewrite và chống phân mảnh làm write amplification cao, flash nhanh mòn.

## Thay đổi chính
- **MyRocks:** gắn RocksDB làm storage engine của MySQL, vì RocksDB một mình không có replication hay SQL.
- **Lợi thế của LSM:** không có page cố định nên nén sát kích thước thật; ghi tuần tự thay vì đọc/ghi ngẫu nhiên của B+ tree; bỏ prefix trùng của key và metadata nén được. Thêm replication không cần đọc (read-free) và bulk load ghi thẳng vào tầng dưới cùng, bỏ qua compaction.
- **Migration không downtime:** dừng một secondary InnoDB, dump logic đổ sang instance MyRocks, rồi chạy cả hai làm secondary vì replication của MySQL là logic. Kiểm liên tục bằng checksum toàn index và shadow query (replay SELECT trên cả hai engine, so kết quả) tại cùng vị trí GTID.
- **Lên primary khó hơn:** MyRocks không có gap lock, nên phải dùng binlog theo row và sửa các query dựa vào gap lock; InnoDB được thêm tuỳ chọn ghi log hoặc báo lỗi cho các query đó.

## Vì sao
- Theo Facebook, ở một region UDB dùng khoảng một nửa dung lượng so với InnoDB nén; LinkBench cho thấy QPS tương đương và ghi ít hơn nhiều bậc. Họ không định chuyển mọi tier: MyRocks còn thiếu foreign key, online DDL, phát hiện deadlock.

## Bài học cho SWE
- Engine mới đằng sau cùng một giao thức replication cho phép chạy song song và so kết quả trước khi tin nó.

## Liên quan
- [[storage-engine]]
- [[chon-database-theo-workload]] · [[migration-khong-downtime]]
- [[meta-2013-rocksdb]] · [[meta-2017-innodb-sang-myrocks]] · [[meta-2014-mysql-gtid]]
