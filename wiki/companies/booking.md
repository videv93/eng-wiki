---
type: "company"
name: "Booking.com"
years: "2014–2019"
sources: 8
---
# Booking.com

## Mạch tiến hoá
Booking.com scale đọc bằng hàng nghìn slave MySQL (2014). Crash-safe replication của MySQL 5.6 tải lại binlog từ master sau mỗi lần khởi động, đè lên network card của master; họ đặt Binlog Server cục bộ trên slave để phục hồi không chạm master [[booking-2014-crash-safe-replication]]. Năm 2017, khi bộ phận đã gần 2.000 người, Booking.com viết lại quy trình xử lý incident quanh nguyên tắc "escalations are cheap" [[booking-2017-incidents-day-after]]. Năm 2019, với 50.000+ server, Booking.com mô tả cách chia việc vận hành giữa team reliability và team sản phẩm theo ba mức hỗ trợ, do lãnh đạo sản phẩm chọn theo độ quan trọng; developer luôn ở trong lịch on-call [[booking-2019-reliability-va-product-team]]. Năm 2015–2016, Booking đo parallel replication của MySQL/MariaDB trên chính workload production để xem có nâng được trần ghi của master hay không: kiểu bảo thủ chỉ 1,3–2,1 lần [[booking-2015-parallel-replication-benchmark]], kiểu lạc quan tới 3,78 lần nhưng vẫn xa mức mong muốn [[booking-2016-optimistic-parallel-replication]]. Hai phần đầu của series (3/2015) giải thích cơ chế: độ song song lấy từ group commit của master bị intermediate master làm rơi mất, nên phải thay bằng Binlog Server [[booking-2015-better-parallel-replication]]; và group commit trên slave chia chi phí fsync cho intermediate master ở DC xa nằm trên đĩa dùng chung [[booking-2015-slave-group-commit]]. Năm 2017, một lần truy vết lỗi trên load balancer cho thấy chính health check (gọi curl) làm phình cache của kernel tới mức khoá mọi CPU vài giây [[booking-2017-troubleshooting-dlb]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2014 | 2. Tăng trưởng | Hàng nghìn slave MySQL; Binlog Server cục bộ để relay log recovery không tải lại từ master. | [[booking-2014-crash-safe-replication]] |
| 2015 | 3. Quy mô lớn | Đo parallel replication (MariaDB 10.0) trên workload production: chỉ 1,3–2,1 lần; theo Booking không phải lời giải để tránh sharding. | [[booking-2015-parallel-replication-benchmark]] |
| 2015 | 3. Quy mô lớn | Parallel replication lấy song song từ binlog group commit; intermediate master chia độ song song 2 đến gần 4 lần, thay bằng Binlog Server. | [[booking-2015-better-parallel-replication]] |
| 2015 | 3. Quy mô lớn | Slave group commit (MariaDB 10.0) cho intermediate master trên đĩa dùng chung với sync_binlog=1: chia chi phí fsync cho cả nhóm, theo kịp master. | [[booking-2015-slave-group-commit]] |
| 2016 | 3. Quy mô lớn | Optimistic parallel replication (MariaDB 10.1): tốt hơn kiểu bảo thủ, tốt nhất 3,78 lần nhờ prefetch IO; DDL dày đặc làm tắc pipeline. | [[booking-2016-optimistic-parallel-replication]] |
| 2017 | 3. Quy mô lớn | Quy trình incident cho gần 2.000 người: escalations are cheap, Incident Leader, RFO không đổ lỗi. | [[booking-2017-incidents-day-after]] |
| 2017 | 3. Quy mô lớn | Load balancer mất traffic 50 giây: BFD lỡ hello vì kernel thu hồi page cache dồn dập; gốc là curl trong health check làm phình dentry cache. | [[booking-2017-troubleshooting-dlb]] |
| 2019 | 3. Quy mô lớn | Reliability Collaboration Model: ba mức hỗ trợ giữa team reliability và team sản phẩm, Ownership Map. | [[booking-2019-reliability-va-product-team]] |

## Concept liên quan
- [[batching-va-round-trip]]
- [[dns-va-network]]
- [[failover-va-replica]]
- [[mo-hinh-to-chuc-sre]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[scale-doc-truoc]]
- [[sharding-va-tach-database]]
- [[su-co-va-postmortem]]
- [[xu-ly-su-co-va-on-call]]
