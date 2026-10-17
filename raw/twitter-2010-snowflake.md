---
title: "Announcing Snowflake"
company: "Twitter"
year: 2010
url: "https://blog.twitter.com/engineering/en_us/a/2010/announcing-snowflake"
fulltext: false
---
# Announcing Snowflake

> Chưa có toàn văn. Chạy `tools/crawl.py` để tải về.

Tóm tắt từ sheet 'Bài chọn lọc':

- Bối cảnh: Giai đoạn 'Fail Whale', hệ thống Rails + MySQL quá tải thường xuyên.
- Thay đổi: Tạo dịch vụ Snowflake sinh ID 64-bit phân tán (thời gian + máy + sequence), không cần DB trung tâm.
- Vì sao: Khi rời khỏi một MySQL duy nhất, auto-increment không còn dùng được và ID cần sắp xếp được theo thời gian.
- Bài học: Sinh ID là bài toán đầu tiên vỡ khi phân tán dữ liệu. So sánh với cách của Instagram cùng năm.
