---
type: "company"
name: "Booking.com"
years: "2014–2019"
sources: 3
---
# Booking.com

## Mạch tiến hoá
Booking.com scale đọc bằng hàng nghìn slave MySQL (2014). Crash-safe replication của MySQL 5.6 tải lại binlog từ master sau mỗi lần khởi động, đè lên card mạng của master; họ đặt Binlog Server cục bộ trên slave để phục hồi không chạm master [[booking-2014-crash-safe-replication]]. Năm 2017, khi bộ phận đã gần 2.000 người, Booking.com viết lại quy trình xử lý sự cố quanh nguyên tắc "escalations are cheap" [[booking-2017-incidents-day-after]]. Năm 2019, với 50.000+ server, Booking.com mô tả cách chia việc vận hành giữa team reliability và team sản phẩm theo ba mức hỗ trợ, do lãnh đạo sản phẩm chọn theo độ quan trọng; developer luôn ở trong lịch trực [[booking-2019-reliability-va-product-team]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2014 | 2. Tăng trưởng | Hàng nghìn slave MySQL; Binlog Server cục bộ để relay log recovery không tải lại từ master. | [[booking-2014-crash-safe-replication]] |
| 2017 | 3. Quy mô lớn | Quy trình sự cố cho gần 2.000 người: escalations are cheap, Incident Leader, RFO không đổ lỗi. | [[booking-2017-incidents-day-after]] |
| 2019 | 3. Quy mô lớn | Reliability Collaboration Model: ba mức hỗ trợ giữa team reliability và team sản phẩm, Ownership Map. | [[booking-2019-reliability-va-product-team]] |

## Concept liên quan
- [[failover-va-replica]]
- [[mo-hinh-to-chuc-sre]]
- [[nen-tang-noi-bo-cho-service]]
- [[scale-doc-truoc]]
- [[su-co-va-postmortem]]
- [[xu-ly-su-co-va-on-call]]
