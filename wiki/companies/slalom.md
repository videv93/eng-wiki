---
type: "company"
name: "Slalom Build"
years: "2016–2018"
sources: 2
---
# Slalom Build

## Mạch tiến hoá
Nguồn duy nhất của Slalom Build (công ty tư vấn) trong wiki là bài đề xuất kèm proof of concept năm 2016: "Lego monolith" gom nhiều bounded context vào một repo và một đơn vị deploy, ép ranh giới bằng phụ thuộc module Gradle, cho service nói chuyện qua REST hoặc queue. Theo tác giả, cách này cho phần lớn lợi ích của microservices mà không đòi trước các điều kiện như provisioning nhanh, monitoring cho tracing, CD và autoscale, và tách một service ra sau là việc dễ [[slalom-2016-lego-monolith]]. Năm 2018 họ mô tả kiến trúc nhiều tài khoản AWS đã làm cho Discover: tài khoản lõi tách đăng nhập và log, tài khoản team đồng nhất tạo bằng pipeline [[slalom-2018-aws-multi-account]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2016 | 1. Khởi đầu | (Bài đề xuất, POC) Lego monolith: bounded context trong một repo và một deploy, module Gradle, REST/queue giữa service, datasource riêng. | [[slalom-2016-lego-monolith]] |
| 2018 | 2. Tăng trưởng | Kiến trúc nhiều tài khoản AWS cho khách hàng Discover: identity/logging/core, assume role, pipeline tạo tài khoản. | [[slalom-2018-aws-multi-account]] |

## Concept liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[monolith-va-microservices]]
