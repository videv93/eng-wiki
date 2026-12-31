---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-10-28 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 64)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2016/10/28/data-infrastructure/continuous-mysql-backup-validation-restoring-backups/"
tags: "MySQL, Backup, Restore, mysqldump, Binlog, GTID, Point-in-time restore, HDFS, ORC, CRT, Thrift"
concepts: ["failover-va-replica", "kiem-thu-do-tin-cay", "backup-va-restore"]
fulltext: true
---
# Continuous MySQL backup validation: Restoring backups (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2016/10/28/data-infrastructure/continuous-mysql-backup-validation-restoring-backups/)

> Theo Facebook, năm 2016. Bài tả hệ thống restore thử backup liên tục; phần scale và alerting để cho bài sau.

## Bối cảnh
- Database MySQL của Facebook rải trên nhiều data center và phải phục hồi được ở bất kỳ nơi nào, không mất dữ liệu. Chỉ chụp backup thì chưa đủ: chưa restore thử thì không biết backup còn dùng được.
- Có ba loại backup trên HDFS (và một bản off-site): full dump bằng `mysqldump --single-transaction` vài ngày một lần, diff dump các ngày còn lại, và binlog stream liên tục từ primary. Dump + binlog cho phép point-in-time restore.

## Thay đổi chính
Hai tầng: **CRT** tìm database có backup mới, tạo restore job và theo dõi; **ORC** chạy restore. Trong ORC, **warchief** (Python, Thrift) chia job cho các **peon**, trạng thái job và sức khoẻ peon nằm trong một MySQL trung tâm. Mỗi peon có MySQL cục bộ và đi qua năm bước:
1. **SELECT** chọn backup cần restore (full hay diff, HDFS hay off-site).
2. **DOWNLOAD** tải về; với diff thì ghép full + diff thành một file dump.
3. **LOAD** nạp vào MySQL cục bộ, các table restore song song.
4. **VERIFY** chạy sanity check trên dữ liệu.
5. **REPLAY** dùng `mysqlbinlog` lọc và replay binlog tới thời điểm cần.
Bước nào lỗi thì job chuyển sang trạng thái lỗi của bước đó (ví dụ DOWNLOAD_FAILED) và dừng.

## Vì sao
- Phần khó nhất là chọn binlog để replay. Dump có thể lấy từ secondary còn binlog chỉ lấy từ primary, nên so timestamp không cho kết quả đúng.
- GTID (triển khai toàn fleet năm 2014) giữ nguyên khi replicate, và `gtid_executed` là một tập tăng dần. Ghi `gtid_executed` lúc dump và tập GTID của từng file binlog thì so được tập con/tập cha chính xác; tìm được transaction đầu tiên cần replay thì mọi transaction sau đều replay, không cần so tiếp.

## Bài học cho SWE
- Khi backup là tuyến phòng thủ cuối, restore thử liên tục và ghi lại tài nguyên mỗi lần restore, vì đó là cách duy nhất biết backup dùng được và cần bao nhiêu máy khi có thảm hoạ.
- Bài không nêu tần suất restore, tỉ lệ lỗi hay quy mô fleet.

## Liên quan
- [[backup-va-restore]]
- [[failover-va-replica]] · [[kiem-thu-do-tin-cay]]
- [[meta-2011-mysql-backup-xtrabackup]] · [[meta-2014-mysql-gtid]]
