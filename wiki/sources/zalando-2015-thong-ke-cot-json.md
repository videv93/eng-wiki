---
type: "source"
company: "Zalando"
year: 2015
year_note: "Tháng 11/2015 theo đường dẫn của bài."
stage: "2. Tăng trưởng"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.zalando.com/posts/2015/11/achieving-correct-bloat-estimates-of-json-data-in-postgresql.html"
tags: "PostgreSQL, ANALYZE, JSON, Bloat, Operator class"
concepts: ["query-planner-va-hieu-nang-truy-van"]
fulltext: true
---
# Cột JSON không có thống kê, nên bảng lành bị báo phình 75% (Zalando, 2015)

**[[zalando]] · 2015 · 2. Tăng trưởng · Độ khó: Khó** — [bài gốc](https://engineering.zalando.com/posts/2015/11/achieving-correct-bloat-estimates-of-json-data-in-postgresql.html)

> Số liệu là theo Zalando, 2015. Bản web của bài mất nhiều đoạn mã trong dòng, trang này chỉ dùng phần còn đọc được.

## Bối cảnh
Query ước tính bloat báo 40 trên 54 GB của bảng lớn là chỗ trống, bảng nhỏ có khi tới 95%. Con số quá lạ nên team kiểm tra trước khi dọn.

## Nguyên nhân
Kiểu `JSON` không có toán tử so sánh bằng, nên `ANALYZE` không thu thống kê cho cột đó. Query ước tính cần độ rộng trung bình của cột, thiếu nó thì ra kết quả sai. `JSONB` có toán tử này, nhưng đổi kiểu cho khoảng 100 GB trên mỗi shard, tổng cộng tám shard, là không khả thi.

## Cách vá
1. Tạo schema `dontuse`, thu hồi quyền public để không ai so sánh JSON nhầm.
2. Định nghĩa toán tử bằng nhau trên text, kèm operator class mặc định cho `JSON`.
3. Chạy lại `ANALYZE` là có thống kê.

## Cái giá
Với hàm so sánh viết bằng SQL, `ANALYZE` hai triệu dòng mất 19 giây thay vì 200 ms. PL/pgSQL đỡ hơn. Nhanh nhất là sửa thẳng catalog để dùng hàm của kiểu text, cách mà chính tác giả khuyên đừng thử ở nhà. Bản sửa đúng nằm trong lõi Postgres 9.5.

## Bài học cho SWE
- Khi một chỉ số bảo trì trông vô lý thì kiểm tra dữ liệu đầu vào của nó trước khi hành động (vì ở đây bảng không phình, chỉ thiếu thống kê).

## Liên quan
- [[query-planner-va-hieu-nang-truy-van]]
- [[render-2024-postgres-stats]] (cũng thiếu thống kê vì JSON, nhưng làm sai plan)
