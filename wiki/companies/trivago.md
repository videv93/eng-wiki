---
type: "company"
name: "trivago"
years: "2018–2026"
sources: 9
---
# trivago

## Mạch tiến hoá
Service PSE-kafka đẩy giá khách sạn sang dịch vụ Ads bị consumer lag kéo dài (19 incident P1) dù CPU chỉ 10%. Năm 2026 một đợt điều tra tìm ra ba bottleneck cùng lúc (consumer tự viết từ 2019, độ trễ cố ý trong RAM, pool gRPC nhỏ); sửa cả ba thì pod từ 60 xuống 6 [[trivago-2026-kafka-consumer-chi-phi]]. Cũng năm 2026, các sink Kafka nuôi materialized view được scale về 0 theo consumer lag bằng KEDA [[trivago-2026-keda-kafka-sinks]]. Một ví dụ nhỏ hơn từ 2018: công cụ monitoring CDN viết bằng PHP được tách thành các exporter Go cho Prometheus [[trivago-2018-tach-monitoring-monolith]]. Năm 2021 trivago công bố một postmortem blameless: xoá nhầm security group trong một thao tác tay lặp lại khiến sync SCIM gỡ toàn bộ nhân viên khỏi GitHub organization [[trivago-2021-postmortem-xoa-user-github]]. Bài 2024 kể ba lần dời hạ tầng ảnh (2018 sang AWS, rồi GCP hai lần) và vì sao lần cuối phải thiết kế lại thay vì dời tiếp [[trivago-2024-image-migration-gcp]]. Năm 2023, kết quả test e2e được đưa vào pipeline log sẵn có để phân biệt lỗi của một PR với lỗi chung [[trivago-2023-bao-cao-test-automation]]. Năm 2021, pipeline gallery ảnh được thiết kế lại khi chuyển sang GCP, chỉ stream phần đổi bằng so snapshot [[trivago-2021-image-gallery-pipeline]]. Từ cuối 2020 tới 2021, trivago bỏ shard theo locale để region nào cũng thay nhau được, rồi diễn tập mất region [[trivago-2022-failover-region]]. Từ 2020 tới 2026, một gateway GraphQL gom hơn 15 nguồn nội bộ cho công cụ quản trị [[trivago-2026-graphql-gateway-noi-bo]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2018 | 2. Tăng trưởng | Tách ứng dụng PHP kéo metric CDN thành các exporter Go cho Prometheus (đề tài luận văn). | [[trivago-2018-tach-monitoring-monolith]] |
| 2018→2024 | 4. Điều chỉnh | Hạ tầng ảnh: data center → AWS (2018) → một phần GCP, rồi thiết kế lại trên GCP (2022–2024); đổi ảnh chính từ khoảng một ngày xuống vài giây. | [[trivago-2024-image-migration-gcp]] |
| 2019 | 2. Tăng trưởng | Thêm consume Kafka cho PSE-kafka bằng consumer reactive tự viết (reactor-kafka chưa ổn định). | [[trivago-2026-kafka-consumer-chi-phi]] |
| 2020→2022 | 3. Quy mô lớn | Định tuyến toàn cầu thay cho shard theo locale; diễn tập mất region từ hè 2021. | [[trivago-2022-failover-region]] |
| 2021 | 4. Điều chỉnh | Postmortem: xoá nhầm security group Azure AD, sync SCIM gỡ toàn bộ nhân viên khỏi GitHub org trong 1 giờ 19 phút. | [[trivago-2021-postmortem-xoa-user-github]] |
| 2021 | 3. Quy mô lớn | Pipeline gallery ảnh AWS → GCP: Dataflow điều phối bằng Cloud Function, CDC bằng so snapshot, kiểm bất biến trước khi stream. | [[trivago-2021-image-gallery-pipeline]] |
| 2023 | 3. Quy mô lớn | Kết quả test e2e qua Kafka → ELK, report lưu GCS, Grafana báo khi một kịch bản hỏng trên nhiều nhánh. | [[trivago-2023-bao-cao-test-automation]] |
| 2026 | 4. Điều chỉnh | Sửa lag: reactor-kafka, bỏ delay 75 giây, nới pool gRPC; 60 → 6 pod, khởi động 60 → 10 giây. | [[trivago-2026-kafka-consumer-chi-phi]] |
| 2026 | 4. Điều chỉnh | KEDA scale sink Kafka về 0 theo consumer lag: 50 → 1–2 replica-giờ/region/ngày. | [[trivago-2026-keda-kafka-sinks]] |
| 2026 | 4. Điều chỉnh | Gateway GraphQL nội bộ sau sáu năm, hơn 15 nguồn. | [[trivago-2026-graphql-gateway-noi-bo]] |

## Concept liên quan
- [[api-design-va-graphql]]
- [[api-gateway-va-bff]]
- [[audit-log-va-compliance]]
- [[chi-phi-ha-tang]]
- [[ci-va-build-quy-mo-lon]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[load-shedding-va-backpressure]]
- [[load-test-va-capacity]]
- [[migration-khong-downtime]]
- [[monolith-va-microservices]]
- [[observability-va-monitoring]]
- [[pipeline-du-lieu-va-analytics]]
- [[su-co-va-postmortem]]
- [[tu-dong-hoa-van-hanh]]
