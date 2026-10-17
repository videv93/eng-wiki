---
title: "Instagration Pt. 2: Scaling our infrastructure to multiple data centers"
company: "Instagram"
year: 2015
url: "https://instagram-engineering.com/instagration-pt-2-scaling-our-infrastructure-to-multiple-data-centers-5745cbad7834"
fulltext: false
---
# Instagration Pt. 2: Scaling our infrastructure to multiple data centers

> Chưa có toàn văn. Chạy `tools/crawl.py` để tải về.

Tóm tắt từ sheet 'Bài chọn lọc':

- Bối cảnh: ~400 triệu MAU, hơn 1 triệu request/giây, đã chuyển từ AWS sang hạ tầng Facebook.
- Thay đổi: Mở rộng từ 1 lên 3 data center; tách Postgres, Cassandra, Memcache theo vùng.
- Vì sao: Năm 2012 một cơn bão làm sập gần nửa server, đội mất ~36 giờ dựng lại. Một vùng duy nhất là rủi ro sống còn.
- Bài học: Đa vùng làm vỡ các giả định cũ (ví dụ đếm bằng memcache); cache và replication phải thiết kế lại.
