---
type: "source"
company: "LinkedIn"
year: 2009
year_note: "Ngày đăng 2009-03-20 (blog.linkedin.com), lấy qua Wayback 2023. Phần II (cách hoạt động) không tải được. Bài ngoài sheet, lấy ở đợt 55."
stage: "2. Tăng trưởng"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://blog.linkedin.com/2009/03/20/project-voldemort-scaling-simple-storage-at-linkedin"
tags: "Voldemort, Dynamo, Key-value store, Write scaling, Who's Viewed My Profile, Offline computed data, Open source"
concepts: ["chon-database-theo-workload", "sharding-va-tach-database", "key-value-store"]
fulltext: true
---
# Project Voldemort: Scaling Simple Storage at LinkedIn

**[[linkedin]] · 2009 · 2. Tăng trưởng · Độ khó: Dễ** — [bài gốc](https://blog.linkedin.com/2009/03/20/project-voldemort-scaling-simple-storage-at-linkedin)

## Bối cảnh
- LinkedIn bắt đầu bằng một DB lớn và cluster front-end (cộng một đồ thị xã hội trong RAM trên máy riêng). DB được tách thành các service riêng cho profile, search, nhóm, network update, công ty; có read replica nhưng **chưa có cách scale ghi**.
- Tính năng nhiều ghi như **Who's Viewed My Profile** (ghi nhiều ngang đọc) và dữ liệu tính offline (profile tương tự, tập cặp rất lớn) không vừa mô hình đó.

## Thay đổi chính
- Xem xét Bigtable nhưng không có GFS low latency; chọn hướng **Dynamo** của Amazon: KV phân tán, low latency, high availability. Không cố thay Hadoop (phân tích), DB (query phức tạp) hay search.
- Open source khoảng 2/2009, gần 50 đóng góp từ bên ngoài.
- Hướng tiếp: thêm node dần, hỗ trợ dữ liệu batch tính từ Hadoop, client ngôn ngữ khác.

## Kết quả (2009)
- Các ứng dụng hàng trăm triệu đọc/ghi mỗi ngày giảm latency từ hơn 400 ms xuống dưới 10 ms, trong khi lưu nhiều dữ liệu hơn.

## Bài học cho SWE
- Tách DB theo tính năng giải được đọc (replica) nhưng không giải được ghi; KV kiểu Dynamo cho dữ liệu truy cập theo key là bước tiếp theo phổ biến.

## Liên quan
- [[key-value-store]]
- [[linkedin-2015-brief-history-scaling]] · [[linkedin-2015-espresso]] (thay Voldemort cho dữ liệu chính) · [[linkedin-2017-venice-helix]] (thay Voldemort Read-Only) · [[linkedin-2014-pinot]]
- [[chon-database-theo-workload]] · [[sharding-va-tach-database]]
