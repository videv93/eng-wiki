---
type: "source"
company: "Uber"
year: 2024
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.uber.com/us/en/blog/differential-backups-on-myrocks/"
tags: "MyRocks, SSTable, XtraBackup, Differential backup, Manifest"
concepts: ["backup-va-restore", "storage-engine", "chi-phi-ha-tang"]
fulltext: true
---
# Differential backup cho MyRocks: dùng lại SSTable đã có (Uber, 2024)

**[[uber]] · 2024 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.uber.com/us/en/blog/differential-backups-on-myrocks/)

> Số liệu là theo Uber, 2024.

## Bối cảnh
Docstore và Schemaless của Uber chạy trên MySQL, hàng chục petabyte. Uber đã chuyển engine sang MyRocks để ghi nhanh và tốn ít chỗ. Hệ quả ít ai để ý: XtraBackup **không hỗ trợ incremental cho MyRocks**. Mỗi lần backup thành một bản full, có khi 95% trùng bản trước. Tổng lên hàng trăm petabyte, tốn hàng triệu đô, và partition càng to thì càng lâu.

Uber thử giãn lịch, đổi storage tier, sửa bug, dùng logical backup. Cộng lại chỉ bớt 17–20%, và chỉ được một lần.

## Thay đổi chính
SSTable của RocksDB đã ghi là không sửa. Vậy file trùng tên giữa hai lần backup là cùng một file.

1. Bản full đầu tiên đưa mọi SSTable vào một **pool chung** trên blob storage.
2. Lần sau, XtraBackup vẫn đọc hết, nhưng chỉ SSTable chưa có mới được tải lên.
3. Mỗi backup có một **manifest**: danh sách SSTable cần, đường dẫn, kích thước, SHA256.
4. Restore đọc manifest, gom file về, rồi chạy XtraBackup như thường.
5. SSTable không còn manifest nào trỏ tới thì bị xoá theo TTL.

## Khi nào vẫn phải full
- lần đầu;
- đổi node nguồn, vì mỗi node có bộ SSTable riêng;
- sau khi nâng version MyRocks;
- khi pool đã gánh đủ số bản differential. Giới hạn này cố ý: một file hỏng trong pool sẽ làm hỏng mọi backup trỏ tới nó.

## Kết quả
Dung lượng giảm 45% ở phần lớn instance, có nơi hơn 70%. Bản full nhanh gấp 2, bản differential nhanh gấp 5.

## Cái giá
Partition ghi nhiều hoặc compaction dày thì SSTable đổi liên tục, phần dùng lại ít đi. Backup cũng bị buộc vào một node.

## Bài học cho SWE
- Khi đổi storage engine thì kiểm cả công cụ backup, không chỉ query (vì chỗ thiếu này chỉ lộ ra trên hoá đơn).
- Khi nhiều backup dùng chung file thì đặt trần cho số bản dựa vào nhau (vì dedup biến một file hỏng thành nhiều backup hỏng).

## Liên quan
- [[backup-va-restore]] · [[storage-engine]] · [[chi-phi-ha-tang]]
- [[uber-2025-continuous-backup-restore]] (hệ điều phối chung) · [[meta-2011-mysql-backup-xtrabackup]] (incremental ở mức page)
