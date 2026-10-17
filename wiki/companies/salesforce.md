---
type: "company"
name: "Salesforce"
years: "2026–2026"
sources: 1
---
# Salesforce

## Mạch tiến hoá
Cloud Atlas là kho dữ liệu định danh toàn cầu phía sau phần lớn việc xác thực của Salesforce, mục tiêu five nines. Năm 2026 họ bỏ rate limit theo từng instance (sai khi autoscale, không thấy tổng tải của khách) và tránh rate limit tập trung (thêm điểm hỏng), chuyển sang load shedding theo queue time và quota toàn cục không cần coordinator [[salesforce-2026-load-shedding-tier-0]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 3. Quy mô lớn | Load shedding theo queue time, ưu tiên đăng nhập; quota toàn cục chia sẻ giữa server, chống noisy neighbor. | [[salesforce-2026-load-shedding-tier-0]] |

## Concept liên quan
- [[hot-partition-va-thundering-herd]]
- [[load-shedding-va-backpressure]]
