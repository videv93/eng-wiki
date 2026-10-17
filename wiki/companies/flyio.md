---
type: "company"
name: "Fly.io"
years: "2022–2022"
sources: 1
---
# Fly.io

## Mạch tiến hoá
Fly.io khởi đầu (2019) là nền tảng edge app không có lưu trữ bền, từ chối làm database hơn 300 ngày. Họ thêm volume rồi ra Fly Postgres (2021) như một "automated database": một app Postgres HA (Stolon + Consul) chạy trên chính nền tảng; Consul thành gót chân Achilles nên thay proxy bằng HAProxy hỏi thẳng từng node [[flyio-2022-fly-postgres]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 1. Khởi đầu | Nền tảng edge app không có lưu trữ bền; dữ liệu thật ở us-east-1. | [[flyio-2022-fly-postgres]] |
| 2021 | 2. Tăng trưởng | fly pg create: cụm Postgres 2 node với Stolon + Consul; sau đó HAProxy định tuyến theo health check, Consul đặt gần primary, backup bằng snapshot volume. | [[flyio-2022-fly-postgres]] |

## Concept liên quan
- [[failover-va-replica]]
- [[nen-tang-noi-bo-cho-service]]
- [[tu-dong-hoa-van-hanh]]
