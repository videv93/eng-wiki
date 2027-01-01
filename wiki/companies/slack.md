---
type: "company"
name: "Slack"
years: "2016–2026"
sources: 27
---
# Slack

## Mạch tiến hoá
Slack bắt đầu bằng LAMP và giữ PHP vì *môi trường* của nó (mỗi request trạng thái sạch, vòng lặp sửa–tải lại). Họ cải tiến dần bằng HHVM và Hack thay vì viết lại [[slack-2016-php]]. Data layer đi từ MySQL active-active shard theo workspace sang Vitess. Lý do: khoá shard theo workspace vỡ vì khách doanh nghiệp lớn, Slack Connect và hot spot. Họ chọn giữ MySQL thay vì sang NoSQL/NewSQL [[slack-2020-vitess]]. Theo Slack, công ty bảo thủ với công nghệ mới ở phần sống còn. Một ví dụ nhỏ hơn cùng mạch: JSON blob tuỳ chọn workspace phình lên 55 KB+ được tách sang bảng EAV bằng dual write, dual read so sánh, bật dần [[slack-2018-workspace-preferences-eav]]. Ở tầng hạ tầng, năm 2023 Slack chuyển khoảng 60.000 instance EC2 sang IMDSv2 bằng module Terraform chung, danh sách ngoại lệ co dần, chặn ở tầng tổ chức và tự khắc phục [[slack-2023-migrate-imdsv2]]. Ở data platform, lối tắt SSH vào master EMR từ khoảng 2017 lan tới hơn 700 job; năm 2024 Slack chuyển hết sang nộp job qua REST, mở đường cho Spark on Kubernetes [[slack-2026-emr-ssh-sang-rest]]. Năm 2026, khi xây lại thông báo, họ đổi nghĩa preference của hàng triệu user bằng trường mới và diễn giải lúc đọc để giữ đường rollback [[slack-2026-xay-lai-notifications]]. Ở tầng EC2, chuỗi ba bài kể đường đi từ một stack Chef cập nhật mọi nơi cùng lúc, qua shard và phiên bản hoá cookbook [[slack-2024-chef-infrastructure]], tách prod theo AZ với canary và release train [[slack-2025-chef-an-toan]], tới nền tảng EC2 bất biến Shipyard [[slack-2026-shipyard-ec2]]. Ở data platform, một dự án một năm (bài 2024) chuyển hơn 60 cluster EMR sang Spark 3 bằng cách chạy hai thế hệ song song trên cùng Hive Metastore và so khớp chính xác dữ liệu billing [[slack-2024-nang-cap-spark-3-emr-6]]. Các bài từ 2017 tới 2023 kể phần hạ tầng quanh lõi đó: Kafka đặt trước queue Redis sau một incident cạn bộ nhớ [[slack-2017-scale-job-queue]], cache ở edge thay snapshot khởi động cho team lớn [[slack-2017-flannel-edge-cache]], incident đầu năm 2021 do Transit Gateway [[slack-2021-su-co-4-1-2021]], và kiến trúc cell cho phép rút cả một AZ [[slack-2023-kien-truc-cell]]. Mô hình shard theo team phải mở rộng cho Enterprise Grid bằng shard riêng của organization [[slack-2017-migration-enterprise-grid]]; lớp websocket chuyển sang Envoy [[slack-2021-websocket-sang-envoy]]; Kafka được gom về một team và tự động hoá [[slack-2022-self-driving-kafka]]. Incident 2-22-22 cho thấy một query scatter được cache che đi có thể kéo cả hệ vào cascading failure [[slack-2022-su-co-2-22-22]]. Về bảo mật, năm 2025 Slack thêm phản ứng tự động: phát hiện hành vi bất thường theo baseline của từng tổ chức và tự cắt session của user trong vài phút [[slack-2025-anomaly-event-response]]. Năm 2024 Slack chuyển CI từ Jenkins sang GitHub Actions bằng công cụ có sẵn cộng sửa tự động, chỉ dùng LLM cho phần thay chuỗi không làm được [[slack-2024-ai-migrate-jenkins-sang-gha]]. Từ 2016, team bảo mật đã thu syscall của mọi server về một nơi bằng go-audit [[slack-2016-syscall-audit]]. Trong CI/CD, circuit breaker ở hệ điều phối chặn incident dây chuyền [[slack-2022-circuit-breaker-ci]]. Năm 2020, Slack dựng tracing với format span phẳng để ai biết SQL cũng hỏi được [[slack-2020-causal-graph-tracing]]. Tới 2023, format đó được dùng để theo dấu từng thông báo [[slack-2023-trace-thong-bao]]. Năm 2017, API công khai đổi cách phân trang sang cursor opaque để lấy hết được các danh sách hàng trăm nghìn bản ghi [[slack-2017-api-pagination]]. Năm 2021, Slack dựng data lineage tới mức cột từ chính câu SQL đã chạy [[slack-2021-data-lineage]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| (đầu, năm không nêu) | 1. Khởi đầu | LAMP; MySQL shard theo workspace, mỗi shard 2 host active-active ở 2 data center. | [[slack-2020-vitess]] |
| 2016 | 2. Tăng trưởng | Web chuyển sang HHVM (latency giảm), bắt đầu chuyển sang Hack (gradual typing). | [[slack-2016-php]] |
| 2016 | 2. Tăng trưởng | Incident Redis đầy bộ nhớ làm kẹt job queue → đặt Kafka (Kafkagate, JQRelay) trước Redis, dual write và shadow run; 1,4 tỉ job/ngày (bài 2017). | [[slack-2017-scale-job-queue]] |
| 2016 | 2. Tăng trưởng | Enterprise Grid: organization có shard riêng ngoài mô hình shard theo team; migrate từng khách bằng handler idempotent trên job queue riêng, tốc độ do rate limiter (bài 2017). | [[slack-2017-migration-enterprise-grid]] |
| 2016 | 3. Quy mô lớn | go-audit thu syscall của khoảng 5.500 instance về một nơi để phát hiện xâm nhập. | [[slack-2016-syscall-audit]] |
| 2017 | 3. Quy mô lớn | Bắt đầu chuyển sang Vitess, prototype trên một tính năng nhỏ (RSS) với dual write + dual read có diff. | [[slack-2020-vitess]] |
| 2017 | 2. Tăng trưởng | Flannel: cache ứng dụng ở edge, lazy loading thay snapshot rtm.start; payload khởi động giảm tới 44 lần, 4 triệu kết nối đồng thời. | [[slack-2017-flannel-edge-cache]] |
| 2017 | 3. Quy mô lớn | API chuyển từ phân trang offset sang cursor opaque. | [[slack-2017-api-pagination]] |
| 2018 | 3. Quy mô lớn | Tuỳ chọn workspace từ JSON blob (55 KB+) sang bảng EAV trên Vitess: dual write, backfill, dark/light mode. | [[slack-2018-workspace-preferences-eav]] |
| 2018 | 3. Quy mô lớn | Kafka self-driving: clustering về một team, partition bội số broker, Cruise Control; 2021 tách cluster 90 broker chạm trần 40.000 pps (bài 2022). | [[slack-2022-self-driving-kafka]] |
| 2019 | 3. Quy mô lớn | Websocket HAProxy → Envoy: stack song song, weighted DNS theo bậc, 6 tháng không ảnh hưởng khách (bài 2021). | [[slack-2021-websocket-sang-envoy]] |
| 2020 | 3. Quy mô lớn | Vitess phục vụ 99% traffic MySQL, đỉnh 2,3M QPS, p99 11ms; COVID tăng 50% query/tuần thì tách keyspace ngay. | [[slack-2020-vitess]] |
| 2020 | 3. Quy mô lớn | Tracing bằng SpanEvent phẳng, query bằng SQL; 8,5 tỉ span mỗi ngày. | [[slack-2020-causal-graph-tracing]] |
| 2021 | 3. Quy mô lớn | Incident 4/1/2021: Transit Gateway quá tải sau kỳ nghỉ, autoscale và provision-service làm tệ thêm, dashboard phụ thuộc TGW. | [[slack-2021-su-co-4-1-2021]] |
| 2021 | 3. Quy mô lớn | Kiến trúc cell: sau gray failure một AZ (6/2021), silo service theo AZ và rút traffic khỏi AZ bằng trọng số Envoy trong vài giây (bài 2023). | [[slack-2023-kien-truc-cell]] |
| 2021 | 2. Tăng trưởng | Data lineage tới mức cột, rút từ SQL của Airflow và dashboard. | [[slack-2021-data-lineage]] |
| 2022 | 3. Quy mô lớn | Incident 2-22-22: restart Consul agent làm cache churn, query scatter qua mọi shard Vitess, cascading failure; throttle boot rồi nới dần. | [[slack-2022-su-co-2-22-22]] |
| 2022 | 3. Quy mô lớn | Circuit breaker ở orchestration layer của CI/CD để hoãn hoặc bỏ việc khi dependency quá tải. | [[slack-2022-circuit-breaker-ci]] |
| 2023 | 3. Quy mô lớn | Chuyển khoảng 60.000 EC2 sang IMDSv2: đo theo instance, module Terraform chung với danh sách ngoại lệ, SCP, EventBridge và tự khắc phục. | [[slack-2023-migrate-imdsv2]] |
| 2023 | 3. Quy mô lớn | Cron một máy → Scheduled Job Conductor (một leader trên Kubernetes) + Job Queue + bảng Vitess chống chạy chồng. | [[slack-2023-cron-tin-cay]] |
| 2023 | 3. Quy mô lớn | Mỗi thông báo một trace, giữ 100%; phân loại ticket nhanh hơn 30%. | [[slack-2023-trace-thong-bao]] |
| 2017→2024 | 4. Điều chỉnh | Bỏ SSH khỏi hơn 700 job Airflow trên EMR (8 region, 3 quý): nộp job qua gateway Quarry → YARN, lệnh shell qua YARN Distributed Shell. | [[slack-2026-emr-ssh-sang-rest]] |
| 2024 | 3. Quy mô lớn | Chef cho hàng chục nghìn EC2: một stack → nhiều stack, Chef Librarian phiên bản hoá cookbook, promote có công tắc chặn. | [[slack-2024-chef-infrastructure]] |
| 2024 | 4. Điều chỉnh | Migrate hơn 60 cluster EMR từ Spark 2/Hive 2 sang Spark 3/EMR 6 trong một năm: catalog chung, cờ định tuyến, so khớp dữ liệu chính xác; task nhanh hơn 30–60%. | [[slack-2024-nang-cap-spark-3-emr-6]] |
| 2024 | 3. Quy mô lớn | Migrate 242 pipeline Jenkins sang GitHub Actions: Importer chuyển khoảng 50%, 8 bước gây hơn 90% thất bại; corrections tool chủ yếu thay chuỗi, LLM chỉ thay action này bằng action khác; ước tính tiết kiệm hơn 1.300 giờ (bài 12/2024). | [[slack-2024-ai-migrate-jenkins-sang-gha]] |
| 2025 | 3. Quy mô lớn | Tách prod thành 6 môi trường theo AZ: canary prod-1 mỗi giờ, release train prod-2..6; Chef chạy theo tín hiệu. | [[slack-2025-chef-an-toan]] |
| 2025 | 3. Quy mô lớn | Anomaly Event Response: phát hiện bất thường theo ngưỡng từng tổ chức, tự cắt session trong vài phút, audit log nối về session gốc. | [[slack-2025-anomaly-event-response]] |
| 2026 | 4. Điều chỉnh | Xây lại preference thông báo: trường mới + backfill + diễn giải dữ liệu cũ lúc đọc thay vì viết lại tại chỗ. | [[slack-2026-xay-lai-notifications]] |
| 2026 | 4. Điều chỉnh | Shipyard: EC2 bất biến (AMI phân lớp, bake/provision, Gondola, Reaper thay máy quá tuổi hoặc bị SSH vào). | [[slack-2026-shipyard-ec2]] |

## Concept liên quan
- [[api-design-va-graphql]]
- [[audit-log-va-compliance]]
- [[bao-mat-ha-tang-va-secret]]
- [[cache-va-invalidation]]
- [[cdn-va-edge]]
- [[cell-based-va-blast-radius]]
- [[chon-database-theo-workload]]
- [[ci-va-build-quy-mo-lon]]
- [[coding-agent-trong-engineering]]
- [[cron-va-scheduling]]
- [[data-quality-va-catalog]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[doi-ngon-ngu-va-runtime]]
- [[event-driven-va-message-queue]]
- [[hot-partition-va-thundering-herd]]
- [[job-queue-va-workflow]]
- [[load-shedding-va-backpressure]]
- [[migration-khong-downtime]]
- [[mo-hinh-hoa-du-lieu]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-noi-bo-cho-service]]
- [[notification-platform]]
- [[observability-va-monitoring]]
- [[pipeline-du-lieu-va-analytics]]
- [[quan-ly-fleet-va-migrate-code]]
- [[realtime-va-fan-out]]
- [[service-mesh-va-load-balancing]]
- [[sharding-va-tach-database]]
- [[su-co-va-postmortem]]
- [[tracing-phan-tan]]
- [[tu-dong-hoa-van-hanh]]
- [[xac-thuc-va-phan-quyen]]
- [[xu-ly-su-co-va-on-call]]
