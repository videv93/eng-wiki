---
title: "What Powers Instagram: Hundreds of Instances, Dozens of Technologies"
company: "Instagram"
year: 2011
url: "https://instagram-engineering.com/what-powers-instagram-hundreds-of-instances-dozens-of-technologies-adf2e22da2ad"
fulltext: false
---
# What Powers Instagram: Hundreds of Instances, Dozens of Technologies

> Chưa có toàn văn. Chạy `tools/crawl.py` để tải về.

Tóm tắt từ sheet 'Bài chọn lọc':

- Bối cảnh: ~14 triệu user, chỉ khoảng 3 kỹ sư, toàn bộ chạy trên AWS (100+ EC2).
- Thay đổi: Django + Postgres (master-replica) + Redis (feed, session) + Memcached + Nginx sau ELB.
- Vì sao: Không phải thay đổi mà là ảnh chụp kiến trúc đơn giản: chọn công nghệ quen thuộc để đội nhỏ vận hành được.
- Bài học: Nguyên tắc: giữ đơn giản, đừng tự phát minh lại, dùng công nghệ đã được kiểm chứng. Đọc bài này trước tiên.
