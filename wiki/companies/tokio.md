---
type: "company"
name: "Tokio"
years: "2019–2019"
sources: 1
---
# Tokio

## Mạch tiến hoá
Tokio là runtime async mã nguồn mở của Rust. Nguồn duy nhất trong wiki (8/2019, blog tokio.rs) giới thiệu thư viện `tracing`: log theo dòng mất nghĩa khi hàng nghìn task chạy xen nhau trên vài thread, nên sự kiện được ghi trong span lồng nhau có field kiểu, API instrument (`tracing-core`) tách khỏi Subscriber thay được để thư viện và ứng dụng dùng chung một chuẩn, và bộ lọc dựa trên field của span được đổi lúc đang chạy [[tokio-2019-tracing-chan-doan-async]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 2. Tăng trưởng | `tracing`: span lồng nhau + field có kiểu cho chương trình async, Subscriber thay được, lọc động theo span; Linkerd 2 và Vector dùng. | [[tokio-2019-tracing-chan-doan-async]] |

## Concept liên quan
- [[observability-va-monitoring]]
- [[tracing-phan-tan]]
