---
type: "company"
name: "Tokio"
years: "2019–2019"
sources: 1
---
# Tokio

## Mạch tiến hoá
Tokio là async runtime mã nguồn mở cho Rust, không phải một công ty; nguồn duy nhất trong wiki (8/2019) giới thiệu thư viện `tracing` (trước tên `tokio-trace`): trong runtime async một thread chạy xen kẽ nhiều task nên thứ tự log không còn chỉ ra ngữ cảnh, và ngữ cảnh được mang tường minh bằng span lồng nhau có field, với API instrumentation tách khỏi bộ thu (Subscriber) [[tokio-2019-diagnostics-tracing]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 2. Tăng trưởng | Thư viện `tracing`: span + event + field có kiểu thay log tuần tự cho code async; Subscriber là điểm mở rộng; đổi bộ lọc lúc chạy. | [[tokio-2019-diagnostics-tracing]] |

## Concept liên quan
- [[tracing-phan-tan]]
