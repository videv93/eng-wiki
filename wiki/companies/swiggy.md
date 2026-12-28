---
type: "company"
name: "Swiggy"
years: "2017–2021"
sources: 2
---
# Swiggy

## Mạch tiến hoá
Swiggy (giao đồ ăn, Ấn Độ), năm 2017: logic gửi push/SMS/email rải trong service của từng team được gom thành nền tảng Kabootar gồm 8 microservice nối qua RabbitMQ, message tự chứa cả kế hoạch retry/fallback, mọi domain là state machine được lưu, scheduler nhúng vào mọi service [[swiggy-2017-kabootar-communication-platform]]. Năm 2021, với hơn 400 microservice, Swiggy đưa test ở mức API của từng service thành mặc định nhờ một thư viện dựng dependency và mock [[swiggy-2021-service-level-testing]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2017 | 2. Tăng trưởng | Kabootar: nền tảng gửi tin chung, 8 microservice qua RabbitMQ (pull), state machine, retry/fallback trong message; 1 triệu message/15 phút trên 4 máy. | [[swiggy-2017-kabootar-communication-platform]] |
| 2021 | 3. Quy mô lớn | Hơn 400 microservice: service level test thay cho chỉ unit test, thư viện Oh-My-Test-Helper (Go, Java); gần trăm service dùng trong 6 tháng. | [[swiggy-2021-service-level-testing]] |

## Concept liên quan
- [[event-driven-va-message-queue]]
- [[kiem-thu-do-tin-cay]]
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
- [[notification-platform]]
