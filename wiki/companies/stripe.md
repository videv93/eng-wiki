---
type: "company"
name: "Stripe"
years: "2017–2026"
sources: 16
---
# Stripe

## Mạch tiến hoá
Khoảng 2.000 shard MongoDB với hơn 40 kiểu bố trí; năm 2026 Stripe thay tự sửa dạng plugin bằng tìm đường (BFS rồi Dijkstra) trên state machine của shard, mô phỏng bằng chính code Temporal, giảm 30% số lần gọi on-call engineer [[stripe-2026-tu-sua-fleet-database]]. Năm 2019, họ kể kỹ thuật canonical log line: mỗi request phát một dòng log gom mọi thông tin chính, dùng cho cả điều tra incident, analytics và dashboard của khách [[stripe-2019-canonical-log-lines]]. Năm 2025, analytics của Stripe Billing chuyển từ batch tính lại toàn lịch sử sang stream có state, kèm quy trình đổi định nghĩa metric mà vẫn nhất quán [[stripe-2025-realtime-analytics-billing]]. Năm 2026, CI của monorepo Ruby 50 triệu dòng chỉ chạy test từng mở file bị đổi, khoảng 5% bộ test mỗi build [[stripe-2026-selective-test-execution]], và credit trả phí được dựng như một biến thể tài khoản chỉ là logic trên nền tảng dịch chuyển tiền có sẵn [[stripe-2026-stripe-credits]]. Năm 2022, Dashboard chuyển từ Flow sang TypeScript bằng một PR duy nhất được chuẩn bị cả năm [[stripe-2022-migrate-typescript]]. Cũng năm 2026, Stripe mô tả cách kiểm service quyết định tiền bằng replay traffic lịch sử trên Spark: chạy bản cũ và bản mới trên cùng đầu vào, so kết quả [[stripe-2026-test-microservice-bang-spark-phan-1]], với điều kiện tách lõi quyết định khỏi điều phối và biến phụ thuộc thành dữ liệu [[stripe-2026-test-microservice-bang-spark-phan-2]]. Về data layer và bảo vệ API: bốn lớp rate limit và load shedding từ 2017 [[stripe-2017-rate-limiters]], và nền tảng di chuyển dữ liệu của DocDB biến tách, gộp, nâng cấp shard thành thao tác thường ngày [[stripe-2024-migrate-document-db-khong-downtime]]. Năm 2026 Stripe thay Envoy sau gần 10 năm bằng proxy service mesh tự viết bằng Go, chủ yếu vì số kết nối tăng theo core của cả fleet và nâng cấp ngày càng rủi ro [[stripe-2026-data-plane-proxy]]. Để chứng minh dòng tiền qua nhiều hệ là đúng, Stripe ghi mọi event vào Ledger bất biến và tìm account trung gian chưa về 0 [[stripe-2024-ledger]]. Về API, năm 2017 Stripe vẫn giữ mọi phiên bản từ 2011 nhờ các module chuyển đổi [[stripe-2017-api-versioning]]. Năm 2024, Stripe kể cách làm test clock, cho khách tua thời gian để thử hoá đơn [[stripe-2024-test-clock]]. Bài 2020 nhìn lại mười năm API thanh toán: khái niệm thiết kế cho thẻ không gánh nổi các cách trả khác, nên phải làm lại quanh một state machine [[stripe-2020-payment-api-10-nam]]. Năm 2019, Stripe lần ra một job Hadoop làm DNS chạm giới hạn của AWS [[stripe-2019-dns-vpc-resolver]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2017 | 2. Tăng trưởng | Bốn lớp: rate limit theo request và theo đồng thời, load shedder giữ fleet cho request quan trọng và theo mức bận worker; fail open, dark launch. | [[stripe-2017-rate-limiters]] |
| 2017 | 3. Quy mô lớn | Phiên bản API theo ngày; mỗi breaking change là một module chuyển đổi, giữ mọi bản từ 2011. | [[stripe-2017-api-versioning]] |
| 2019 | 3. Quy mô lớn | Canonical log line: một dòng mỗi request mỗi service; schema protobuf, Kafka → S3 → Redshift/Presto, nuôi Developer Dashboard. | [[stripe-2019-canonical-log-lines]] |
| 2019 | 3. Quy mô lớn | DNS lỗi mỗi giờ vì chạm giới hạn packet của VPC resolver. | [[stripe-2019-dns-vpc-resolver]] |
| 2020 | 4. Điều chỉnh | PaymentIntents và PaymentMethods thay Charges, Tokens, Sources; đưa ra ngoài mất gần hai năm. | [[stripe-2020-payment-api-10-nam]] |
| 2022 | 3. Quy mô lớn | Flow → TypeScript cho Dashboard: một PR hơn 3,7 triệu dòng, codemod + ts-expect-error, khoá monorepo ngày Chủ nhật. | [[stripe-2022-migrate-typescript]] |
| 2023 | 3. Quy mô lớn | DocDB trên MongoDB: Data Movement Platform migrate chunk không downtime (chuyển traffic dưới 2 giây), bin-pack 1,5 PB, giảm khoảng 3/4 số shard (bài 2024). | [[stripe-2024-migrate-document-db-khong-downtime]] |
| 2024 | 3. Quy mô lớn | Ledger: log bất biến 5 tỉ event mỗi ngày, bút toán kép để kiểm các hệ nguồn (account trung gian phải về 0), đo clearing, timeliness, completeness. | [[stripe-2024-ledger]] |
| 2024 | 3. Quy mô lớn | Test clock: tua thời gian của subscription theo event để thử tích hợp Billing. | [[stripe-2024-test-clock]] |
| 2025 | 3. Quy mô lớn | Analytics Billing: batch trễ 24 giờ → Flink state tăng dần + Pinot engine đa tầng; dưới 15 phút, query dưới 300 ms. | [[stripe-2025-realtime-analytics-billing]] |
| 2026 | 4. Điều chỉnh | Auto-remediation fleet MongoDB: đồ thị trạng thái + bất biến an toàn, BFS → Dijkstra, sửa một phần. | [[stripe-2026-tu-sua-fleet-database]] |
| 2026 | 3. Quy mô lớn | Selective Test Execution: ghi file mỗi test đã mở (LD_PRELOAD), index roaring bitmap; chạy trung bình 5% bộ test của monorepo Ruby 50 triệu dòng. | [[stripe-2026-selective-test-execution]] |
| 2026 | 3. Quy mô lớn | Stripe Fee Credits: financial account chỉ là logic trên nền tảng Money Movement sẵn có, OMT ba pha, chặn rò sang tiền thật ở nền tảng. | [[stripe-2026-stripe-credits]] |
| 2026 | 3. Quy mô lớn | Replay traffic lịch sử bằng Spark để kiểm service ước tính phí card network: regression, what-if luật mới, golden dataset trên PR. | [[stripe-2026-test-microservice-bang-spark-phan-1]] |
| 2026 | 3. Quy mô lớn | Harness replay: phụ thuộc thành dataset, lõi quyết định thành thư viện dùng chung, diff giải thích được; dựng lúc migrate. | [[stripe-2026-test-microservice-bang-spark-phan-2]] |
| 2026 | 4. Điều chỉnh | mesh-proxy (Go) thay Envoy: mỗi host một kết nối thay vì mỗi core, nối thẳng registry; CPU −50%, latency −50%. | [[stripe-2026-data-plane-proxy]] |

## Concept liên quan
- [[api-design-va-graphql]]
- [[api-gateway-va-bff]]
- [[ci-va-build-quy-mo-lon]]
- [[cron-va-scheduling]]
- [[deprecation-va-technical-debt]]
- [[dns-va-network]]
- [[doi-ngon-ngu-va-runtime]]
- [[dong-ho-va-thoi-gian]]
- [[event-sourcing-va-cqrs]]
- [[failover-va-replica]]
- [[giao-dich-phan-tan]]
- [[kiem-thu-do-tin-cay]]
- [[ledger-va-doi-soat-tien]]
- [[load-shedding-va-backpressure]]
- [[migration-khong-downtime]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[olap-va-query-engine]]
- [[pipeline-du-lieu-va-analytics]]
- [[quan-ly-fleet-va-migrate-code]]
- [[rpc-va-schema-evolution]]
- [[service-mesh-va-load-balancing]]
- [[sharding-va-tach-database]]
- [[stream-processing]]
- [[su-co-va-postmortem]]
- [[timeout-va-tail-latency]]
- [[tracing-phan-tan]]
- [[tu-dong-hoa-van-hanh]]
