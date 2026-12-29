---
type: "company"
name: "Monzo"
years: "2017–2026"
sources: 19
---
# Monzo

## Mạch tiến hoá
Ngân hàng số với hơn 2.100 microservice và hơn 100 deploy/ngày; rollback tự động bằng Argo Rollouts trở thành mặc định cho mọi service [[monzo-2022-argo-rollouts]]. Để chống "stampeding herd" khi hàng triệu người mở app cùng lúc, edge proxy cắt tải có điều kiện dựa trên ETag và nguyên nhân request: gần 50% GET bỏ được với độ chính xác khoảng 90% [[monzo-2023-giam-tai-khi-spike]]. Messaging chuyển từ NSQ (không bền) sang Kafka; một client library biến Kafka thành queue bằng cách bỏ thứ tự, có dead letter và xử lý song song trong partition (2024) [[monzo-2024-queue-tren-kafka]]. Năm 2020, nền tảng tự lo kích thước service bằng VPA và HPA với ba chế độ [[monzo-2020-autoscaling]]. Cách tổ chức cũng đi theo kiến trúc nhiều service: từ đầu 2021 mỗi team tự trực cho service của mình trên nền tảng alert chung [[monzo-2022-scaling-on-call]], và năm 2022 Monzo (148 → 232 engineer) deploy hơn 100 lần mỗi ngày, kiểm soát rủi ro bằng guardrail thay vì người phê duyệt [[monzo-2022-deploy-100-lan-ngay]]. Trước bước chuyển 2022, năm 2019 họ đã thêm tuyến specialist theo mảng sau tuyến primary/shadow và bắt đầu gọi thẳng team sở hữu khi alert có chủ rõ [[monzo-2019-tien-hoa-on-call]]. Ở mảng bảo mật, năm 2019 (khoảng 1.100 microservice) hai cơ chế secret được gộp về một Vault dễ dùng hơn [[monzo-2019-quan-ly-secret]], và năm 2022 detection rule chuyển từ code Go sang Sigma để analyst tự viết [[monzo-2022-security-detection-sigma]]. Từ cuối 2025 Monzo tự xây coding agent Agent Chip để kiểm soát agent thấy gì và làm gì [[monzo-2026-agent-chip]]. Ở data warehouse, Monzo đưa model incremental vào công cụ sinh code [[monzo-2024-incremental-modelling]], rồi năm 2026 chuẩn hoá cấu trúc model và interface giữa hơn 100 team mà không gom quyền sở hữu [[monzo-2026-data-mesh-data-model]]. Cho lập trình viên, năm 2024 Monzo thay Kubernetes CronJob bằng một cron service gọi thẳng endpoint [[monzo-2024-cron-service]]. Năm 2025, Monzo mô tả Stand-in, nền tảng dự phòng viết riêng để vẫn xử lý được thanh toán [[monzo-2025-stand-in-thanh-toan]]. Năm 2024 rate limit chuyển từ per-replica sang chia quota tập trung để service autoscale được [[monzo-2024-distributed-rate-limiting]], và thư viện queue có ordering theo key [[monzo-2024-kafka-ordered-consumption]]. Năm 2019, Monzo bỏ giả định network đáng tin và cấp credential Cassandra riêng cho từng pod [[monzo-2019-cassandra-zero-trust]]. Trước đó, năm 2017, Monzo cho mỗi node etcd một tên và một ổ đĩa cố định để Kubernetes tự hồi phục [[monzo-2017-etcd-tu-phuc-hoi]]. Năm 2019, mesh đổi từ Linkerd sang Envoy vì Linkerd là phần đóng góp lớn nhất vào p99 [[monzo-2019-linkerd-sang-envoy]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2017 | 2. Tăng trưởng | etcd chín node trên ba zone, thay máy mà không đổi danh sách thành viên. | [[monzo-2017-etcd-tu-phuc-hoi]] |
| 2019 | 3. Quy mô lớn | On-call hai tuyến: primary + shadow (trả £500/tuần) và specialist theo mảng (£300/tuần); alert có chủ gọi thẳng specialist; công cụ Response. | [[monzo-2019-tien-hoa-on-call]] |
| 2019 | 3. Quy mô lớn | Gộp Kubernetes secrets và Vault về một Vault cấu hình bằng Terraform; service xác thực bằng service account, engineer tự thêm secret bất biến. | [[monzo-2019-quan-ly-secret]] |
| 2019 | 3. Quy mô lớn | Vault cấp credential Cassandra ngắn hạn cho hơn 2.300 client. | [[monzo-2019-cassandra-zero-trust]] |
| 2019 | 2. Tăng trưởng | Service mesh đổi từ Linkerd 1.0 sang Envoy, bắt đầu chuyển sang sidecar. | [[monzo-2019-linkerd-sang-envoy]] |
| 2020 | 3. Quy mô lớn | Autoscaling: ba chế độ ghép VPA/HPA trong công cụ nền tảng; rate limit eviction, PDB. | [[monzo-2020-autoscaling]] |
| 2021 | 3. Quy mô lớn | On-call 3.0: bỏ tầng trực primary chung, alert định tuyến thẳng tới team sở hữu, thêm technical incident manager. | [[monzo-2022-scaling-on-call]] |
| 2022 | 3. Quy mô lớn | Argo Rollouts + rollback tự động theo metric Prometheus cho hơn 2.000 service, migrate bằng migrator service. | [[monzo-2022-argo-rollouts]] |
| 2022 | 3. Quy mô lớn | Hơn 100 deploy/ngày, hơn 2.000 service: một review là deploy, guardrail tự động, service tier. | [[monzo-2022-deploy-100-lan-ngay]] |
| 2022 | 3. Quy mô lớn | Detection rule từ hàm Go sang Sigma khi đội security tăng từ 12 lên gần 50 người; thư viện sigma-go, lint và test riêng. | [[monzo-2022-security-detection-sigma]] |
| 2023 | 3. Quy mô lớn | Load shedding ở edge: ETag mang thời điểm tính + header nguyên nhân request; trả 304 khi quá tải. | [[monzo-2023-giam-tai-khi-spike]] |
| 2024 | 3. Quy mô lớn | Queue trên Kafka: client library cho 400+ service, dead letter + retry theo consumer group, song song trong partition. | [[monzo-2024-queue-tren-kafka]] |
| 2024 | 3. Quy mô lớn | Incremental modelling với dbt cho hơn 3 tỉ event mỗi ngày: ít hơn 80% thời gian, 60% chi phí so với full refresh; full refresh định kỳ để sửa drift. | [[monzo-2024-incremental-modelling]] |
| 2024 | 3. Quy mô lớn | Cron service thay Kubernetes CronJob: khai báo bằng Go trong service, đăng ký lúc deploy, poll mỗi 60 giây. | [[monzo-2024-cron-service]] |
| 2024 | 3. Quy mô lớn | Rate limit phân tán co-operative: service chia lease capacity, client tự thực thi. | [[monzo-2024-distributed-rate-limiting]] |
| 2024 | 3. Quy mô lớn | Ordering theo partition key trong khi vẫn song song trong partition Kafka. | [[monzo-2024-kafka-ordered-consumption]] |
| 2025 | 3. Quy mô lớn | Agent Chip: coding agent tự xây (quyết định cuối 2025), chạy trong sandbox với một proxy ra ngoài, lớp workflow cho các đội tự gắn; khoảng 10% PR merge, hơn 1.800 task mỗi ngày (bài 8/2026). | [[monzo-2026-agent-chip]] |
| 2025 | 3. Quy mô lớn | Stand-in, nền tảng dự phòng, xử lý được thẻ và chuyển khoản. | [[monzo-2025-stand-in-thanh-toan]] |
| 2026 | 4. Điều chỉnh | Chuẩn hoá warehouse 12.000 model dbt của hơn 100 team: bốn lớp, interface khai báo, Modelgen sinh SQL, CI kiểm chuẩn; migrate khoảng 30%. | [[monzo-2026-data-mesh-data-model]] |

## Concept liên quan
- [[audit-log-va-compliance]]
- [[bao-mat-ha-tang-va-secret]]
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[coding-agent-trong-engineering]]
- [[consensus-va-consistency]]
- [[cron-va-scheduling]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[failover-va-replica]]
- [[hot-partition-va-thundering-herd]]
- [[job-queue-va-workflow]]
- [[key-value-store]]
- [[ledger-va-doi-soat-tien]]
- [[load-shedding-va-backpressure]]
- [[migration-khong-downtime]]
- [[mo-hinh-hoa-du-lieu]]
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
- [[pipeline-du-lieu-va-analytics]]
- [[service-mesh-va-load-balancing]]
- [[tu-dong-hoa-van-hanh]]
- [[xu-ly-su-co-va-on-call]]
