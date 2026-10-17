---
type: "company"
name: "Doximity"
years: "2022–2022"
sources: 1
---
# Doximity

## Mạch tiến hoá
Mọi app Rails dùng Kafka qua gem nội bộ dox-messaging. Năm 2022 họ thay ruby-kafka (heartbeat chung thread, gây rebalancing storm) bằng rdkafka trên librdkafka mà giữ nguyên interface; qua đợt segfault khi rollout, throughput consumer tăng vài lần [[doximity-2022-ruby-kafka]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2022 | 2. Tăng trưởng | dox-messaging: ruby-kafka → rdkafka; producer registry lazy-load; consumer tối thiểu 400.000 message/phút. | [[doximity-2022-ruby-kafka]] |

## Concept liên quan
- [[event-driven-va-message-queue]]
- [[nen-tang-noi-bo-cho-service]]
