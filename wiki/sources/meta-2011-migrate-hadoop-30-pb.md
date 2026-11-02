---
type: "source"
company: "Meta"
year: 2011
year_note: "Ngày đăng 2011-07-27 (trong URL); migration xong tháng trước đó (6/2011). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 62)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2011/07/27/core-infra/moving-an-elephant-large-scale-hadoop-data-migration-at-facebook/"
tags: "Hadoop migration, HDFS, Hive, DistCp, Audit log, Replication, DNS cutover, JobTracker, Data center move"
concepts: ["migration-khong-downtime", "pipeline-du-lieu-va-analytics", "failover-va-replica"]
fulltext: true
---
# Moving an Elephant: Large Scale Hadoop Data Migration at Facebook (2011)

**[[meta]] · 2011 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2011/07/27/core-infra/moving-an-elephant-large-scale-hadoop-data-migration-at-facebook/)

> Số liệu là "theo Facebook", năm 2011.

## Bối cảnh
- Warehouse phân tích của Facebook chạy Hive trên HDFS: hơn 20 PB năm 2010, 30 PB vào 3/2011, hàng triệu file, thư mục và object Hive. Data center cũ hết điện và chỗ, phải chuyển sang data center lớn hơn.

## Thay đổi chính
- **Mirror dữ liệu thay vì chở máy:** chuyển máy vật lý chỉ mất vài ngày nhưng analyst cần dữ liệu 24/7, downtime quá dài. Chọn replicate từ cluster cũ (đang sống, file tạo/xoá liên tục) sang cluster mới rồi chuyển một lần; phức tạp hơn nhưng downtime ít nhất.
- **Bước 1, bulk copy** bằng DistCp (MapReduce copy song song) (sửa cho file rất lớn và thư mục nhiều file nhỏ).
- **Bước 2, replicate thay đổi:** plugin Hive ghi mọi thay đổi file và metadata (kể cả last access time) vào audit log; hệ replicate poll log và copy, đích không chậm quá vài giờ. Hệ replicate cũ không theo kịp tốc độ tạo object nên được viết lại multi-threaded, thêm một service riêng cho thao tác HDFS.
- **Cutover:** trong war room, tắt JobTracker để không tạo file mới, chờ replicate bắt kịp (copy thêm thư mục user), đổi DNS cho hostname mà job dùng sang cluster mới, bật JobTracker ở đó; job chạy không cần sửa.

## Vì sao
- Theo Facebook, replicate nhanh là điều quý nhất: file hỏng chỉ cần copy lại mà không trễ lịch, và downtime lúc cutover phụ thuộc vào thời gian để hai cluster giống hệt nhau.
- Hệ replicate cũng cho thấy một lời giải DR tiềm năng cho warehouse HDFS, vốn không có sẵn cơ chế khôi phục như SAN/NAS.

## Bài học cho SWE
- Migration dữ liệu sống: bulk copy, rồi replicate thay đổi từ log, rồi dừng ghi ngắn và đổi trỏ (DNS).
- Replicate phải dư tốc độ so với tốc độ thay đổi, nếu không mỗi lần copy lại là trễ lịch.

## Liên quan
- [[migration-khong-downtime]] · [[pipeline-du-lieu-va-analytics]] · [[failover-va-replica]]
- [[meta-2009-hive]] · [[meta-2014-data-warehouse-300-pb]]
