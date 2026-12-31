---
type: "company"
name: "Google"
years: "2006–2024"
sources: 6
---
# Google

## Mạch tiến hoá
Năm 2020 Google Meet tăng 30 lần trong khoảng ba tháng vì COVID-19. SRE chạy một incident kéo dài cho rủi ro năng lực: năm workstream, dự báo thay cho xu hướng lịch sử, task "béo" hơn để giảm overhead, nút giảm chất lượng dựng sẵn, tự động hoá việc tăng năng lực [[google-2020-meet-30x]]. Năm 2021, một SRE của Google viết về quản lý phụ thuộc giữa microservice (bằng ví dụ hư cấu): tăng trưởng không đồng đều giữa vùng, cô lập miền lỗi, và lập SLO từ SLO của mọi backend [[google-2021-microservice-dependency]]. Mốc sớm nhất của Google trong wiki là Chubby (paper 2006, đọc qua tóm tắt của Adrian Colyer): thay cơ chế bầu primary tự chế bằng một dịch vụ lock dùng chung, rồi dịch vụ này thành name service chính của Google [[google-2006-chubby]]. Về AI trong vòng đời phát triển phần mềm: năm 2022 Google ghép code completion bằng Transformer với semantic engine để chặn gợi ý không compile và đo năng suất bằng thí nghiệm có đối chứng [[google-2022-ml-code-completion]]; năm 2024 đội Detection & Response dùng LLM viết nháp tóm tắt incident với người duyệt [[google-2024-genai-incident-response]]. Về vận hành, sách SRE năm 2016 kể cron phân tán dùng Paxos để không chạy lặp một job [[google-2016-distributed-cron]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2006 | 3. Quy mô lớn | Chubby (paper OSDI 2006, qua tóm tắt của Adrian Colyer): dịch vụ lock thô bằng Paxos, thành name service chính; lease + invalidation; bài học về client retry vô hạn. | [[google-2006-chubby]] |
| 2016 | 3. Quy mô lớn | Cron phân tán: ba replica với Paxos, chỉ leader khởi chạy, thà bỏ một lần còn hơn chạy hai lần. | [[google-2016-distributed-cron]] |
| 2020 | 3. Quy mô lớn | Meet 30x: incident cho rủi ro năng lực, task cỡ 4x xử lý 1,8 lần request, HD→SD làm lối thoát, hơn 100 triệu người/ngày. | [[google-2020-meet-30x]] |
| 2021 | 4. Điều chỉnh | Bài InfoQ của một SRE Google: tăng trưởng không đồng đều, cô lập miền lỗi, lập SLO từ SLO các backend. | [[google-2021-microservice-dependency]] |
| 2022 | 3. Quy mô lớn | Code completion lai: Transformer khoảng 0,5 tỷ tham số cho tám ngôn ngữ chạy song song với semantic engine, SE kiểm ngữ nghĩa và re-rank trong budget dưới 100 ms; coding iteration time giảm 6% trên hơn 10.000 developer (bài 7/2022). | [[google-2022-ml-code-completion]] |
| 2024 | 3. Quy mô lớn | LLM viết nháp tóm tắt incident security/privacy: input gắn tag theo template, không log, người luôn duyệt, input dưới 200 token thì không gọi LLM; thời gian viết nháp giảm 51% (bài 4/2024). | [[google-2024-genai-incident-response]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[coding-agent-trong-engineering]]
- [[consensus-va-consistency]]
- [[cron-va-scheduling]]
- [[do-tin-cay-va-multi-region]]
- [[failover-va-replica]]
- [[hot-partition-va-thundering-herd]]
- [[idempotency-va-dedup]]
- [[load-shedding-va-backpressure]]
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
- [[su-co-va-postmortem]]
- [[xu-ly-su-co-va-on-call]]
