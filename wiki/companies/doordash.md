---
type: "company"
name: "DoorDash"
years: "2022–2022"
sources: 1
---
# DoorDash

## Mạch tiến hoá
Nguồn duy nhất của DoorDash trong wiki là bài 2022 của một thực tập sinh nghiên cứu (CMU): chaos engineering ở production không hợp với DoorDash vì khách mất đơn, nên thử fault injection có hệ thống ở mức service (Filibuster): tiêm mọi lỗi có thể ở từng chỗ gọi RPC khi chạy test chức năng, buộc developer khai báo hành vi khi dependency lỗi; mới chạy được trên hai service ở môi trường dev [[doordash-2022-fault-injection]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2021 | 3. Quy mô lớn | Filibuster: fault injection có hệ thống mức service cho Kotlin/gRPC, prototype trên hai service (bài 2022). | [[doordash-2022-fault-injection]] |

## Concept liên quan
- [[kiem-thu-do-tin-cay]]
- [[monolith-va-microservices]]
