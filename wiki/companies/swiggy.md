---
type: "company"
name: "Swiggy"
years: "2017–2017"
sources: 1
---
# Swiggy

## Mạch tiến hoá
Nguồn duy nhất của Swiggy (giao đồ ăn, Ấn Độ) trong wiki (2017): logic gửi push/SMS/email rải trong service của từng team được gom thành nền tảng Kabootar gồm 8 microservice nối qua RabbitMQ, message tự chứa cả kế hoạch retry/fallback, mọi domain là state machine được lưu, scheduler nhúng vào mọi service [[swiggy-2017-kabootar-communication-platform]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2017 | 2. Tăng trưởng | Kabootar: nền tảng gửi tin chung, 8 microservice qua RabbitMQ (pull), state machine, retry/fallback trong message; 1 triệu message/15 phút trên 4 máy. | [[swiggy-2017-kabootar-communication-platform]] |

## Concept liên quan
- [[event-driven-va-message-queue]]
- [[nen-tang-noi-bo-cho-service]]
