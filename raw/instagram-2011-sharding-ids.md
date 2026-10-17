---
title: "Sharding & IDs at Instagram"
company: "Instagram"
year: 2011
url: "https://instagram-engineering.com/sharding-ids-at-instagram-1cf5a71e5a5c"
fulltext: false
---
# Sharding & IDs at Instagram

> Chưa có toàn văn. Chạy `tools/crawl.py` để tải về.

Tóm tắt từ sheet 'Bài chọn lọc':

- Bối cảnh: Startup vài kỹ sư, user tăng rất nhanh sau khi ra mắt, dữ liệu nằm trên PostgreSQL.
- Thay đổi: Chia dữ liệu thành nhiều shard logic trên Postgres; tự sinh ID 64-bit (thời gian + shard + sequence) ngay trong DB.
- Vì sao: Một DB không chịu nổi lượng ghi; khi chia shard thì auto-increment không còn duy nhất toàn hệ thống.
- Bài học: Chia shard logic nhiều hơn số máy vật lý để sau này dời shard dễ. ID có thời gian giúp sắp xếp không cần thêm cột.
