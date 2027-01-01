---
type: "company"
name: "Airbnb"
years: "2011–2026"
sources: 29
---
# Airbnb

## Mạch tiến hoá
Airbnb chuyển từ một ứng dụng Rails khổng lồ sang SOA, và lộ ra chi phí test: deep integration test cho mọi service không scale, nên họ chuyển sang tháp test + CD có canary analysis [[airbnb-2020-test-pipeline-soa]]. Năm 2025 với ba trụ sản phẩm, data warehouse chọn tách hoặc gộp mô hình tuỳ domain [[airbnb-2025-du-lieu-da-san-pham]]. Ở data layer, kho key-value Mussel đi từ quota QPS tĩnh sang quản lý traffic thích ứng: tính phí theo chi phí thật, cắt tải theo mức quan trọng, chặn hot key [[airbnb-2026-adaptive-traffic-kv-store]]. Với hơn một nghìn microservice do hàng trăm team giữ, năm 2022 Airbnb gom quy trình incident vào một bot Slack; khi có Log4j, bot gọi hơn 300 team trong vài phút [[airbnb-2022-incident-management-slack]]. Năm 2026 team Observability gỡ circular dependency giữa metrics platform và chính hạ tầng nó quan sát (Kubernetes, Istio) [[airbnb-2026-monitoring-reliably]]. Về observability, năm 2017 khi chưa có đội vận hành, alert được viết như code và sinh theo inventory để định tuyến tới chủ của từng role [[airbnb-2017-alerting-framework]]; khoảng 2021–2026 họ rời nhà cung cấp tính tiền theo lượng nạp, dựng lại cả hệ metric trên Prometheus, và rút ra bài học là phải sở hữu lớp tương tác [[airbnb-2026-tu-vendor-den-tu-van-hanh-observability]]. Khi tách Rails sang SOA, kiểm tra quyền bị nhân bản ở các presentation service; từ 2020 nó được dời xuống data service và gom về Himeji, một hệ phân quyền tập trung kiểu Zanzibar [[airbnb-2021-himeji-authorization]]. Về thí nghiệm sản phẩm, từ 2019 mọi thí nghiệm phải qua ba guardrail trên metric quan trọng của công ty, trượt thì đưa các bên thảo luận trước khi launch [[airbnb-2021-experimentation-guardrails]]. Từ monolith Rails, DB chính được tách dọc theo chức năng bằng chính replication của MySQL (2015) [[airbnb-2015-tach-database-chinh]], và job queue trung tâm trên một Redis được thay bằng queue riêng cho từng service khi chuyển sang SOA [[airbnb-2019-dynein-delayed-job-queue]]. Các bài 2026 kể phần nền tảng: replay traffic DB thật để nâng MySQL cả fleet [[airbnb-2026-replay-database-workload]], kho metrics tự vận hành với shuffle sharding [[airbnb-2026-metrics-storage-chiu-loi]], và nền tảng dynamic config Sitar coi config như code [[airbnb-2026-dynamic-config-an-toan]] [[airbnb-2026-sitar-agent-sidecar-config]]. Ngược về đầu: incident AWS tháng 4/2011 chỉ gây khoảng 30 phút downtime nhờ RDS Multi-AZ, nhưng lộ ra phụ thuộc ngầm của job nền và search vào slave [[airbnb-2011-aws-outage]]. Năm 2015–2016, Nebula ghép delta store trên DynamoDB với snapshot tĩnh để vừa phục vụ ms vừa thao tác hàng loạt, và search indexing được làm lại theo kiểu build offline rồi deploy như binary [[airbnb-2016-nebula]]. Ở data layer và thanh toán: năm 2016 một proxy MaxScale tự fork gỡ trần số kết nối MySQL để scale tầng web ngang [[airbnb-2016-maxscale-proxy]]; báo cáo tài chính chuyển từ ETL SQL bằng trigger sang Spark theo event và kế toán kép [[airbnb-2017-financial-reporting]]; năm 2019 thư viện idempotency Orpheus chống trả tiền hai lần giữa các service, với luật không network call trong transaction và không đọc replica [[airbnb-2019-tranh-thanh-toan-kep]]. Identity graph cho Trust & Safety đi qua ba thế hệ lưu trữ và về một graph platform nội bộ dùng JanusGraph trên DynamoDB [[airbnb-2026-identity-graph]]. Năm 2021, Airbnb kể cách kéo chi phí AWS xuống sau khi nó tăng nhanh hơn doanh thu [[airbnb-2021-hieu-qua-chi-phi-cloud]]. Năm 2025, Airbnb chạy một database SQL phân tán trải trên ba cluster Kubernetes [[airbnb-2025-distributed-db-tren-kubernetes]]. Cũng năm 2025, search chỗ ở có thêm bước retrieval bằng embedding [[airbnb-2025-embedding-based-retrieval]]. Mussel, key-value store cho dữ liệu dẫn xuất, được thay cả storage bên dưới mà không ngừng phục vụ [[airbnb-2026-mussel-v2]]. Năm 2025, Airbnb kể lại năm năm của Viaduct, server GraphQL chứa code của hơn 130 team, và lần làm lại engine [[airbnb-2025-viaduct-nam-nam]]. Tới 2025, Airbnb đã nâng Istio 14 lần mà không cần team ứng dụng làm gì [[airbnb-2025-nang-cap-istio]]. Năm 2026, Airbnb kể về Skipper, workflow engine chạy như một thư viện trong service thay vì một cluster riêng [[airbnb-2026-skipper-workflow-engine]]. Năm 2018, SpinalTap phát mọi thay đổi trong database cho các service khác, đúng thứ tự và không mất [[airbnb-2018-spinaltap-cdc]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2011 | 2. Tăng trưởng | Incident EBS us-east 4/2011: khoảng 30 phút downtime nhờ RDS Multi-AZ; job nền và search phụ thuộc slave, deploy giữa incident làm hết RAM. | [[airbnb-2011-aws-outage]] |
| 2012→2017 | 3. Quy mô lớn | Báo cáo tài chính: ETL MySQL bằng trigger (2012–2016, cuối đời hơn 24 giờ) → Spark/Scala theo event handler, subledger kế toán kép, 4–5 giờ (bài 3/2017). | [[airbnb-2017-financial-reporting]] |
| 2015 | 2. Tăng trưởng | Tách hộp thư tin nhắn khỏi DB MySQL chính bằng promote read replica của RDS: hai tuần, dưới 7,5 phút downtime, ghi trên DB chính giảm 33% (bài 10/2015). | [[airbnb-2015-tach-database-chinh]] |
| 2015→2016 | 3. Quy mô lớn | Nebula: delta DynamoDB + snapshot HFile sau một API versioned, pipeline Spark merge; làm lại search indexing build offline, deploy như binary (bài 12/2016). | [[airbnb-2016-nebula]] |
| 2016 | 2. Tăng trưởng | Fork MaxScale làm proxy pool kết nối MySQL: N:M kết nối, throttle khi pool cạn, blocklist query nguy hiểm; hơn 15 service proxy. | [[airbnb-2016-maxscale-proxy]] |
| 2017 | 2. Tăng trưởng | Alert as code với Interferon: Ruby DSL, sinh alert theo inventory host + metadata sở hữu, review, dry-run, sync Datadog mỗi giờ (dùng từ cuối 2014). | [[airbnb-2017-alerting-framework]] |
| 2018 | 3. Quy mô lớn | SpinalTap: CDC từ MySQL và DynamoDB sang Kafka, có epoch và bộ kiểm chạy liên tục. | [[airbnb-2018-spinaltap-cdc]] |
| 2019 | 3. Quy mô lớn | Dynein: thay Resque trên một Redis bằng SQS mỗi service một queue + scheduler DynamoDB tự viết (thay Quartz/MySQL), 1.000 QPS với dưới 1/3 chi phí. | [[airbnb-2019-dynein-delayed-job-queue]] |
| 2019 | 3. Quy mô lớn | Orpheus: thư viện idempotency cho thanh toán SOA, Pre-RPC/RPC/Post-RPC, lease, chỉ đọc master; nhất quán five nines. | [[airbnb-2019-tranh-thanh-toan-kep]] |
| 2020 | 3. Quy mô lớn | Rails → SOA; pipeline test mới: shallow test ở CI, deep test + canary analysis ở CD. | [[airbnb-2020-test-pipeline-soa]] |
| 2020 | 3. Quy mô lớn | Himeji: phân quyền tập trung kiểu Zanzibar gọi từ data service, fan-out lúc ghi; 850k entity/giây, p99 12 ms (3/2021). | [[airbnb-2021-himeji-authorization]] |
| 2021 | 3. Quy mô lớn | Experiment Guardrails (từ 2019): Impact, Power, Stat Sig Negative; escalation khoảng 25 thí nghiệm/tháng, 20% bị dừng. | [[airbnb-2021-experimentation-guardrails]] |
| 2021→2026 | 4. Điều chỉnh | Identity graph rời key-value store sang graph database SaaS (2021), rồi sang platform nội bộ JanusGraph trên DynamoDB (từ 2024); 7 tỉ node, 11 tỉ edge (2026). | [[airbnb-2026-identity-graph]] |
| 2021 | 4. Điều chỉnh | Gắn chi phí AWS với từng chủ và mua Savings Plan tập trung; chi phí hosting giảm 63,5 triệu USD trong chín tháng. | [[airbnb-2021-hieu-qua-chi-phi-cloud]] |
| 2022 | 3. Quy mô lớn | Bot Slack incident management cho hơn 1.000 microservice: ticket, kênh, page qua PagerDuty, timeline; Log4j page hơn 300 team. | [[airbnb-2022-incident-management-slack]] |
| 2025 | 4. Điều chỉnh | Summer Release (Homes + Experiences + Services); nguyên tắc mô hình dữ liệu "tách hay gộp, cấm lai". | [[airbnb-2025-du-lieu-da-san-pham]] |
| 2025 | 3. Quy mô lớn | Database SQL phân tán trên ba cluster Kubernetes; cluster lớn nhất 3 triệu QPS. | [[airbnb-2025-distributed-db-tren-kubernetes]] |
| 2025 | 3. Quy mô lớn | Retrieval bằng embedding hai tháp cho search chỗ ở; chọn IVF thay HNSW. | [[airbnb-2025-embedding-based-retrieval]] |
| 2025 | 4. Điều chỉnh | Viaduct sau năm năm: tách engine khỏi API cho developer, open source. | [[airbnb-2025-viaduct-nam-nam]] |
| 2025 | 4. Điều chỉnh | Istio đã được nâng 14 lần, platform tự chèn phiên bản. | [[airbnb-2025-nang-cap-istio]] |
| 2026 | 4. Điều chỉnh | Mussel (KV store): rate limit theo request unit, load shedding theo mức quan trọng, phát hiện hot key + cache 3 giây + request coalescing. | [[airbnb-2026-adaptive-traffic-kv-store]] |
| 2026 | 3. Quy mô lớn | Gỡ circular dependency của metrics platform: cluster riêng, ingress Envoy ngoài service mesh, meta-monitoring, dead man's switch. | [[airbnb-2026-monitoring-reliably]] |
| 2026 | 4. Điều chỉnh | Rời nhà cung cấp observability sang Prometheus tự vận hành: 1.000 service, 300 triệu timeseries, hơn 300.000 alert; dịch ý định query, thay khung alert. | [[airbnb-2026-tu-vendor-den-tu-van-hanh-observability]] |
| 2026 | 3. Quy mô lớn | Capture ở ProxySQL và replay traffic DB thật cho load test và nâng MySQL 5.7 → 8.0 (replay-and-compare hai đích). | [[airbnb-2026-replay-database-workload]] |
| 2026 | 3. Quy mô lớn | Metrics storage tự vận hành: 1,3 tỷ series, 50 triệu sample/giây; tenant theo service, shuffle sharding, một cluster chắc rồi nhiều cluster. | [[airbnb-2026-metrics-storage-chiu-loi]] |
| 2026 | 3. Quy mô lớn | Sitar: dynamic config như code (Git, rollout theo bậc, control plane tách data plane, cache local). | [[airbnb-2026-dynamic-config-an-toan]] |
| 2026 | 3. Quy mô lớn | Sitar-agent: sidecar preload snapshot S3, poll 10 giây với cache phía server, kho local Sparkey → SQLite (viết lại sang Java 2024). | [[airbnb-2026-sitar-agent-sidecar-config]] |
| 2026 | 4. Điều chỉnh | Mussel v2 trên backend NewSQL thay v1; chuyển hơn một petabyte không downtime. | [[airbnb-2026-mussel-v2]] |
| 2026 | 4. Điều chỉnh | Skipper, workflow engine nhúng trong service, hơn 15 use case. | [[airbnb-2026-skipper-workflow-engine]] |

## Concept liên quan
- [[api-design-va-graphql]]
- [[cache-va-invalidation]]
- [[cdc-va-lakehouse]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[ci-va-build-quy-mo-lon]]
- [[cloud-migration]]
- [[connection-pooling-va-database-proxy]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[failover-va-replica]]
- [[feature-flag-va-dynamic-config]]
- [[giao-dich-phan-tan]]
- [[ha-tang-tim-kiem]]
- [[hot-partition-va-thundering-herd]]
- [[idempotency-va-dedup]]
- [[job-queue-va-workflow]]
- [[key-value-store]]
- [[ledger-va-doi-soat-tien]]
- [[load-shedding-va-backpressure]]
- [[load-test-va-capacity]]
- [[migration-khong-downtime]]
- [[mo-hinh-hoa-du-lieu]]
- [[monolith-va-microservices]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[pipeline-du-lieu-va-analytics]]
- [[quan-ly-fleet-va-migrate-code]]
- [[service-mesh-va-load-balancing]]
- [[sharding-va-tach-database]]
- [[su-co-va-postmortem]]
- [[thu-nghiem-ab-va-experimentation]]
- [[tu-dong-hoa-van-hanh]]
- [[vector-search-va-index-ann]]
- [[xac-thuc-va-phan-quyen]]
- [[xu-ly-su-co-va-on-call]]
