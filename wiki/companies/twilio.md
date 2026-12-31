---
type: "company"
name: "Twilio"
years: "2011–2017"
sources: 3
---
# Twilio

## Mạch tiến hoá
Năm 2014 Twilio tách dữ liệu cuộc gọi đang chạy khỏi dữ liệu đã xong, đặt service trước DB, rồi shard MySQL theo AccountSid (range + lookup), tất cả không downtime nhờ shadow proxy và account flag [[twilio-2014-thay-data-pipeline]]. Năm 2017, hệ queue Ratequeue chuyển từ failover tay (20 phút trở lên) sang tự động khoảng 1 phút, kiểm chứng bằng chaos test định kỳ [[twilio-2017-ratequeue]]. Từ 2011 Twilio đã nêu nguyên tắc: five nines nghĩa là người không thể nằm trong vòng khắc phục, và lưu trữ dữ liệu là phần khó nhất [[twilio-2011-ha-cloud]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2011 | 2. Tăng trưởng | Nguyên tắc HA: five nines cần tự phục hồi; lưu trữ dữ liệu là bài toán khó nhất. | [[twilio-2011-ha-cloud]] |
| 2014 | 2. Tăng trưởng | Tách in-flight/post-flight; service trước DB; shard MySQL theo AccountSid; shard mới làm slave rồi tách, ID chẵn/lẻ. | [[twilio-2014-thay-data-pipeline]] |
| 2017 | 3. Quy mô lớn | Ratequeue (queue + rate limit trên Redis shard): failover tự động khoảng 1 phút, chaos test mỗi 4 giờ trên staging. | [[twilio-2017-ratequeue]] |

## Concept liên quan
- [[chon-database-theo-workload]]
- [[failover-va-replica]]
- [[job-queue-va-workflow]]
- [[migration-khong-downtime]]
- [[sharding-va-tach-database]]
- [[sinh-id-phan-tan]]
- [[su-co-va-postmortem]]
- [[tu-dong-hoa-van-hanh]]
