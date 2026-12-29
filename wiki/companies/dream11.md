---
type: "company"
name: "Dream11"
years: "2019–2022"
sources: 5
---
# Dream11

## Mạch tiến hoá
Fantasy sports với hơn 100 triệu user, traffic dồn theo từng trận đấu nhanh hơn autoscaling phản ứng. Dream11 dự báo concurrency theo giờ, kiểm năng lực bằng game day, rồi scale chủ động theo bậc trước, trong và sau trận; theo bài chi phí hạ tầng giảm một nửa [[dream11-2021-scale-in-scale-out]]. Trên cùng nền tảng dự đoán concurrency, OneClick (2022) tự động hoá deploy blue-green chuyển traffic dần, lấy infrastructure lock để không va với Scaler, và hạ stack cũ về 0 để tiết kiệm [[dream11-2022-oneclick-blue-green]]. Hai bài khác lấp hai phía: năm 2019 là pipeline CDC từ Aurora sang Elasticsearch để alert theo chỉ số kinh doanh gần thời gian thực [[dream11-2019-realtime-analytics-alerting]]; năm 2021 là tối ưu tầng GraphQL đứng trước mọi microservice, từ service đắt nhất xuống ngang các service khác [[dream11-2021-graphql-at-scale]]. Công cụ đứng sau các game day là Torque, framework test tải dạng code dựng cho IPL 2020 [[dream11-2021-torque-performance-testing]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 2. Tăng trưởng | Analytics và alert thời gian thực: CDC từ Aurora (Debezium, JDBC) → Kafka → KSQL → Elasticsearch → ElastAlert; khoảng 40.000 sự kiện/giây. | [[dream11-2019-realtime-analytics-alerting]] |
| 2020 | 3. Quy mô lớn | Torque: framework performance test bằng Gatling, chạy qua Jenkins, tự chia dữ liệu cho các generator; 50+ service ở 5 lần tải (bài 2021). | [[dream11-2021-torque-performance-testing]] |
| 2021 | 3. Quy mô lớn | Scale theo dự báo (XGBoost) và bậc sự kiện thay cho autoscaling; 5,5 triệu user đồng thời. | [[dream11-2021-scale-in-scale-out]] |
| 2021 | 3. Quy mô lớn | Tối ưu tầng GraphQL (từ 2017) trước IPL 2021: GC, Fastify, cache parse/validate, bớt LB; ít hơn 80% instance, chi phí ngày giảm 60% (theo Dream11). | [[dream11-2021-graphql-at-scale]] |
| 2022 | 3. Quy mô lớn | OneClick: blue-green chuyển dần qua Route53 weighted, làm ấm LB, khoá giữa các automation, hạ blue về 0. | [[dream11-2022-oneclick-blue-green]] |

## Concept liên quan
- [[api-design-va-graphql]]
- [[api-gateway-va-bff]]
- [[chi-phi-ha-tang]]
- [[deploy-va-release-an-toan]]
- [[event-driven-va-message-queue]]
- [[hot-partition-va-thundering-herd]]
- [[kiem-thu-do-tin-cay]]
- [[load-test-va-capacity]]
- [[monolith-va-microservices]]
- [[observability-va-monitoring]]
- [[stream-processing]]
- [[tu-dong-hoa-van-hanh]]
