---
type: "source"
company: "Meta"
year: 2021
year_note: "Ngày đăng 2021-07-22 (trong URL); migration kéo dài vài năm và vẫn đang tiếp tục lúc đăng. Bài ngoài sheet."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2021/07/22/data-infrastructure/mysql/"
tags: "MySQL 5.6 to 8.0, 1700 patch, Row-based replication, Replica set migration, Shadow testing, utf8mb4 collation, Reserved keywords, MyRocks"
concepts: ["migration-khong-downtime", "quan-ly-fleet-va-migrate-code"]
fulltext: true
---
# Migrating Facebook to MySQL 8.0 (2021)

**[[meta]] · 2021 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2021/07/22/data-infrastructure/mysql/)

> Số liệu và nhận định ghi "theo Facebook".

## Bối cảnh
- Lần nâng major trước (lên 5.6) mất hơn một năm. Khi 5.7 ra, đội đang dựng MyRocks trên 5.6 nên **bỏ qua 5.7**; khi MyRocks đã vào UDB thì 8.0 xuất hiện, với replication song song theo writeset, data dictionary giao dịch (DDL nguyên tử) và instant DDL, mà MyRocks chỉ dùng được nếu ở trên codebase 8.0; 5.6 cũng sắp hết hỗ trợ.
- Khó khăn: hơn **1.700 patch** tuỳ biến trên nhánh 5.6 (và còn thêm trong lúc port), nhiều app khác nhau, hệ công cụ quản lý MySQL, nhảy qua 5.7 nên API bị gỡ không có cảnh báo, và vài tính năng riêng của Facebook không tương thích với bản 8.0.

## Thay đổi chính
- **Port patch theo bốn nhóm:** bỏ (không dùng hay đã có trong 8.0), build/client, server không phải MyRocks, server của MyRocks; mỗi nhóm là một milestone phát hành. Theo dõi bằng bảng tính kèm lý do bỏ. Mất vài năm: xem xét hơn **2.300** patch, port khoảng 1.500. Có chỗ phải vá cả 5.6 để tương thích tiến lên 8.0 (định dạng binlog event, mã lỗi).
- **Đường đi cho từng replica set** (cùng kiểu với migration MyRocks): thêm secondary 8.0 bằng logical dump nhưng chưa phục vụ đọc; bật đọc; cho phép promote lên primary; tắt đọc ở 5.6; xoá 5.6. Mỗi replica set đi độc lập và lùi được từng bước; nhóm hàng loạt bằng sửa một dòng config.
- **Chuẩn hoá row-based replication:** một số tính năng 8.0 bắt buộc, và đơn giản hoá việc port MyRocks. Phải thêm primary key cho từng bảng còn dùng statement-based mới đóng được replica set cuối.
- **Kiểm chứng automation và ứng dụng:** test automation trên cả hai version bằng VM; shadow testing phát lại production traffic lên instance 8.0. Bắt được: tool parse text output bị gãy; collation mặc định utf8mb4_0900 làm replication và công cụ kiểm schema lệch; từ khoá mới (`groups`, `rank`); khác biệt REGEXP; deadlock repeatable-read với `insert … on duplicate key` (xử lý bằng hạ isolation level, khả thi nhờ RBR); JSON/Document Store không tương thích; contention mutex ở ACL cache và binlog index; bộ nhớ tăng, chủ yếu do `performance_schema` bật hết.
- **Hậu quả của việc bỏ qua 5.7:** không nâng tại chỗ được mà phải dump/restore, với instance rất lớn mất nhiều ngày nên phải sửa hệ thống backup/restore; không có deprecation warning nên phải shadow test nhiều hơn.

## Vì sao
- Facebook chọn giữ 5.6 để không làm chậm MyRocks, nhưng việc đó làm migration sau này khó hơn; sau khi port xong, nâng các bản minor của Oracle dễ hơn nhiều.

## Bài học cho SWE
- Phân loại patch tuỳ biến thành "bỏ / port" và ghi lý do giúp giảm khối lượng port.
- Đừng để một replica set chạy hai major version lâu; người dùng sẽ dùng tính năng chỉ có ở bản mới (collation) và làm gãy replication.
- Đưa toàn fleet về cùng một mode replication trước khi nâng version.

## Liên quan
- [[migration-khong-downtime]] · [[quan-ly-fleet-va-migrate-code]]
- [[meta-2017-innodb-sang-myrocks]] · [[meta-2023-mysql-raft]] · [[meta-2014-mysql-gtid]]
