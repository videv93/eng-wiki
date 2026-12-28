---
type: "source"
company: "PlanetScale"
year: 2023
year_note: "Ngày đăng 2023-03-27 (hiện trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://planetscale.com/blog/connection-pooling"
tags: "Vitess, MySQL, Connection pool, Session settings, ORM"
concepts: ["connection-pooling-va-database-proxy"]
fulltext: true
---
# Connection pool của Vitess và vấn đề câu lệnh SET (PlanetScale, 2023)

**[[planetscale]] · 2023 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://planetscale.com/blog/connection-pooling)

> Theo PlanetScale, 2023 (nhà cung cấp, đồng thời là bên phát triển Vitess). Settings pool khi đó còn sau flag.

## Bối cảnh
Pool ở từng ứng dụng không giới hạn được tổng: hàng trăm server, mỗi server giữ phần của mình, vẫn làm đầy MySQL, trong khi server rảnh lại giữ connection không dùng. YouTube gặp việc này năm 2010 và tạo Vttablet, proxy giữ pool chung với trần cấu hình được; Vitess lớn lên từ đó.

## Thay đổi chính
Connection dùng chung chỉ đúng khi mọi connection giống nhau. Nhiều ORM lại chạy `SET` ngay khi kết nối. Cách xử lý của Vitess qua bốn giai đoạn:
1. Ban đầu bỏ qua `SET`.
2. Từ 7.0, giữ riêng connection cho session đã đổi cài đặt (reserved connection).
3. Trước 15.0, giảm số connection phải giữ riêng: bỏ `SET` nếu giá trị đã trùng, hoặc gắn hint `SET_VAR` của MySQL 8 vào từng query.
4. Từ 15.0, **settings pool**: pool nhớ mỗi connection đang mang cài đặt nào và đưa đúng loại cho query cần.

## Vì sao
- Bỏ qua `SET` không ổn khi Vitess hỗ trợ giao thức MySQL và ORM trông đợi cài đặt có hiệu lực.
- Reserved connection **nằm ngoài pool nên không có trần**. Đủ nhiều session thì MySQL hết connection, đúng thứ pool sinh ra để ngăn.
- `SET_VAR` chỉ hỗ trợ một số biến. Chỉnh mặc định của MySQL cho khớp ORM cũng thất bại khi một cluster phục vụ nhiều ứng dụng với ORM khác nhau.

## Cái giá
Proxy phải theo dõi cài đặt của từng connection. PlanetScale nói latency và tải của Vttablet đã giảm ở khách từng dùng nhiều reserved connection, nhưng không nêu số.

## Bài học cho SWE
- Khi đặt pool trước database thì kiểm ORM chạy lệnh gì lúc mở kết nối (vì một câu `SET` có thể âm thầm vô hiệu hoá pool).
- Khi có ngoại lệ được đi ngoài pool thì đặt trần cho cả ngoại lệ (vì phần không trần sẽ là phần làm cạn connection).

## Liên quan
- [[connection-pooling-va-database-proxy]]
- [[airbnb-2016-maxscale-proxy]] (pool ở proxy phải hiểu transaction)
