---
type: "source"
company: "Meta"
year: 2018
year_note: "Ngày đăng 2018-06-26 (trong URL). Bài ngoài sheet."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2018/06/26/core-infra/migrating-messenger-storage-to-optimize-performance/"
tags: "Messenger, HBase, MyRocks, Lightning flash server, Iris queue, Double write, State machine, Buffered migration, Bistro"
concepts: ["migration-khong-downtime", "chon-database-theo-workload"]
fulltext: true
---
# Migrating Messenger storage to optimize performance (2018)

**[[meta]] · 2018 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2018/06/26/core-infra/migrating-messenger-storage-to-optimize-performance/)

> Số liệu và nhận định ghi "theo Facebook". Bài trước đó trong cùng dòng là hạ tầng Messenger 2014 (chưa có trang).

## Bối cảnh
- Messenger đã đổi từ "hộp thư" thành hệ thống real-time cho hơn **1 tỉ** tài khoản (cả doanh nghiệp, với chat bot chạy liên tục). Backend monolith đã tách thành read-through cache cho query, **Iris** (queue ghi cho subscriber) và storage service. HBase là database từ năm 2010, chạy trên đĩa quay và bị giới hạn bởi I/O.

## Thay đổi chính
- **HBase sang MyRocks trên flash:** chạy trên máy Lightning (SKU flash của Open Compute); thiết kế lại schema đơn giản hơn, tạo source-of-truth index mới từ dữ liệu có sẵn. Dùng cùng lúc phải sửa cả bug phần mềm, kernel, firmware và đường nguồn của phần cứng mới.
- **Luồng migration thường (99,9% tài khoản):** mỗi tài khoản đi qua state machine (chưa migrate, double-write, xong, và trạng thái động khi đang chép). Giả định then chốt: không có ghi mới khi đang chép; ghi lại vị trí cuối của dữ liệu cũ, chép xong rồi kiểm tra vị trí có đổi không; đổi thì xoá dữ liệu MyRocks và retry sau. Trong double-write kiểm chứng cả dữ liệu lẫn API (đọc cả hai hệ rồi so); có kế hoạch revert đưa tài khoản về trạng thái chưa migrate.
- **Luồng buffered:** với tài khoản lớn hoặc không có khoảng lặng (bot của doanh nghiệp), lấy snapshot tại một mốc, chép vào buffer tier (HBase chuyên dụng hoặc server SSD với RocksDB nhúng) rồi vào MyRocks, trong lúc ghi mới xếp hàng ở Iris (thiết kế để giữ queue hàng tuần); xong thì mở lại ghi và nó đuổi kịp.
- **Điều phối:** dùng Bistro để chạy song song, theo dõi và throttle; đọc từ HBase bị giới hạn I/O nên không được chạy quá hăng. Cuối cùng một job kiểm đếm đảm bảo không sót tài khoản trước khi tắt hệ cũ.

## Vì sao
- Theo Facebook, kết quả: storage giảm **90%** (schema gọn hơn, nén Zstandard, replication factor từ 6 xuống 3), read latency thấp hơn 50 lần, chuyển data center gần như không cần người, và làm được tìm kiếm nội dung trên mobile nhờ dùng chung hạ tầng search trên MySQL. Hai tuần đầu xong 99,9%, hai tuần sau xong phần còn lại.

## Bài học cho SWE
- Migration quy mô cực lớn cần phân lớp: luồng đơn giản cho đa số, luồng riêng cho ca khó, và job đối soát cuối cùng.
- Trạng thái từng đơn vị (tài khoản) rõ ràng, validate dữ liệu lẫn API, và có revert cho từng đơn vị.

## Liên quan
- [[migration-khong-downtime]] · [[chon-database-theo-workload]]
- [[meta-2017-innodb-sang-myrocks]] · [[meta-2014-mysql-gtid]]
