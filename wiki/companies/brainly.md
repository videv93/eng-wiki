---
type: "company"
name: "Brainly"
years: "2018–2018"
sources: 1
---
# Brainly

## Mạch tiến hoá
Nền tảng hỏi đáp cho học sinh, kiến trúc microservice giao tiếp bằng event. Nguồn đầu tiên trong wiki (2018) kể service Feed: queue at-least-once và không giữ thứ tự nên Feed lưu event vào PostgreSQL, dựng lại state theo timestamp, rồi ghi read model có version [[brainly-2018-content-feed-event-sourcing]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2018 | 2. Tăng trưởng | Feed câu hỏi dùng event sourcing và CQRS trên PostgreSQL: UUID chống trùng, timestamp sắp thứ tự, optimistic locking theo version cho read model. | [[brainly-2018-content-feed-event-sourcing]] |

## Concept liên quan
- [[event-driven-va-message-queue]]
- [[event-sourcing-va-cqrs]]
