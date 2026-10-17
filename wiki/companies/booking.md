---
type: "company"
name: "Booking.com"
years: "2014–2014"
sources: 1
---
# Booking.com

## Mạch tiến hoá
Booking.com scale đọc bằng hàng nghìn slave MySQL (2014). Crash-safe replication của MySQL 5.6 tải lại binlog từ master sau mỗi lần khởi động, đè lên card mạng của master; họ đặt Binlog Server cục bộ trên slave để phục hồi không chạm master [[booking-2014-crash-safe-replication]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2014 | 2. Tăng trưởng | Hàng nghìn slave MySQL; Binlog Server cục bộ để relay log recovery không tải lại từ master. | [[booking-2014-crash-safe-replication]] |

## Concept liên quan
- [[failover-va-replica]]
- [[scale-doc-truoc]]
