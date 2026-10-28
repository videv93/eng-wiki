---
type: "source"
company: "GoCardless"
year: 2020
year_note: "Năm ước lượng: trang chỉ ghi \"Last edited Jun 2024\"; file migration ví dụ trong bài mang ngày 17/12/2019, nên bài đăng khoảng cuối 2019–đầu 2020. Wayback CDX không trả kết quả."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://gocardless.com/blog/fear-free-postgresql-migrations-for-rails/"
tags: "Postgres, Schema migration, Lock, Rails, Nandi, Static analysis"
concepts: ["migration-khong-downtime", "deploy-va-release-an-toan"]
fulltext: true
---
# Fear-free PostgreSQL migrations for Rails

**[[gocardless]] · 2020 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://gocardless.com/blog/fear-free-postgresql-migrations-for-rails/)

> Năm bài là ước lượng (xem `year_note`). Nối tiếp [[gocardless-2015-postgres-migration-khong-downtime]].

## Bối cảnh
- Postgres là database mặc định của GoCardless, đứng sau monolith API chính (Rails). Schema đổi qua migration của Rails.
- Phần lớn DDL lấy lock **`ACCESS EXCLUSIVE`** (chặn cả đọc lẫn ghi). Bẫy lớn hơn là **queue lock**: nếu một batch job dài đang giữ `ROW EXCLUSIVE`, lệnh DDL phải chờ, và **mọi query đến sau xếp sau nó**. Khoá thật chỉ giữ một phần giây, nhưng bảng không dùng được suốt thời gian chờ. Mặc định Postgres không bao giờ timeout query, nên thêm một cột cũng có thể làm sập app.
- Migration trông vô hại của Rails như `add_reference :payments, :customer, foreign_key: true` sinh ra một transaction thêm cột **và** thêm foreign key: lock `ACCESS EXCLUSIVE` trên **cả hai** bảng, giữ suốt lúc kiểm constraint (chậm trên bảng lớn). Database càng lớn thì càng bị cắn nhiều hơn.
- Theo GoCardless, đó là rò rỉ trừu tượng: muốn tránh thì phải có hiểu biết sâu về concurrency của Postgres, thường chỉ có được sau một lần incident.

## Thay đổi chính
- Bước đầu: gem `activerecord-safer_migrations` đặt **lock timeout và statement timeout thấp** mặc định, để không vô tình table lock vô thời hạn.
- **Nandi**: một DSL migration thay cho `ActiveRecord::Migration`, chỉ cho viết migration **an toàn về availability**, rồi **biên dịch** ra migration ActiveRecord thường (kèm timeout).
  - Ví dụ thêm foreign key: Nandi sinh ba migration (thêm cột; thêm constraint với `NOT VALID` chỉ cập nhật catalog; validate constraint trong transaction riêng).
  - Vì là compiler, nó **phân tích tĩnh cả migration trước khi chạy bất cứ phần nào**, ví dụ chặn việc lock exclusive hơn một bảng.
  - Đã viết gần **600 migration** bằng Nandi trong production.
- So với gem khác: `strong_migrations` chỉ quét lệnh và báo lỗi khi rõ ràng không an toàn; `pg_ha_migrations` và `safe-pg-migrations` tắt transaction để giữ lock ngắn, nhưng migration hỏng giữa chừng thì không chạy lại được và người phải vào `psql` sửa tay. GoCardless giữ transaction để migration **chạy lại được**.

## Bài học cho SWE
- Rủi ro của DDL không chỉ là thời gian giữ lock mà là **thời gian chờ lock**, vì mọi query sau xếp hàng sau nó: luôn đặt lock timeout ([[migration-khong-downtime]]).
- Biến kiến thức "vết sẹo" thành công cụ: một compiler từ chối migration nguy hiểm tốt hơn hy vọng reviewer nhớ ([[deploy-va-release-an-toan]]).
- Tách thay đổi thành nhiều bước nhỏ, mỗi bước khoá ngắn (ví dụ `NOT VALID` rồi validate riêng).
- Migration nên chạy lại được; sửa tay trong `psql` là nguồn lỗi mới.

## Liên quan
- [[migration-khong-downtime]]
- [[deploy-va-release-an-toan]]
- Cùng công ty: [[gocardless-2015-postgres-migration-khong-downtime]], [[gocardless-2017-incident-postgres]], [[gocardless-2020-su-co-vault-tls]]
