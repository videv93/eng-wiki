---
type: "company"
name: "Google"
years: "2006–2021"
sources: 3
---
# Google

## Mạch tiến hoá
Năm 2020 Google Meet tăng 30 lần trong khoảng ba tháng vì COVID-19. SRE chạy một incident kéo dài cho rủi ro năng lực: năm workstream, dự báo thay cho xu hướng lịch sử, task "béo" hơn để giảm overhead, nút giảm chất lượng dựng sẵn, tự động hoá việc tăng năng lực [[google-2020-meet-30x]]. Năm 2021, một SRE của Google viết về quản lý phụ thuộc giữa microservice (bằng ví dụ hư cấu): tăng trưởng không đồng đều giữa vùng, cô lập miền lỗi, và lập SLO từ SLO của mọi backend [[google-2021-microservice-dependency]]. Mốc sớm nhất của Google trong wiki là Chubby (paper 2006, đọc qua tóm tắt của Adrian Colyer): thay cơ chế bầu primary tự chế bằng một dịch vụ khoá dùng chung, rồi dịch vụ này thành name service chính của Google [[google-2006-chubby]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2006 | 3. Quy mô lớn | Chubby (paper OSDI 2006, qua tóm tắt của Adrian Colyer): dịch vụ khoá thô bằng Paxos, thành name service chính; lease + invalidation; bài học về client retry vô hạn. | [[google-2006-chubby]] |
| 2020 | 3. Quy mô lớn | Meet 30x: incident cho rủi ro năng lực, task cỡ 4x xử lý 1,8 lần request, HD→SD làm lối thoát, hơn 100 triệu người/ngày. | [[google-2020-meet-30x]] |
| 2021 | 4. Điều chỉnh | Bài InfoQ của một SRE Google: tăng trưởng không đồng đều, cô lập miền lỗi, lập SLO từ SLO các backend. | [[google-2021-microservice-dependency]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[do-tin-cay-va-multi-region]]
- [[failover-va-replica]]
- [[hot-partition-va-thundering-herd]]
- [[load-shedding-va-backpressure]]
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
- [[su-co-va-postmortem]]
