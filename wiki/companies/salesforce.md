---
type: "company"
name: "Salesforce"
years: "2017–2026"
sources: 9
---
# Salesforce

## Mạch tiến hoá
Cloud Atlas là kho dữ liệu định danh toàn cầu phía sau phần lớn việc xác thực của Salesforce, mục tiêu five nines. Năm 2026 họ bỏ rate limit theo từng instance (sai khi autoscale, không thấy tổng tải của khách) và tránh rate limit tập trung (thêm điểm hỏng), chuyển sang load shedding theo queue time và quota toàn cục không cần coordinator [[salesforce-2026-load-shedding-tier-0]]. Một mốc sớm hơn nhiều: năm 2017 Salesforce đưa pipeline log trên Kafka từ khoảng 25% lên 99,99999% độ đầy đủ bằng cách đo toàn fleet và sửa từng chặng [[salesforce-2017-log-pipeline]]. Năm 2019, một team Salesforce kể cách trả lời "sản phẩm có dùng được không" khi nó ghép từ nhiều microservice [[salesforce-2019-monitoring-microservices]]. Cũng năm 2026, mảng Data 360 giảm 31% chi phí compute của Spark bằng cách thu telemetry ở gateway nộp job và chỉnh tài nguyên theo bằng chứng [[salesforce-2026-toi-uu-spark-8-trieu-job]]. Tháng 9/2026, Marketing Cloud mô tả hệ agent dựng và kiểm các đội agent khác, với ranh giới quyền và trần chi phí cho vòng tự sửa [[salesforce-2026-multi-agent-build-test]]. Cũng tháng 9/2026, ba bài về sản phẩm AI và client: cá nhân hoá trên bốn stack mobile mà không cần phát hành app [[salesforce-2026-ca-nhan-hoa-mobile-realtime]], giám sát agent bằng metric khả dụng đầu–cuối vì metric thành phần vẫn xanh khi agent không trả lời [[salesforce-2026-agent-observability]], và giữ định tuyến, định danh, quyền đọc dữ liệu ngoài tay LLM khi sinh prompt template [[salesforce-2026-prompt-template-tat-dinh]]. Năm 2021 Commerce Cloud có hệ tồn kho dựng bằng event sourcing để không bán quá số lượng mà không cần lock dòng [[salesforce-2021-inventory-event-sourcing]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2017 | 3. Quy mô lớn | Pipeline log mới trên Kafka: đo độ đầy đủ toàn fleet, từ khoảng 25% (12/2016) lên 99,99999% (9/2017). | [[salesforce-2017-log-pipeline]] |
| 2019 | 2. Tăng trưởng | Giám sát sản phẩm ghép từ microservice: khả dụng từ trên xuống, synthetic transaction cho ETL, outbound/inbound monitoring, cardinality cao để trong log. | [[salesforce-2019-monitoring-microservices]] |
| 2021 | 3. Quy mô lớn | Inventory multi-tenant cho Commerce Cloud bằng event sourcing: unique constraint trên sequence number thay cho row lock, hiển thị được cũ 60 giây. | [[salesforce-2021-inventory-event-sourcing]] |
| 2026 | 3. Quy mô lớn | Load shedding theo queue time, ưu tiên đăng nhập; quota toàn cục chia sẻ giữa server, chống noisy neighbor. | [[salesforce-2026-load-shedding-tier-0]] |
| 2026 | 3. Quy mô lớn | Data 360: khoảng 8 triệu lần chạy Spark/ngày; telemetry qua gateway DPC, right-size theo bằng chứng (executor 0 task); chi phí compute tuần −31%. | [[salesforce-2026-toi-uu-spark-8-trieu-job]] |
| 2026 | 3. Quy mô lớn | Agent Designer (Marketing Cloud): orchestrator + 7 agent dựng và kiểm đội agent; verifier PASS/WARN/FAIL, tự sửa tối đa 2 lần và 3 USD (bài 9/2026). | [[salesforce-2026-multi-agent-build-test]] |
| 2026 | 3. Quy mô lớn | Cá nhân hoá mobile real-time trên iOS/Android/React Native/Flutter: content zone gắn một lần, cấu hình qua CDN, định danh ở server (bài 9/2026). | [[salesforce-2026-ca-nhan-hoa-mobile-realtime]] |
| 2026 | 3. Quy mô lớn | Agentforce Health Monitoring: metric khả dụng đầu–cuối cho agent hỏng âm thầm, ghép telemetry từ 5–6 chỗ, alert từ khoảng 20 phút xuống vài phút (bài 9/2026). | [[salesforce-2026-agent-observability]] |
| 2026 | 3. Quy mô lớn | Assistive Authoring: LLM sinh prompt template trong ranh giới deterministic (router + guard, server gắn ID, grounding theo quyền làm allowlist, output chỉ là nháp) (bài 9/2026). | [[salesforce-2026-prompt-template-tat-dinh]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[coding-agent-trong-engineering]]
- [[event-driven-va-message-queue]]
- [[event-sourcing-va-cqrs]]
- [[hot-partition-va-thundering-herd]]
- [[kien-truc-frontend]]
- [[load-shedding-va-backpressure]]
- [[monolith-va-microservices]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[observability-va-monitoring]]
- [[order-inventory-va-reservation]]
- [[pipeline-du-lieu-va-analytics]]
- [[tracing-phan-tan]]
- [[xac-thuc-va-phan-quyen]]
- [[xu-ly-su-co-va-on-call]]
