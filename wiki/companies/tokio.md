---
type: "company"
name: "Tokio"
years: "2018–2019"
sources: 2
---
# Tokio

## Mạch tiến hoá
Tokio là async runtime open source cho Rust, không phải một công ty; bài 8/2019 giới thiệu thư viện `tracing` (trước tên `tokio-trace`): trong runtime async một thread chạy xen kẽ nhiều task nên thứ tự log không còn chỉ ra ngữ cảnh, và ngữ cảnh được mang tường minh bằng span lồng nhau có field, với API instrumentation tách khỏi bộ thu (Subscriber) [[tokio-2019-diagnostics-tracing]]. Trước đó (2/2018), cải tổ tách reactor khỏi executor và biến `tokio` thành facade với các crate con khai báo mức ổn định [[tokio-2018-tokio-reform]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2018 | 2. Tăng trưởng | Tokio reform: tách reactor khỏi executor, event loop mặc định; facade + crate con có mức ổn định, phát hành ít làm vỡ hệ sinh thái. | [[tokio-2018-tokio-reform]] |
| 2019 | 2. Tăng trưởng | Thư viện `tracing`: span + event + field có kiểu thay log tuần tự cho code async; Subscriber là điểm mở rộng; đổi bộ lọc lúc chạy. | [[tokio-2019-diagnostics-tracing]] |

## Concept liên quan
- [[doi-ngon-ngu-va-runtime]]
- [[quan-ly-fleet-va-migrate-code]]
- [[tracing-phan-tan]]
