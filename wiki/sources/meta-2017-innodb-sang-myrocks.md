---
type: "source"
company: "Meta"
year: 2017
year_note: "Ngày đăng 2017-09-25 (trong URL). Bài ngoài sheet; migration UDB hoàn tất tháng trước ngày đăng."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2017/09/25/core-infra/migrating-a-database-from-innodb-to-myrocks/"
tags: "MyRocks, RocksDB, InnoDB, UDB, Space-bound, Replication hai chiều, Consistency check, Shadow query, TRIM stall"
concepts: ["migration-khong-downtime", "chon-database-theo-workload", "chi-phi-ha-tang", "storage-engine"]
fulltext: true
---
# Migrating a database from InnoDB to MyRocks (2017)

**[[meta]] · 2017 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2017/09/25/core-infra/migrating-a-database-from-innodb-to-myrocks/)

> Số liệu và nhận định ghi "theo Facebook". Phần thiết kế engine MyRocks nằm ở bài 2016 [[meta-2016-myrocks]].

## Bối cảnh
- UDB (database của social graph) đã chạy trên pure Flash. Theo Facebook, nó bị **space-bound**: còn dư CPU và random I/O nhưng hết chỗ, và khó ép InnoDB nén hơn nữa. Thí nghiệm sớm cho thấy MyRocks (RocksDB làm storage engine của MySQL) dùng khoảng **một nửa** dung lượng so với InnoDB nén, nên mục tiêu là giảm một nửa storage và số server.

## Thay đổi chính
- **Tận dụng việc cùng là MySQL:** không đổi code ứng dụng (vẫn lệch vài chỗ như gap lock), tool quản trị dùng chung, và hai engine **replicate được cho nhau theo cả hai chiều**. Nhờ đó có thể đặt MyRocks làm replica, thậm chí làm primary mà vẫn quay lại InnoDB nếu có vấn đề.
- **Kiểm chứng liên tục, trong lúc migrate và cả sau đó:** so row count và checksum giữa primary key và secondary index của cùng bảng; so giữa hai instance (MyRocks và InnoDB) bằng snapshot cùng GTID; "shadow query" replay query từ audit plugin lên nhiều instance rồi so kết quả, về sau mở rộng cả cho traffic primary để bắt lỗi concurrency trước khi lên production.
- **Các bước:** (1) mỗi replica set có một primary và bốn secondary theo vùng; dựng secondary MyRocks đầu tiên bằng dump và load; (2) dựng secondary thứ hai để phục hồi bằng hot backup thay vì dump lại, và xoá bớt InnoDB để không tăng số server; (3) promote một MyRocks lên primary (bước khó nhất vì ghi đồng thời và row lock); (4) chép MyRocks sang mọi vùng, xoá hết InnoDB.
- **Mẹo vận hành:** MyRocks dùng buffered I/O (hạn chế direct I/O) nên nâng Linux kernel lên 4.6 để tránh stall khi cấp phát bộ nhớ; xoá file lớn trên Flash gây TRIM stall hàng chục giây nên họ viết tool xoá từng khúc 64 MB với tốc độ khoảng 128 MB/s.

## Vì sao
- Kết quả theo Facebook: storage UDB giảm một nửa; migration xong nhanh, không gây incident production.

## Bài học cho SWE
- Chọn công nghệ phần cứng và engine mới có tính cả thời gian migrate: migrate càng lâu thì lợi ích tiết kiệm càng mất vì vẫn phải mua phần cứng cũ.
- Chọn đích migration có thể replicate hai chiều với nguồn để có đường lùi, rồi tự động hoá kiểm tra consistency, shadow traffic và test crash cố ý.
- Triển khai trên instance read-only nhỏ trước; đừng đổi cả service bằng một dòng config.

## Liên quan
- [[storage-engine]]
- [[migration-khong-downtime]] · [[chon-database-theo-workload]] · [[chi-phi-ha-tang]]
- [[meta-2018-messenger-storage]] (HBase sang MyRocks) · [[meta-2014-mysql-gtid]]
