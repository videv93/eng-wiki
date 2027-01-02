---
type: "company"
name: "Zalando"
years: "2015–2026"
sources: 27
---
# Zalando

## Mạch tiến hoá
Năm 2016 Zalando dựng microservices CRUD phát event mà không có read API: mỗi team tự replay stream và dựng bản sao, sinh nhiều source of truth; event Offer trễ tới 30 phút dịp Cyber Week. Từ 2022 họ gom về Product Read API (cache + consistent hashing, p99 dưới 10 ms) [[zalando-2025-event-driven-sang-api]]. Ở mảng khác, "microservice hôm qua thành monolith hôm nay": team Returns tách logic trả hàng khỏi một monolith bằng **parallel run** [[zalando-2021-parallel-run]]. Năm 2026 họ thay join stream tự viết (không checkpoint, phải cấp dư pod) bằng Flink, giảm chi phí hơn một nửa [[zalando-2026-chuyen-sang-flink]]. Cũng năm 2025, một client nội bộ hợp lệ với vài chục query aggregation mỗi giây đã "DoS" cluster Elasticsearch của search [[zalando-2025-query-tu-dos-search]]. Năm 2024, việc scale Elasticsearch theo lịch bị kẹt ba sáng liên tiếp vì hai bug của operator [[zalando-2024-autoscale-elasticsearch]]. Ở phía vận hành, từ 2019 Zalando gom playbook incident (thủ tục giảm cấp được chủ sở hữu kinh doanh duyệt trước) về một chỗ; đến 2023 có hơn 1.200 playbook cho 100+ team trực [[zalando-2023-incident-playbooks]]. Sớm hơn, năm 2016, hệ tích hợp đối tác Java/SOAP chỉ có backend được lên kế hoạch làm lại thành API REST trên AWS kèm giao diện cho đối tác tự quản lý [[zalando-2016-merchant-center-rebuild]]. Từ 2023, nhóm datastore đọc hàng nghìn postmortem bằng một pipeline LLM nhiều tầng và rút ra rằng incident chủ yếu đến từ cách dùng (cấu hình, capacity) [[zalando-2025-phan-tich-postmortem-bang-ai]]; cùng giai đoạn, mảng quảng cáo chia ngân sách theo biến thể để thí nghiệm trên thị trường hai phía đáng tin [[zalando-2026-zms-budget-split]]. Năm 2022, Zalando Payments tách việc phát event khỏi synchronous request bằng transactional outbox dựa trên DynamoDB Streams và Lambda, chấp nhận event lệch thứ tự để request chỉ còn phụ thuộc DynamoDB [[zalando-2022-transactional-outbox-dynamodb]]. Cuối 2024 Partner Tech migrate thư viện UI component bằng LLM, cần bảng ánh xạ do người kiểm vì code không chứa ý đồ thiết kế [[zalando-2025-llm-migrate-thu-vien-ui]]. Năm 2020 Postgres Operator có connection pooler riêng, sau khi đo ảnh hưởng của việc đặt pod chung core [[zalando-2020-pgbouncer-kubernetes]]. Từ 2018 các BFF riêng được gom về một GraphQL chung vì web và app hiện dữ liệu khác nhau [[zalando-2021-graphql-ubff]]. Năm 2021, một team đưa việc dọn nợ kỹ thuật thành phiên trực hằng tuần [[zalando-2021-technical-debt]]. Năm 2023, SBOM của mọi ứng dụng vào data lake để biết ngay ai dính một lỗ hổng [[zalando-2023-sbom]]. Cuối 2017, một team thử restore ZooKeeper và phát hiện backup có sẵn không dùng lại được [[zalando-2017-backup-kafka-zookeeper]]. Về quá tải, hệ thông báo tự điều tiết lúc đọc event [[zalando-2024-load-shedding-aimd]], và một điều tra 2026 cho thấy circuit breaker cộng autoscaling có thể tự khoá nhau [[zalando-2026-thundering-herd-circuit-breaker]]. Cũng trong 2026, một pipeline khác bỏ chuỗi join của Flink SQL và hết vòng khởi động lại mỗi giờ [[zalando-2026-bo-flink-sql-join]]. Từ 2015, team database đã phải tự thêm toán tử cho kiểu JSON để Postgres thu được thống kê [[zalando-2015-thong-ke-cot-json]]. Năm 2016, team Recommendations đưa Solr lên AWS mà bỏ ZooKeeper, để health check quyết định máy nào phục vụ [[zalando-2016-solr-khong-zookeeper]]. Năm 2022, server GraphQL chung chỉ còn nhận query đã đăng ký, để biết field nào sửa được [[zalando-2022-graphql-persisted-queries]]. Năm 2026, Product Read API tự cân tải cho phần fan-out nội bộ, đo tải bằng thời gian bận [[zalando-2026-client-side-load-balancing]]. Năm 2025, Zalando góp cho Debezium cách xử lý khi replication slot và offset lệch nhau [[zalando-2025-debezium-lsn-offset]]. Năm 2024, media của Zalando được phục vụ bằng HTTP/3 [[zalando-2024-http3]]. Năm 2023, Zalando viết hướng dẫn chọn timeout giữa các microservice [[zalando-2023-chon-timeout]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2015 | 2. Tăng trưởng | Vá thống kê cho cột JSON để ước tính bloat đúng; sửa gốc ở Postgres 9.5. | [[zalando-2015-thong-ke-cot-json]] |
| 2016 | 2. Tăng trưởng | Microservices CRUD + event stream sản phẩm, không có read API. | [[zalando-2025-event-driven-sang-api]] |
| 2016 | 2. Tăng trưởng | Merchant Center làm lại (kế hoạch): Partner Program Java/SOAP chỉ có backend sang REST, Scala/Akka trên AWS, có frontend cho đối tác. | [[zalando-2016-merchant-center-rebuild]] |
| 2016 | 2. Tăng trưởng | Email chọn sản phẩm lúc mở: lock Redis cho một request tính, các request khác chờ; thay sticky session khi lên AWS. | [[zalando-2016-newsletter-redis-lock]] |
| 2016 | 2. Tăng trưởng | Solr trên AWS không dùng ZooKeeper: ba load balancer và health check đếm document. | [[zalando-2016-solr-khong-zookeeper]] |
| 2017 | 2. Tăng trưởng | Một team backup Kafka và ZooKeeper sang S3, tìm ra thứ tự restore đúng. | [[zalando-2017-backup-kafka-zookeeper]] |
| 2018→2021 | 4. Điều chỉnh | Gom nhiều BFF về một GraphQL chung, không có logic nghiệp vụ, tách deploy web và app; hơn 80% ca dùng web. | [[zalando-2021-graphql-ubff]] |
| 2019 | 3. Quy mô lớn | Gom playbook incident (chuẩn bị Cyber Week); đến 2023 hơn 1.200 playbook giảm cấp được duyệt trước. | [[zalando-2023-incident-playbooks]] |
| 2020 | 3. Quy mô lớn | Postgres Operator thêm PgBouncer thành component riêng; đo được hai instance chung core vật lý làm latency gần gấp đôi. | [[zalando-2020-pgbouncer-kubernetes]] |
| 2021 | 4. Điều chỉnh | Tách logic trả hàng khỏi monolith bằng parallel run, ngưỡng nhất quán theo từng endpoint. | [[zalando-2021-parallel-run]] |
| 2021 | 3. Quy mô lớn | Phiên trực nợ kỹ thuật hằng tuần của team Merchant Orders; backlog hơn 70 ticket bắt đầu giảm. | [[zalando-2021-technical-debt]] |
| 2022 | 4. Điều chỉnh | PODS: tách Product khỏi Offer; Product Read API, cache theo consistent hashing + bounded load; team theo CQRS. | [[zalando-2025-event-driven-sang-api]] |
| 2022 | 3. Quy mô lớn | Transactional outbox trên AWS: DynamoDB Streams làm outbox, Lambda phát lên Nakadi, SQS DLQ + CronJob gửi lại; không giữ thứ tự event. | [[zalando-2022-transactional-outbox-dynamodb]] |
| 2022 | 3. Quy mô lớn | Production chỉ nhận query GraphQL đã đăng ký; field có mức ổn định. | [[zalando-2022-graphql-persisted-queries]] |
| 2023 | 3. Quy mô lớn | Đọc hàng nghìn postmortem bằng pipeline LLM nhiều tầng có người kiểm; incident datastore chủ yếu do cách dùng, kiểm chứng IaC chặn 25% incident datastore về sau (bài 9/2025). | [[zalando-2025-phan-tich-postmortem-bang-ai]] |
| 2023 | 3. Quy mô lớn | ZMS Budget Split: chia ngân sách chiến dịch theo biến thể để thí nghiệm quảng cáo không ăn ngân sách của nhau; 8 → hơn 60 thí nghiệm (2023–2025, bài 9/2026). | [[zalando-2026-zms-budget-split]] |
| 2023 | 3. Quy mô lớn | SBOM của mọi ứng dụng được deploy nằm trong data lake. | [[zalando-2023-sbom]] |
| 2023 | 3. Quy mô lớn | Hướng dẫn chọn timeout và khi nào nên retry. | [[zalando-2023-chon-timeout]] |
| 2024 | 3. Quy mô lớn | es-operator kẹt khi scale Elasticsearch theo lịch: retry không huỷ được, node zombie. | [[zalando-2024-autoscale-elasticsearch]] |
| 2024 | 3. Quy mô lớn | Migrate 15 app B2B sang một thư viện UI bằng GPT-4o: interface + bảng ánh xạ người kiểm + ví dụ trước/sau, nhóm component giữ 40–50K token, ví dụ làm regression test cho prompt; độ chính xác hơn 90%, dưới 40 USD mỗi repo (công cụ 9/2024, bài 2/2025). | [[zalando-2025-llm-migrate-thu-vien-ui]] |
| 2024 | 3. Quy mô lớn | Hệ thông báo điều tiết tốc độ đọc từ Nakadi bằng AIMD theo mức ưu tiên. | [[zalando-2024-load-shedding-aimd]] |
| 2024 | 3. Quy mô lớn | HTTP/3 cho toàn bộ media. | [[zalando-2024-http3]] |
| 2025 | 4. Điều chỉnh | Join event quảng cáo tự viết → Flink (checkpoint 3 phút); shadow 4 tuần + A/B; chi phí EC2 từ khoảng 80 xuống khoảng 30 €/ngày. | [[zalando-2026-chuyen-sang-flink]] |
| 2025 | 3. Quy mô lớn | Incident search: client nội bộ gửi aggregation trên SKU làm sập cluster Elasticsearch; tách thị trường, rate limit theo loại client. | [[zalando-2025-query-tu-dos-search]] |
| 2025 | 4. Điều chỉnh | Hai tuỳ chọn góp cho Debezium 3.4: ai đẩy replication slot, và lệch thì tin ai. | [[zalando-2025-debezium-lsn-offset]] |
| 2026 | 3. Quy mô lớn | Circuit breaker mở hàng giờ: HPA thu nhỏ service rồi thundering herd khi breaker đóng. | [[zalando-2026-thundering-herd-circuit-breaker]] |
| 2026 | 4. Điều chỉnh | Pipeline làm giàu dữ liệu sản phẩm: chuỗi join Flink SQL → một operator, state 235 → 56 GB. | [[zalando-2026-bo-flink-sql-join]] |
| 2026 | 4. Điều chỉnh | Product Read API đưa load balancing vào trong process; zone-aware routing đang tắt. | [[zalando-2026-client-side-load-balancing]] |

## Concept liên quan
- [[api-design-va-graphql]]
- [[api-gateway-va-bff]]
- [[backup-va-restore]]
- [[cache-va-invalidation]]
- [[cdc-va-lakehouse]]
- [[cdn-va-edge]]
- [[chi-phi-ha-tang]]
- [[coding-agent-trong-engineering]]
- [[connection-pooling-va-database-proxy]]
- [[consensus-va-consistency]]
- [[data-placement-va-locality]]
- [[deprecation-va-technical-debt]]
- [[event-driven-va-message-queue]]
- [[failover-va-replica]]
- [[giao-dich-phan-tan]]
- [[ha-tang-tim-kiem]]
- [[he-thong-do-tre-thap]]
- [[hot-partition-va-thundering-herd]]
- [[idempotency-va-dedup]]
- [[kien-truc-frontend]]
- [[load-shedding-va-backpressure]]
- [[migration-khong-downtime]]
- [[monolith-va-microservices]]
- [[notification-platform]]
- [[pipeline-du-lieu-va-analytics]]
- [[quan-ly-fleet-va-migrate-code]]
- [[query-planner-va-hieu-nang-truy-van]]
- [[realtime-va-fan-out]]
- [[service-mesh-va-load-balancing]]
- [[stream-processing]]
- [[su-co-va-postmortem]]
- [[supply-chain-va-lo-hong]]
- [[thu-nghiem-ab-va-experimentation]]
- [[timeout-va-tail-latency]]
- [[transport-protocol]]
- [[tu-dong-hoa-van-hanh]]
- [[xu-ly-su-co-va-on-call]]
