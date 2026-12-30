---
type: "source"
company: "Meta"
year: 2013
year_note: "Ngày đăng 2013-01-14 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 71, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2013/01/14/web/under-the-hood-automated-backups/"
tags: "MySQL, Backup, Binary log, mysqldump, Hadoop, Point-in-time recovery, Restore test, Alert scoring"
concepts: ["failover-va-replica", "kiem-thu-do-tin-cay", "backup-va-restore"]
fulltext: true
---
# Under the Hood: Automated backups (2013)

**[[meta]] · 2013 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2013/01/14/web/under-the-hood-automated-backups/)

> Số liệu là theo Facebook, 2013. Trước đó: [[meta-2011-mysql-backup-xtrabackup]]; sau này: [[meta-2016-mysql-backup-validation]].

## Bối cảnh
- Hàng nghìn database server MySQL ở nhiều region; hệ backup chuyển nhiều petabyte mỗi tuần.
- Thay vì test kỹ từ trước, team chọn phát hiện lỗi nhanh và tự sửa.

## Thay đổi chính
1. **Stage 1, trong rack:** mỗi rack có hai server RBU. RBU nhận binary log liên tục như một replica nhưng không chạy `mysqld`, và mỗi đêm chạy `mysqldump` mọi database, xong trong vài giờ. RBU hỏng thì phần việc tự chia cho máy khác trong cluster.
2. **Stage 2, Hadoop:** backup và binlog được chép ngay lên cluster Hadoop có replication và retention cố định.
3. **Stage 3:** mỗi tuần chép sang storage ở region khác, ngoài các tool quản lý thường ngày.
4. **Restore liên tục** từ stage 2 sang server test, chạy sanity check; lỗi lặp lại thì gọi người. ORC cho engineer tự restore bản cũ.

## Vì sao
- Binlog cập nhật tới từng giây trên RBU cho phép promote replica lên primary trong vài giây kể cả khi primary cũ mất hẳn, và cho point-in-time recovery.
- Chọn backup logic vì không phụ thuộc version, gọn, dễ restore, và không chép theo corruption trên đĩa: page sai checksum làm backup dừng. Cái giá: `mysqldump` làm bẩn LRU cache của InnoDB.
- Hadoop lớn lên độc lập với phần cứng; RBU đời cũ chỉ giữ được một hai ngày.
- **Điểm alert** của backup thiếu tăng luỹ thừa theo tuổi: một database thiếu một ngày là 1 điểm, thiếu 3 ngày là 27; 50 database thiếu 3 ngày là 1.350. Nhờ vậy vừa bắt lỗi diện rộng, vừa bắt backup lẻ hỏng nhiều ngày, trong khi thiếu vài backup là chuyện thường.

## Bài học cho SWE
- Khi lỗi lẻ là bình thường, cho điểm alert tăng theo tuổi của lỗi, vì đếm phẳng không phân biệt nhiễu với lỗi kéo dài.
- Khi cần tin backup, restore tự động liên tục rồi kiểm dữ liệu, vì chỉ restore mới bắt được bug của MySQL lẫn của quy trình.

## Liên quan
- [[backup-va-restore]]
- [[failover-va-replica]] · [[kiem-thu-do-tin-cay]]
- [[meta-2011-mysql-backup-xtrabackup]] · [[meta-2016-mysql-backup-validation]]
