---
type: "company"
name: "Ele.me"
years: "2020–2020"
sources: 6
---
# Ele.me

## Mạch tiến hoá
Nền tảng giao đồ ăn (sau thuộc Alibaba). Năm 2012 mọi module lõi nằm trong một ứng dụng Python tên Zeus. Năm 2015 team đơn hàng 4 người tách Zeus thành các service qua sáu bước, từ module trong repo chung tới deploy vật lý riêng (3/2016), không gây incident nào [[eleme-2020-tien-hoa-he-thong-giao-dich]]. Series 6 phần kể tiếp: shard DB đơn hàng và message broadcast [[eleme-2020-giao-dich-phan-2]], dựng test tự động và diễn tập lỗi [[eleme-2020-giao-dich-phan-3]], vấn đề Redis và polling [[eleme-2020-giao-dich-phan-4]], incident RabbitMQ dùng chung [[eleme-2020-giao-dich-phan-5]], tách giao dịch thuận/nghịch theo domain [[eleme-2020-giao-dich-phan-6]]. Theo tác giả, một nửa quá trình tiến hoá đến từ incident.

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2012 | 1. Khởi đầu | Zeus: một ứng dụng Python gom đơn hàng, user, nhà hàng; commit đầu của module đơn hàng 9/2012. | [[eleme-2020-tien-hoa-he-thong-giao-dich]] |
| 2015 | 2. Tăng trưởng | Tách Zeus: module → proxy + registry chuyển traffic → tách repo → tách config → deploy riêng (3/2016). | [[eleme-2020-tien-hoa-he-thong-giao-dich]] |
| 2015 | 2. Tăng trưởng | Shard DB đơn hàng 2 chiều × 120 shard (9/2015 → 3/2016, 10 phút chặn ghi); message broadcast bằng RabbitMQ; bản viết lại bị architecture review bác. | [[eleme-2020-giao-dich-phan-2]] |
| 2016 | 2. Tăng trưởng | Team test; Robot Framework + Jenkins; performance test Locust; diễn tập lỗi Kennel tìm ra timeout và cân tải sai. | [[eleme-2020-giao-dich-phan-3]] |
| 2016 | 3. Quy mô lớn | Nút cổ chai dời sang Redis: cache API polling vô dụng làm đầy cluster mới; pipeline cập nhật cache hỏng không ai biết. | [[eleme-2020-giao-dich-phan-4]] |
| 2016 | 3. Quy mô lớn | Incident RabbitMQ dùng chung (client sai prefetch) → cluster riêng 7 node cho đơn hàng; hệ đơn hàng ảo bảng cơ bản + mở rộng. | [[eleme-2020-giao-dich-phan-5]] |
| 2016 | 4. Điều chỉnh | Tách giao dịch thuận/nghịch (và team); gộp ToB/ToD sai lầm vào dữ liệu mở rộng; tác giả: một nửa tiến hoá do incident. | [[eleme-2020-giao-dich-phan-6]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[giao-dich-phan-tan]]
- [[migration-khong-downtime]]
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
- [[realtime-va-fan-out]]
- [[sharding-va-tach-database]]
- [[su-co-va-postmortem]]
