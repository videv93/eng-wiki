---
type: "company"
name: "Monzo"
years: "2020–2024"
sources: 6
---
# Monzo

## Mạch tiến hoá
Ngân hàng số với hơn 2.100 microservice và hơn 100 deploy/ngày; rollback tự động bằng Argo Rollouts trở thành mặc định cho mọi service [[monzo-2022-argo-rollouts]]. Để chống "stampeding herd" khi hàng triệu người mở app cùng lúc, edge proxy cắt tải có điều kiện dựa trên ETag và nguyên nhân request: gần 50% GET bỏ được với độ chính xác khoảng 90% [[monzo-2023-giam-tai-khi-spike]]. Messaging chuyển từ NSQ (không bền) sang Kafka; một client library biến Kafka thành queue bằng cách bỏ thứ tự, có dead letter và xử lý song song trong partition (2024) [[monzo-2024-queue-tren-kafka]]. Năm 2020, nền tảng tự lo kích thước service bằng VPA và HPA với ba chế độ [[monzo-2020-autoscaling]]. Cách tổ chức cũng đi theo kiến trúc nhiều service: từ đầu 2021 mỗi team tự trực cho service của mình trên nền tảng alert chung [[monzo-2022-scaling-on-call]], và năm 2022 Monzo (148 → 232 engineer) deploy hơn 100 lần mỗi ngày, kiểm soát rủi ro bằng guardrail thay vì người phê duyệt [[monzo-2022-deploy-100-lan-ngay]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020 | 3. Quy mô lớn | Autoscaling: ba chế độ ghép VPA/HPA trong công cụ nền tảng; rate limit eviction, PDB. | [[monzo-2020-autoscaling]] |
| 2021 | 3. Quy mô lớn | On-call 3.0: bỏ tầng trực primary chung, alert định tuyến thẳng tới team sở hữu, thêm technical incident manager. | [[monzo-2022-scaling-on-call]] |
| 2022 | 3. Quy mô lớn | Argo Rollouts + rollback tự động theo metric Prometheus cho hơn 2.000 service, migrate bằng migrator service. | [[monzo-2022-argo-rollouts]] |
| 2022 | 3. Quy mô lớn | Hơn 100 deploy/ngày, hơn 2.000 service: một review là deploy, guardrail tự động, service tier. | [[monzo-2022-deploy-100-lan-ngay]] |
| 2023 | 3. Quy mô lớn | Load shedding ở edge: ETag mang thời điểm tính + header nguyên nhân request; trả 304 khi quá tải. | [[monzo-2023-giam-tai-khi-spike]] |
| 2024 | 3. Quy mô lớn | Queue trên Kafka: client library cho 400+ service, dead letter + retry theo consumer group, song song trong partition. | [[monzo-2024-queue-tren-kafka]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[deploy-va-release-an-toan]]
- [[event-driven-va-message-queue]]
- [[hot-partition-va-thundering-herd]]
- [[load-shedding-va-backpressure]]
- [[migration-khong-downtime]]
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
- [[tu-dong-hoa-van-hanh]]
- [[xu-ly-su-co-va-on-call]]
