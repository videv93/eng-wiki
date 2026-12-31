---
type: "company"
name: "Clerk"
years: "2026–2026"
sources: 1
---
# Clerk

## Mạch tiến hoá
Dịch vụ đăng nhập và quản lý user cho ứng dụng của khách. Nguồn duy nhất trong wiki (2026) là postmortem một lần auto analyze của Postgres lật plan và làm sập dịch vụ khoảng 90 phút [[clerk-2026-analyze-lat-plan]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 2. Tăng trưởng | Plan flip do auto analyze; sau đó tăng statistics target, viết lại query, thêm alert. | [[clerk-2026-analyze-lat-plan]] |

## Concept liên quan
- [[query-planner-va-hieu-nang-truy-van]]
- [[su-co-va-postmortem]]
