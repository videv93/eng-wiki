---
title: "New Tweets per second record, and how!"
company: "Twitter"
year: 2013
url: "https://blog.twitter.com/engineering/en_us/a/2013/new-tweets-per-second-record-and-how"
fulltext: false
---
# New Tweets per second record, and how!

> Chưa có toàn văn. Chạy `tools/crawl.py` để tải về.

Tóm tắt từ sheet 'Bài chọn lọc':

- Bối cảnh: Bình thường ~5.700 tweet/giây; đỉnh 143.199 tweet/giây (gấp ~25 lần) mà hệ thống không sập.
- Thay đổi: Tách monolith Ruby thành các dịch vụ trên JVM; thêm lớp lưu trữ và timeline riêng.
- Vì sao: Sau các lần sập trong World Cup 2010, họ kết luận phải thiết kế lại để chịu được đột biến traffic.
- Bài học: Bài kể rõ vì sao monolith Rails không còn đủ và mất mấy năm để chuyển đổi. Bối cảnh rất đáng đọc.
