---
type: "company"
name: "Salesforce"
years: "2017–2026"
sources: 5
---
# Salesforce

## Mạch tiến hoá
Cloud Atlas là kho dữ liệu định danh toàn cầu phía sau phần lớn việc xác thực của Salesforce, mục tiêu five nines. Năm 2026 họ bỏ rate limit theo từng instance (sai khi autoscale, không thấy tổng tải của khách) và tránh rate limit tập trung (thêm điểm hỏng), chuyển sang load shedding theo queue time và quota toàn cục không cần coordinator [[salesforce-2026-load-shedding-tier-0]]. Một mốc sớm hơn nhiều: năm 2017 Salesforce đưa pipeline log trên Kafka từ khoảng 25% lên 99,99999% độ đầy đủ bằng cách đo toàn fleet và sửa từng chặng [[salesforce-2017-log-pipeline]]. Năm 2019, một team Salesforce kể cách trả lời "sản phẩm có dùng được không" khi nó ghép từ nhiều microservice [[salesforce-2019-monitoring-microservices]]. Cũng năm 2026, mảng Data 360 giảm 31% chi phí compute của Spark bằng cách thu telemetry ở gateway nộp job và chỉnh tài nguyên theo bằng chứng [[salesforce-2026-toi-uu-spark-8-trieu-job]]. Tháng 9/2026, Marketing Cloud mô tả hệ agent dựng và kiểm các đội agent khác, với ranh giới quyền và trần chi phí cho vòng tự sửa [[salesforce-2026-multi-agent-build-test]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2017 | 3. Quy mô lớn | Pipeline log mới trên Kafka: đo độ đầy đủ toàn fleet, từ khoảng 25% (12/2016) lên 99,99999% (9/2017). | [[salesforce-2017-log-pipeline]] |
| 2019 | 2. Tăng trưởng | Giám sát sản phẩm ghép từ microservice: khả dụng từ trên xuống, synthetic transaction cho ETL, outbound/inbound monitoring, cardinality cao để trong log. | [[salesforce-2019-monitoring-microservices]] |
| 2026 | 3. Quy mô lớn | Load shedding theo queue time, ưu tiên đăng nhập; quota toàn cục chia sẻ giữa server, chống noisy neighbor. | [[salesforce-2026-load-shedding-tier-0]] |
| 2026 | 3. Quy mô lớn | Data 360: khoảng 8 triệu lần chạy Spark/ngày; telemetry qua gateway DPC, right-size theo bằng chứng (executor 0 task); chi phí compute tuần −31%. | [[salesforce-2026-toi-uu-spark-8-trieu-job]] |
| 2026 | 3. Quy mô lớn | Agent Designer (Marketing Cloud): orchestrator + 7 agent dựng và kiểm đội agent; verifier PASS/WARN/FAIL, tự sửa tối đa 2 lần và 3 USD (bài 9/2026). | [[salesforce-2026-multi-agent-build-test]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[coding-agent-trong-engineering]]
- [[event-driven-va-message-queue]]
- [[hot-partition-va-thundering-herd]]
- [[load-shedding-va-backpressure]]
- [[monolith-va-microservices]]
- [[observability-va-monitoring]]
- [[pipeline-du-lieu-va-analytics]]
- [[tracing-phan-tan]]
