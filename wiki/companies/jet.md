---
type: "company"
name: "Jet"
years: "2018–2018"
sources: 1
---
# Jet

## Mạch tiến hoá
Sàn bán lẻ online của Mỹ, chạy trên Azure và viết phần lớn bằng F#. Nguồn duy nhất trong wiki (2018) kể hệ quản lý order: khi luồng nghiệp vụ rải trên hàng chục microservice thành khó debug, từ 2017 Jet gom phần điều phối vào một workflow engine tự xây [[jet-2018-order-management-workflow]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2017→2018 | 4. Điều chỉnh | OMS 2.0: workflow engine tự xây, journal là source of truth, side effect tách khỏi phần chạy step. | [[jet-2018-order-management-workflow]] |

## Concept liên quan
- [[event-sourcing-va-cqrs]]
- [[job-queue-va-workflow]]
- [[monolith-va-microservices]]
- [[order-inventory-va-reservation]]
