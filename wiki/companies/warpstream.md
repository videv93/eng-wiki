---
type: "company"
name: "WarpStream"
years: "2023–2026"
sources: 11
---
# WarpStream

## Mạch tiến hoá
Kafka "diskless" trên object storage. Năm 2025 ra mắt cluster đa region: agent ghi quorum 3 bucket ở 3 region, control plane trên DynamoDB Global Tables hoặc Spanner đa region với một leader được bầu; mất trọn một region mà không mất record nào (RPO=0) [[warpstream-2025-chiu-su-co-region]]. Năm 2026 WarpStream mô tả cách chuyển producer từ Kafka sang không downtime: Agent làm proxy về cluster cũ, rồi cutover từng topic trong vài giây (bài nhà cung cấp) [[warpstream-2026-orbit-kafka-migration]]. Cũng năm 2026, WarpStream bỏ bước commit ở Control Plane khỏi đường ack của producer (Lightning Topics), và dùng cùng cơ chế để Agent tiếp tục nhận ghi khi Control Plane sập (Ripcord Mode) [[warpstream-2026-delayed-sequencing]]. Hai case study năm 2025 cho thấy ai dùng Kafka trên object storage và vì sao: Grafana Labs tách write path khỏi read path của Mimir và tránh phí giữa AZ [[warpstream-2025-grafana-labs-kien-truc]]; Robinhood chuyển log theo giờ giao dịch, rẻ hơn 45% [[warpstream-2025-robinhood-logging]]. Để khách chuyển sang, WarpStream migrate cả schema registry bằng vòng reconcile liên tục giữ nguyên schema ID (2025) [[warpstream-2025-schema-linking]]. Năm 2024 họ mô tả phần đo usage cho billing: gửi lại thoải mái nhờ idempotency key và gom số đo trong bộ nhớ ở Proxy [[warpstream-2024-billing-theo-usage]]. Năm 2024 họ lập luận rằng chính kiến trúc stateless cho phép BYOC mà nhà cung cấp không cần quyền vào hạ tầng của khách [[warpstream-2024-byoc-secure-by-default]]. Năm 2025, WarpStream kể cách xoá file trên object storage mà không để lại orphan file [[warpstream-2025-don-rac-object-storage]]. Năm 2024, WarpStream kể cách làm compacted topic mà không trả thêm GET cho mỗi partition [[warpstream-2024-compacted-topic-hai-luot-doc]]. Trước đó, năm 2023, idempotent producer được làm bằng cách cứ ghi batch trùng rồi bỏ lúc commit metadata [[warpstream-2023-idempotent-producer]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2023 | 2. Tăng trưởng | Idempotent producer không cần leader: metadata store bỏ batch trùng lúc commit. | [[warpstream-2023-idempotent-producer]] |
| 2024 | 2. Tăng trưởng | Billing theo usage với Orb: event time series có idempotency key, heartbeat cluster, Proxy gom byte vào/ra hai tầng trong bộ nhớ theo tenant. | [[warpstream-2024-billing-theo-usage]] |
| 2024 | 3. Quy mô lớn | (Nhà cung cấp) BYOC không cần quyền vào tài khoản khách: agent stateless chỉ cần bucket + outbound. | [[warpstream-2024-byoc-secure-by-default]] |
| 2024 | 3. Quy mô lớn | Compacted topic trên object storage: hai lượt đọc bằng hai stream, mỗi file hai GET. | [[warpstream-2024-compacted-topic-hai-luot-doc]] |
| 2025 | 3. Quy mô lớn | Multi-Region Cluster: quorum 3 bucket, control plane đa region strong consistency, leader theo latency; latency tăng 80–100 ms. | [[warpstream-2025-chiu-su-co-region]] |
| 2025 | 3. Quy mô lớn | (Bài của Grafana Labs) Mimir tách write/read path qua Kafka; Grafana Cloud chọn WarpStream để chạy đa AZ không phí giữa AZ. | [[warpstream-2025-grafana-labs-kien-truc]] |
| 2025 | 3. Quy mô lớn | (Case study Robinhood) Log từ Kafka trên EBS sang WarpStream: migration hai pha, HPA theo AZ, rẻ hơn 45%. | [[warpstream-2025-robinhood-logging]] |
| 2025 | 4. Điều chỉnh | (Nhà cung cấp) Schema Linking: reconcile liên tục schema registry nguồn sang WarpStream, giữ nguyên schema ID, control plane chỉ thấy metadata. | [[warpstream-2025-schema-linking]] |
| 2025 | 3. Quy mô lớn | Dọn file đã xoá bằng queue trong RAM kèm vòng đối chiếu cả bucket. | [[warpstream-2025-don-rac-object-storage]] |
| 2026 | 4. Điều chỉnh | Orbit Auto Migration: proxy chuyển tiếp produce về cluster Kafka cũ, cutover từng topic bằng state machine và lease. | [[warpstream-2026-orbit-kafka-migration]] |
| 2026 | 4. Điều chỉnh | Lightning Topics (ack trước khi sắp thứ tự, theo LazyLog) và Ripcord Mode (nhận produce khi Control Plane sập). | [[warpstream-2026-delayed-sequencing]] |

## Concept liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[batching-va-round-trip]]
- [[chi-phi-ha-tang]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[idempotency-va-dedup]]
- [[migration-khong-downtime]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[object-storage-va-file-system]]
- [[observability-va-monitoring]]
- [[rpc-va-schema-evolution]]
- [[storage-engine]]
- [[tach-compute-va-storage]]
- [[tu-dong-hoa-van-hanh]]
