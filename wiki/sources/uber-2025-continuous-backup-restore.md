---
type: "source"
company: "Uber"
year: 2025
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.uber.com/us/en/blog/robust-database-backup-recovery-at-uber/"
tags: "Backup scheduling, Restore testing, RPO/RTO, Stateful platform"
concepts: ["backup-va-restore", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# Backup liên tục và restore liên tục cho mọi database của Uber (Uber, 2025)

**[[uber]] · 2025 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.uber.com/us/en/blog/robust-database-backup-recovery-at-uber/)

> Số liệu là theo Uber, 2025.

## Bối cảnh
Uber giữ hàng chục petabyte trong MySQL, Cassandra, etcd, ZooKeeper cùng hai hệ tự viết là Docstore và Schemaless. Lượng backup gần 100 PB. Cách cũ có ba lỗ hổng:
- backup chạy theo lịch cố định, không nhìn tải của network hay host, nên dồn thành đỉnh rồi hỏng hàng loạt;
- cách restore nằm trong script và runbook đã cũ;
- không ai diễn tập. RPO là 7–21 ngày, còn RTO của database lớn thì **không biết**.

## Thay đổi chính
**Backup.** Bộ điều phối Time Machine chạy theo chu kỳ:
1. Quét cả fleet lấy danh sách database.
2. Lọc và xếp hạng theo độ cũ của backup, network và host còn rảnh, giờ cao điểm, mức quan trọng.
3. Chọn full hay incremental rồi gọi plugin của từng loại database.
4. Một sidecar chụp snapshot, tải file lên blob storage có rate limiting, và ghi index. File bất biến đã có từ lần trước thì chỉ trỏ tới.
5. Nếu node quá tải, sidecar tự dừng để nhường traffic.

**Restore.** Một bộ điều phối thứ hai liên tục chọn backup, dựng cluster tạm, nạp vào, kiểm tra, viết báo cáo rồi dọn. Có hai kiểu:
- database mẫu với dữ liệu biết trước, so được từng byte;
- database production chọn ngẫu nhiên, chỉ kiểm tính toàn vẹn nhưng gần thật hơn.

Mỗi loại database chỉ viết phần riêng: lấy snapshot và nạp lại. Lịch, tải lên, kiểm tra là phần chung.

## Kết quả
RPO còn 4–24 giờ. Tốc độ restore đạt 300 TB mỗi giờ.

## Cái giá
Bài không nêu chi phí của các cluster tạm, tỉ lệ restore thất bại, hay lần nào dùng thật khi mất dữ liệu.

## Bài học cho SWE
- Khi backup hàng nghìn database trên network chung thì xếp lịch theo tải thật (vì lịch cố định tự tạo đỉnh, và đỉnh làm backup hỏng).
- Khi công bố RTO thì lấy số từ restore chạy thường xuyên (vì runbook không ai chạy sẽ cũ dần theo mỗi lần nâng cấp database).

## Liên quan
- [[backup-va-restore]] · [[tu-dong-hoa-van-hanh]]
- [[uber-2024-myrocks-differential-backup]] (chi tiết phần MySQL) · [[meta-2016-mysql-backup-validation]]
