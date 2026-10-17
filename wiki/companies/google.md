---
type: "company"
name: "Google"
years: "2020–2021"
sources: 2
---
# Google

## Mạch tiến hoá
Năm 2020 Google Meet tăng 30 lần trong khoảng ba tháng vì COVID-19. SRE chạy một incident kéo dài cho rủi ro năng lực: năm workstream, dự báo thay cho xu hướng lịch sử, task "béo" hơn để giảm overhead, nút giảm chất lượng dựng sẵn, tự động hoá việc tăng năng lực [[google-2020-meet-30x]]. Năm 2021, một SRE của Google viết về quản lý phụ thuộc giữa microservice (bằng ví dụ hư cấu): tăng trưởng không đồng đều giữa vùng, cô lập miền lỗi, và lập SLO từ SLO của mọi backend [[google-2021-microservice-dependency]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020 | 3. Quy mô lớn | Meet 30x: incident cho rủi ro năng lực, task cỡ 4x xử lý 1,8 lần request, HD→SD làm lối thoát, hơn 100 triệu người/ngày. | [[google-2020-meet-30x]] |
| 2021 | 4. Điều chỉnh | Bài InfoQ của một SRE Google: tăng trưởng không đồng đều, cô lập miền lỗi, lập SLO từ SLO các backend. | [[google-2021-microservice-dependency]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[do-tin-cay-va-multi-region]]
- [[load-shedding-va-backpressure]]
- [[monolith-va-microservices]]
- [[su-co-va-postmortem]]
