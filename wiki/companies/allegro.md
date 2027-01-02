---
type: "company"
name: "Allegro"
years: "2015–2026"
sources: 17
---
# Allegro

## Mạch tiến hoá
Allegro (Ba Lan) đi từ 3 developer với dữ liệu lưu trong file (1999) → scale bằng tự viết cache, connection pool, search engine bằng C trên Oracle (~2005) → framework tự chế trong cùng codebase (2008–2009, code mới vẫn gọi code cũ) → SOA "new platform" → microservices theo DDD trên JVM [[allegro-2015-tien-hoa-kien-truc]]. Song song ở tầng vật lý, Allegro tự vận hành data center: năm 2014–2015 họ dời khoảng 2.000 thiết bị và khoảng 250 service sang DC mới trong 6 tháng mà không gián đoạn, chi phí điện giảm 71% [[allegro-2016-chuyen-data-center-dc5]]. Năm 2023, một database Azure SQL 3 TB (phần lớn dữ liệu lịch sử) được export sang tầng archive và thu nhỏ, giảm chi phí gần 30 lần [[allegro-2023-3tb-xuong-100gb]]. Năm 2024, circuit breaker được dùng cho quyết định nghiệp vụ: tự ẩn phương thức thanh toán đang hỏng [[allegro-2024-circuit-breaker]]. Cuối 2024, Allegro kể cách đưa dữ liệu chỉ thêm từ Postgres sang BigQuery bằng batch có đối chiếu thay vì CDC, vì yêu cầu không được mất dòng nào [[allegro-2024-db-sang-data-warehouse]]. Cũng năm 2024, với hơn 2.000 service, Allegro chuyển việc sửa breaking change của thư viện nội bộ sang PR tự động do chính người giữ thư viện viết recipe [[allegro-2024-tu-dong-migrate-code]]. Ở frontend, từ 2024 hơn 120 team tự bật phiên bản component của mình thay cho release train chung [[allegro-2026-micro-frontend-deploy-doc-lap]]. Ở app Android, từ 2025 framework DI được đổi từ Koin sang Hilt để giảm cold start, theo từng module với proxy hai chiều và coding agent làm phần lặp lại [[allegro-2026-agent-migrate-koin-hilt]]. Năm 2021 một kỹ sư đo ảnh hưởng của data model tới dung lượng MongoDB bằng dữ liệu synthetic [[allegro-2021-data-model-mongodb-size]]. Cùng năm có thêm phép đo time series collection của MongoDB 5.0 [[allegro-2021-mongodb-time-series]]. Năm 2024, việc dọn document hết hạn trong Couchbase làm nghẽn replication giữa hai data center [[allegro-2024-couchbase-ttl-replication-lag]]. Năm 2024 tail latency của Kafka được truy tới journal ext4 và giải bằng XFS [[allegro-2024-kafka-tail-latency-ebpf]]. Năm 2018, một khuyến mãi làm site sập 20 phút vì cluster đặt trước tài nguyên quá tay [[allegro-2018-su-co-khuyen-mai-1-zloty]]. Năm 2023, Allegro kể việc truy một lock ẩn trong proxy mà metric đổ cho network [[allegro-2023-lmdb-khoa-ghi-khi-doc]]. Năm 2024, Allegro lần ra vì sao autoscale lại làm Couchbase nghẽn [[allegro-2024-couchbase-sub-document]]. Năm 2022, một team kể những gì GraphQL làm hỏng trong cách đo và cách cache quen thuộc [[allegro-2022-graphql-performance]]. Từ cuối 2018 tới 2020, Allegro dựng service mesh trên Mesos với control plane envoy-control tự viết [[allegro-2020-service-mesh-envoy-control]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 1999 | 1. Khởi đầu | 3 developer, vài trăm user, dữ liệu lưu trong file, chưa có SQL. | [[allegro-2015-tien-hoa-kien-truc]] |
| 2005 | 2. Tăng trưởng | Hơn 100 web server, chuyển sang Oracle, tự viết cache, connection pool, search engine bằng C/C++. | [[allegro-2015-tien-hoa-kien-truc]] |
| 2008–2009 | 3. Quy mô lớn | Framework tự chế trong cùng repo PHP hàng triệu dòng; vẫn là monolith. | [[allegro-2015-tien-hoa-kien-truc]] |
| 2014 | 3. Quy mô lớn | Dời DC2 → DC5 trong 6 tháng (2.000 thiết bị, 250 service); L3VPN MPLS, LB Active–Active, OpenStack; điện −71%, colocation −45%. | [[allegro-2016-chuyen-data-center-dc5]] |
| 2015 | 4. Điều chỉnh | Microservices theo DDD, chuyển PHP sang Java, event bus, frontend riêng cho mỗi context. | [[allegro-2015-tien-hoa-kien-truc]] |
| 2018 | 3. Quy mô lớn | Khuyến mãi 1 złoty làm sập 20 phút: tài nguyên bị đặt trước hết dù CPU và RAM còn thừa. | [[allegro-2018-su-co-khuyen-mai-1-zloty]] |
| 2020 | 3. Quy mô lớn | Service mesh Envoy trên Mesos và VM, control plane tự viết. | [[allegro-2020-service-mesh-envoy-control]] |
| 2021 | 3. Quy mô lớn | Thí nghiệm data model trên MongoDB 4.4: ID số giảm khoảng nửa dung lượng so với string, tên field ngắn và bỏ null cũng giảm vì schema nằm trong từng document. | [[allegro-2021-data-model-mongodb-size]] |
| 2021 | 1. Khởi đầu | Đo time series collection của MongoDB 5.0 trên laptop: nhỏ hơn 70% kể cả index, gộp nhanh gần gấp đôi, không sửa được document. | [[allegro-2021-mongodb-time-series]] |
| 2022 | 2. Tăng trưởng | GraphQL làm API gateway nội bộ: slow query log, data loader, bỏ gần hết cache. | [[allegro-2022-graphql-performance]] |
| 2023 | 4. Điều chỉnh | Database Azure SQL 3 TB: export ra archive, shrink, rebuild index; chi phí từ gần €3.000 xuống khoảng €125/tháng. | [[allegro-2023-3tb-xuong-100gb]] |
| 2023 | 3. Quy mô lớn | Proxy nginx + ModSecurity treo vì mở transaction ghi khi đọc LMDB; tìm ra bằng eBPF. | [[allegro-2023-lmdb-khoa-ghi-khi-doc]] |
| 2024 | 3. Quy mô lớn | Circuit breaker theo phương thức thanh toán, nuôi bằng event, tự ẩn phương thức hỏng. | [[allegro-2024-circuit-breaker]] |
| 2024 | 2. Tăng trưởng | Copy Postgres → BigQuery bằng batch theo khoảng thời gian, load idempotent qua bảng tạm, đối chiếu số dòng; bỏ outbox + Debezium. | [[allegro-2024-db-sang-data-warehouse]] |
| 2024 | 3. Quy mô lớn | Migrate code tự động trên hơn 2.000 repo: Dependabot + GitHub App chạy OpenRewrite, hạn chót và force-merge PR build xanh. | [[allegro-2024-tu-dong-migrate-code]] |
| 2024 | 3. Quy mô lớn | Frontend Opbox: bỏ release train, registry phiên bản để 120 team tự bật component theo môi trường (bài 2026). | [[allegro-2026-micro-frontend-deploy-doc-lap]] |
| 2024 | 3. Quy mô lớn | Couchbase active-active: document hết hạn bị dọn dồn mỗi giờ và replicate từng lần xoá, gây lag tới một phút. | [[allegro-2024-couchbase-ttl-replication-lag]] |
| 2024 | 3. Quy mô lớn | Truy tail latency của Kafka tới journal ext4 bằng eBPF, chuyển broker sang XFS. | [[allegro-2024-kafka-tail-latency-ebpf]] |
| 2024 | 3. Quy mô lớn | Truy timeout Couchbase tới việc parse JSON trên một worker thread. | [[allegro-2024-couchbase-sub-document]] |
| 2025 | 4. Điều chỉnh | App Android: DI từ Koin sang Hilt trên gần 500 module, proxy hai chiều, coding agent theo skill; dev time −76% (bài 2026). | [[allegro-2026-agent-migrate-koin-hilt]] |

## Concept liên quan
- [[api-design-va-graphql]]
- [[batching-va-round-trip]]
- [[cdc-va-lakehouse]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[coding-agent-trong-engineering]]
- [[data-retention-va-xoa-du-lieu]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[doi-ngon-ngu-va-runtime]]
- [[event-driven-va-message-queue]]
- [[he-thong-do-tre-thap]]
- [[hot-partition-va-thundering-herd]]
- [[key-value-store]]
- [[kien-truc-frontend]]
- [[load-shedding-va-backpressure]]
- [[load-test-va-capacity]]
- [[migration-khong-downtime]]
- [[mo-hinh-hoa-du-lieu]]
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[pipeline-du-lieu-va-analytics]]
- [[quan-ly-fleet-va-migrate-code]]
- [[service-mesh-va-load-balancing]]
- [[su-co-va-postmortem]]
- [[time-series-storage]]
- [[timeout-va-tail-latency]]
- [[tu-dong-hoa-van-hanh]]
