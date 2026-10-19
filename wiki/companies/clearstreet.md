---
type: "company"
name: "Clear Street"
years: "2020–2020"
sources: 1
---
# Clear Street

## Mạch tiến hoá
Nguồn duy nhất của Clear Street (hạ tầng môi giới chứng khoán, thành lập 2018) trong wiki là bài 2020 về transactional outbox: mỗi service có API gRPC và API streaming qua Kafka; Debezium chỉ nghe các bảng hậu tố `events` chứa message Avro do service tự ghi trong cùng giao dịch, để không phơi schema DB nội bộ lên Kafka. Chạy production khoảng hai năm; phần kể vấn đề gặp phải chưa thấy đăng [[clearstreet-2020-transactional-outbox]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2018 | 1. Khởi đầu | Outbox (bảng hậu tố events, Avro, Schema Registry) + Debezium đọc WAL Postgres lên Kafka thay cho 2PC (bài 2020). | [[clearstreet-2020-transactional-outbox]] |

## Concept liên quan
- [[event-driven-va-message-queue]]
- [[giao-dich-phan-tan]]
