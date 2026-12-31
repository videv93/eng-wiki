---
type: "source"
company: "Meta"
year: 2011
year_note: "Ngày đăng 2011-03-01 (trong URL); bài viết khi các cải tiến đang được deploy. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 62)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2011/03/01/web/hybrid-incremental-mysql-backups/"
tags: "MySQL backup, mysqldump, XtraBackup, Physical backup, Incremental backup, Page tracker, Table-level restore, IO size"
concepts: ["failover-va-replica", "chi-phi-ha-tang", "backup-va-restore"]
fulltext: true
---
# Hybrid Incremental MySQL Backups (2011)

**[[meta]] · 2011 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2011/03/01/web/hybrid-incremental-mysql-backups/)

> Số liệu là "theo Facebook", năm 2011.

## Bối cảnh
- Facebook backup database hằng ngày bằng mysqldump (logical, đọc bằng SQL). Có host mất hơn 24 giờ; đọc qua SQL trên table phân mảnh gây random read làm nặng server. Chạy song song nhiều mysqldump thì càng nặng.

## Thay đổi chính
- **Chuyển sang physical backup** bằng XtraBackup (Percona): copy file database qua file system; file lúc copy chưa nhất quán, việc làm nhất quán dời tới lúc restore, giống MySQL khởi động lại sau khi mất điện.
- **Full hằng tuần, incremental hằng ngày;** không làm incremental chồng incremental để chuỗi restore không dài quá 2.
- **Restore từng table** bằng script PHP (cần sẵn table rỗng đúng schema), nhanh hơn restore cả database.
- **Incremental gửi thẳng sang host khác** qua stream thay vì ghi local rồi copy, để không tăng ghi trên host MySQL. IO 8 MB thay 1 MB: incremental nhanh gấp đôi, full nhanh hơn 40%.
- **Hybrid incremental:** page tracker đọc transaction log, giữ bitmap page đã đổi cho từng table. Chỉ đọc page đã đổi ("really incremental") hoá ra chậm hơn vì IO nhỏ, nhiều lần gọi (10–30% page đổi giữa hai lần full). Bản hybrid gộp IO để vẫn bỏ qua page không đổi: ít hơn 20–30% lần gọi IO.

## Vì sao
- Nén QPress nhanh hơn gzip nhưng nén kém hơn; nhờ incremental, tổng dung lượng backup tương đương mysqldump mà nhanh hơn nhiều.

## Bài học cho SWE
- Tối ưu bằng cách đọc ít dữ liệu hơn chưa chắc nhanh hơn nếu làm tăng số lần IO; đo trên workload thật.

## Liên quan
- [[backup-va-restore]]
- [[failover-va-replica]] · [[chi-phi-ha-tang]]
- [[meta-2021-mysql-8]] · [[meta-2017-innodb-sang-myrocks]]
