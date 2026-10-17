---
title: "Dismissing Python Garbage Collection at Instagram"
company: "Instagram"
year: 2017
url: "https://instagram-engineering.com/dismissing-python-garbage-collection-at-instagram-4dca40b29172"
fulltext: false
---
# Dismissing Python Garbage Collection at Instagram

> Chưa có toàn văn. Chạy `tools/crawl.py` để tải về.

Tóm tắt từ sheet 'Bài chọn lọc':

- Bối cảnh: Vẫn là Django/Python ở quy mô hàng trăm triệu user.
- Thay đổi: Tắt GC của CPython trong web worker để tăng chia sẻ bộ nhớ copy-on-write, giảm RAM và tăng throughput.
- Vì sao: Chi phí server tăng; thay vì viết lại bằng ngôn ngữ khác, họ đo đạc và tối ưu chính runtime đang dùng.
- Bài học: Viết lại hệ thống không phải lựa chọn duy nhất. Đo trước, tối ưu đúng điểm nghẽn.
