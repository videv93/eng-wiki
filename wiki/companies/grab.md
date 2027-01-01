---
type: "company"
name: "Grab"
years: "2016–2026"
sources: 36
---
# Grab

## Mạch tiến hoá
Dùng AWS từ ngày đầu (MyTeksi 2012: Rails trên EC2 + RDS MySQL) và theo Grab chỉ cần dưới 10 kỹ sư vận hành nhờ managed service [[grab-2017-aws]]. Năm 2016 họ chuyển API hành khách từ Rails sang Go theo từng endpoint bằng shadow traffic, một phần vì muốn một codebase Go chung [[grab-2016-rails-sang-go]]. Khi số service Go tăng, họ xây Grab-Kit để mọi service có chung contract, middleware, dashboard [[grab-2018-grab-kit]]. Đến 2022 tầng đơn hàng tách OLTP (DynamoDB) khỏi OLAP (MySQL) qua Kafka [[grab-2022-orders-oltp-olap]]. Về độ tin cậy, Grab dùng bulkhead theo từng thao tác và fallback có sẵn trong Grab-Kit [[grab-2019-bulkhead-fallback]]. Các bài gần đây: chuyển stream không mất dữ liệu bằng mốc thời gian trong code chung [[grab-2024-migrate-streaming]], và viết lại một service Go bằng Rust vì chi phí chứ không vì latency [[grab-2025-counter-service-rust]]. Ở data layer phân tích, năm 2026 Grab chuyển data lake từ Hive Parquet sang Apache Iceberg từng bảng, với một catalog chuyển hướng để truy vấn không vỡ khi bảng đổi định dạng [[grab-2026-data-lake-iceberg]]. Ở search, nửa cuối 2021 Grab làm lại kiến trúc từ khớp văn bản sang nhiều tầng recall và xếp hạng, với framework của nền tảng và plugin của các team [[grab-2022-search-revamp]]. Cũng năm 2026, Grab biến chất lượng dữ liệu trong data mesh thành quy trình incident tự động dựa trên hợp đồng dữ liệu [[grab-2026-data-mesh-dpi]]. Hai phần đầu của series data mesh kể phần tổ chức (chủ sở hữu, chứng nhận, chỉ số chung) [[grab-2025-data-mesh-signals-marketplace]] và các công cụ tính chứng nhận theo event [[grab-2026-data-mesh-certification]]. Trước đó (bài 2019), họ dựng cluster ELK cho log cỡ PB và phát hiện phí traffic giữa AZ chiếm khoảng 30% chi phí cluster [[grab-2019-logging-stack]]. Năm 2022, đội nền tảng ML thay cấu hình CI sinh sẵn 1.800 dòng bằng child pipeline sinh lúc chạy từ diff [[grab-2022-giam-ci-yaml]]. CI của app iOS được làm ổn định lại năm 2022 bằng cách quan sát CPU, network và tài nguyên trong UITest [[grab-2023-ios-ci-observability]]. Năm 2025–2026 Grab dùng AI cho debug build (R8) [[grab-2026-r8-debug-bang-ai]] và cho việc support của đội data warehouse bằng multi-agent [[grab-2026-agent-giam-firefighting]]. Năm 2020 fare được tách khỏi bảng booking thành service event sourcing để có audit trail và để team tự thêm loại phí [[grab-2020-fare-storage-event-sourcing]]. Về config, năm 2018 Grab thay kho toggle trên Redis bằng SDK quyết định tại chỗ [[grab-2018-feature-toggle-sdk]], tới 2024 lại phải chia nhỏ config vì mỗi service giữ cả bản hơn 100 MB [[grab-2024-giam-ram-sdk-config]]. Cuối 2020, Pharos tìm tài xế theo đồ thị đường thay vì đường chim bay [[grab-2020-pharos]]. Về đếm, năm 2025 Grab cộng lượt dùng chiến dịch trong RAM thay vì đổi database [[grab-2025-counter-trong-ram]], năm 2026 Counter Service chống gian lận chuyển sang Aerospike với schema mới [[grab-2026-counter-storage]]. Kafka trên EKS đổi đĩa local sang EBS để thay node không cần người [[grab-2023-kafka-on-kubernetes]]. Năm 2025, Grab thay HPA của Flink bằng dự báo, vì chính việc scale làm tải tăng [[grab-2025-flink-autoscale-du-doan]]. Năm 2021, Archivist lưu vết các quyết định chống gian lận để giải thích lại được [[grab-2021-archivist]]. Tới 2024, platform phục vụ model Catwalk đã qua năm giai đoạn, từ 8 model lên khoảng 1.400 [[grab-2024-catwalk-tien-hoa]]. Năm 2025, Catwalk đổi sang Triton mà phần lớn người dùng không phải làm gì [[grab-2025-catwalk-triton]]. Năm 2017, Grab phát hiện replica Redis trả cả key đã hết hạn [[grab-2017-redis-key-het-han-tren-replica]]. Năm 2024, hệ hội viên GrabUnlimited rời SQS, cron và Redis lock sang Temporal, incident đang mở giảm 80% [[grab-2024-membership-temporal]]. Năm 2024, Grab đưa dữ liệu vào lake trong vài phút bằng Flink và Hudi, hai năm trước khi lấy Iceberg làm mặc định [[grab-2024-hudi-near-real-time]]. Năm 2019, Grab tự viết TalariaDB để query được dữ liệu của giờ vừa qua [[grab-2019-presto-talariadb]]. Năm 2025, dashboard cho đối tác chạy trên Pinot với star-tree index [[grab-2025-pinot-partner-gateway]]. Năm 2017, Grab lần lỗi 5xx của ELB tới cách Go chọn IP, và bản sửa được đưa vào Go [[grab-2017-dns-go-cgo]]. Năm 2018, một database phụ failover làm đứng cả app Rails vì timeout mặc định [[grab-2018-database-timeout-rails]]; năm 2019 Grab viết ra cách đặt timeout cho cả chuỗi service [[grab-2019-context-deadline]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2012 | 1. Khởi đầu | Rails trên EC2 + RDS MySQL; dùng AWS từ đầu. | [[grab-2017-aws]] |
| 2016 | 2. Tăng trưởng | Chuyển 30+ endpoint từ Rails sang Go: shadow test so sánh tự động, tăng dần theo RPS, rồi đổi DNS. | [[grab-2016-rails-sang-go]] |
| 2017 | 2. Tăng trưởng | Monolith → microservices; analytics MySQL → Redshift → data lake S3/EMR/Presto. | [[grab-2017-aws]] |
| 2017 | 3. Quy mô lớn | Phát hành Grab-Kit (11/2017): sinh code từ .proto, middleware chuẩn, dashboard tự sinh. | [[grab-2018-grab-kit]] |
| 2017 | 2. Tăng trưởng | Dữ liệu cũ tới 60 phút vì replica Redis 2.x vẫn trả key đã hết hạn. | [[grab-2017-redis-key-het-han-tren-replica]] |
| 2017 | 2. Tăng trưởng | Lệch tải ELB vì Go sắp lại danh sách IP; bản sửa vào Go 1.8.1. | [[grab-2017-dns-go-cgo]] |
| 2018 | 3. Quy mô lớn | Logging ELK tự vận hành: 25 TB/ngày, hơn 400 node; field data cache, segment memory, analyzer; ghim index theo zone vì phí giữa AZ khoảng 30%. | [[grab-2019-logging-stack]] |
| 2018 | 2. Tăng trưởng | SDK toggle và A/B test: kéo config từ S3, quyết định trong process, thay library đọc Redis dùng chung. | [[grab-2018-feature-toggle-sdk]] |
| 2018 | 2. Tăng trưởng | App Rails đứng vì timeout mặc định của MySQL client. | [[grab-2018-database-timeout-rails]] |
| 2019 | 3. Quy mô lớn | Bulkhead (MaxConcurrentRequests theo circuit), load balancing phía client CSDP, fallback, backup service. | [[grab-2019-bulkhead-fallback]] |
| 2019 | 2. Tăng trưởng | TalariaDB: kho riêng cho một giờ gần nhất, query chung với S3 qua Presto. | [[grab-2019-presto-talariadb]] |
| 2019 | 3. Quy mô lớn | Công thức đặt timeout cho cả chuỗi service, truyền deadline bằng `context`. | [[grab-2019-context-deadline]] |
| 2020 | 3. Quy mô lớn | Fare Storage: tách fare khỏi booking thành chuỗi event trên DynamoDB, optimistic locking theo version, transactionID chống trùng, metadata serialize ở SDK. | [[grab-2020-fare-storage-event-sourcing]] |
| 2020 | 4. Điều chỉnh | Pharos: tìm tài xế gần nhất theo đồ thị đường trong RAM; p99 10 ms ghi, 50 ms tìm. | [[grab-2020-pharos]] |
| 2021 | 3. Quy mô lớn | Làm lại search Deliveries: boosting → multi-recall → ranking, trộn vertical trong search, framework + plugin (bài đăng 5/2022). | [[grab-2022-search-revamp]] |
| 2021 | 2. Tăng trưởng | Archivist: service chung lưu từng quyết định của rule engine và model ML. | [[grab-2021-archivist]] |
| 2022 | 3. Quy mô lớn | Tách OLTP (DynamoDB, giữ 3 tháng) và OLAP (MySQL RDS, giữ 6 tháng) qua Kafka. | [[grab-2022-orders-oltp-olap]] |
| 2022 | 2. Tăng trưởng | GitLab CI của repo pipeline ML: file 1.800 dòng sinh sẵn → dynamic child pipeline sinh từ git diff, giữ 50 dòng. | [[grab-2022-giam-ci-yaml]] |
| 2022 | 3. Quy mô lớn | CI iOS: gắn công cụ quan sát vào UITest sau khi nâng Xcode 13.1; CPU −50%, mock trình duyệt −20% thời gian CI (bài 2023). | [[grab-2023-ios-ci-observability]] |
| 2023 | 4. Điều chỉnh | Kafka trên Kubernetes tự hồi: drain êm, tự cập nhật load balancer, đổi NVMe sang EBS. | [[grab-2023-kafka-on-kubernetes]] |
| 2024 | 3. Quy mô lớn | Tách đọc/ghi một service; chuyển 16 Kafka stream bằng mốc thời gian trong code chung, không mất/trùng dữ liệu, 3 tuần. | [[grab-2024-migrate-streaming]] |
| 2024→2025 | 3. Quy mô lớn | Data mesh phần 1 (Signals Marketplace, từ 2024): chủ theo domain, hợp đồng, chứng nhận; 75% query vào bảng chứng nhận, bảng P80 giảm hơn 58%. | [[grab-2025-data-mesh-signals-marketplace]] |
| 2024 | 4. Điều chỉnh | SDK config chia theo service, có changelog để chỉ tải phần đổi; benchmark giảm RAM tới 70%. | [[grab-2024-giam-ram-sdk-config]] |
| 2024 | 4. Điều chỉnh | Catwalk: admin deploy hộ → tự phục vụ → CRD → orchestrator viết bằng code; khoảng 1.400 model. | [[grab-2024-catwalk-tien-hoa]] |
| 2024 | 3. Quy mô lớn | Gói hội viên GrabUnlimited chuyển từ SQS và cron sang Temporal. | [[grab-2024-membership-temporal]] |
| 2024 | 3. Quy mô lớn | Flink ghi vào Hudi; mỗi loại nguồn một cấu hình. | [[grab-2024-hudi-near-real-time]] |
| 2025 | 4. Điều chỉnh | Viết lại Counter Service từ Go sang Rust: 20 → 4,5 core cho cùng QPS, p99 tương đương. | [[grab-2025-counter-service-rust]] |
| 2025 | 3. Quy mô lớn | Bật R8 optimization cho app Android hơn 9 triệu dòng sau sáu năm thử: MCP tool decompile và deobfuscate, AI mở nhiều MR song song cho các hướng sửa, sửa theo pattern, validate từ E2E tới GEA; ANR giảm khoảng 25% (bài 3/2026). | [[grab-2026-r8-debug-bang-ai]] |
| 2025 | 2. Tăng trưởng | Đếm lượt dùng chiến dịch trong RAM rồi ghi gộp; CPU database chính từ 35% còn 18%. | [[grab-2025-counter-trong-ram]] |
| 2025 | 4. Điều chỉnh | Autoscale Flink bằng dự báo thay HPA; chi phí cloud giảm hơn 35%. | [[grab-2025-flink-autoscale-du-doan]] |
| 2025 | 4. Điều chỉnh | Thay inference engine bằng Triton sau proxy giữ API cũ; hơn 50% deployment trong 10 ngày. | [[grab-2025-catwalk-triton]] |
| 2025 | 3. Quy mô lớn | Pinot cho dashboard của đối tác; star-tree đưa query từ 43 giây xuống 0,2 giây. | [[grab-2025-pinot-partner-gateway]] |
| 2026 | 4. Điều chỉnh | Data lake từ Hive Parquet sang Apache Iceberg từng bảng; UnifiedSparkCatalog chuyển hướng theo định dạng; S3 API giảm tới 95% ở một bảng (theo Grab). | [[grab-2026-data-lake-iceberg]] |
| 2026 | 3. Quy mô lớn | Data mesh phần 3: hợp đồng dữ liệu, incident dữ liệu (DPI) tự mở, tự giao chủ, tự sửa; 86,9% DPI tự giải quyết. | [[grab-2026-data-mesh-dpi]] |
| 2026 | 3. Quy mô lớn | Data mesh phần 2: catalog Hubble tính chứng nhận từ event metadata, Genchi chạy test khi pipeline xong, registry hợp đồng giữ tham chiếu. | [[grab-2026-data-mesh-certification]] |
| 2026 | 3. Quy mô lớn | Đội data warehouse giao câu hỏi lặp lại cho multi-agent trên LangGraph (classifier, data, code search, on-call, summarizer) với guardrail SQL; câu trả lời đăng ngay kèm nhãn chưa review (bài 3/2026). | [[grab-2026-agent-giam-firefighting]] |
| 2026 | 3. Quy mô lớn | Counter Service chuyển sang Aerospike với schema một record mỗi counter; p99 đọc giảm khoảng 50%. | [[grab-2026-counter-storage]] |

## Concept liên quan
- [[batching-va-round-trip]]
- [[cache-va-invalidation]]
- [[cdc-va-lakehouse]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[ci-va-build-quy-mo-lon]]
- [[coding-agent-trong-engineering]]
- [[connection-pooling-va-database-proxy]]
- [[counter-va-aggregation-gan-dung]]
- [[cron-va-scheduling]]
- [[data-quality-va-catalog]]
- [[deploy-va-release-an-toan]]
- [[dns-va-network]]
- [[do-tin-cay-va-multi-region]]
- [[doi-ngon-ngu-va-runtime]]
- [[event-driven-va-message-queue]]
- [[event-sourcing-va-cqrs]]
- [[failover-va-replica]]
- [[feature-flag-va-dynamic-config]]
- [[geospatial]]
- [[giao-dich-phan-tan]]
- [[ha-tang-tim-kiem]]
- [[he-thong-do-tre-thap]]
- [[hot-partition-va-thundering-herd]]
- [[idempotency-va-dedup]]
- [[job-queue-va-workflow]]
- [[kien-truc-frontend]]
- [[load-shedding-va-backpressure]]
- [[migration-khong-downtime]]
- [[mo-hinh-hoa-du-lieu]]
- [[monolith-va-microservices]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-ml]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[olap-va-query-engine]]
- [[order-inventory-va-reservation]]
- [[pipeline-du-lieu-va-analytics]]
- [[query-planner-va-hieu-nang-truy-van]]
- [[rpc-va-schema-evolution]]
- [[service-mesh-va-load-balancing]]
- [[stream-processing]]
- [[su-co-va-postmortem]]
- [[thu-nghiem-ab-va-experimentation]]
- [[time-series-storage]]
- [[timeout-va-tail-latency]]
- [[tracing-phan-tan]]
- [[tu-dong-hoa-van-hanh]]
- [[xu-ly-su-co-va-on-call]]
