---
type: "company"
name: "Cloudflare"
years: "2017–2026"
sources: 26
---
# Cloudflare

## Mạch tiến hoá
Cloudflare bắt đầu bằng một cluster Postgres `cfdb` cho hầu hết control plane; từ 2017 các service dời dữ liệu ra dần. Đến 2022–2024 dữ liệu DNS (hàng tỷ record) được tách sang cluster riêng, sau khi mọi service đã đi qua một gRPC API [[cloudflare-2024-migrate-dns-db]]. Incident 9/2025 cho thấy một service nằm trên đường phân quyền có thể bị chính dashboard của mình làm quá tải [[cloudflare-2025-outage-dashboard-api]]. Nhìn lại 16 năm: từ một transit provider (2010) tới 500 Tbps năng lực, chống DDoS tự động ngay trên từng server [[cloudflare-2026-500-tbps-16-nam]]. Cùng năm, Workers KV (vừa rút về một nhà cung cấp lưu trữ) sập theo nhà cung cấp đó ngày 12/6/2025; họ dựng backend thứ hai trên hạ tầng của mình [[cloudflare-2025-workers-kv-thiet-ke-lai]]. Tháng 5/2026, incident DNSSEC của TLD `.de` cho thấy một dependency theo cấp bậc mà Cloudflare chỉ có thể giảm tác động [[cloudflare-2026-dnssec-de-tld]]. Cũng năm 2026, hệ quét Security Insights tăng throughput hơn 10 lần mà không thêm partition hay máy: đọc Kafka theo lô và tách làn chậm, ghi Postgres theo lô, đưa API về cạnh database chính, và rải đều lịch quét [[cloudflare-2026-scaling-security-scans]]. Cùng năm, control plane của Workflows được làm lại khi khách chuyển từ workflow do người tạo sang do agent tạo [[cloudflare-2026-workflows-v2]]. Đầu 2026, một engineering manager dùng AI viết lại bề mặt API của Next.js trên Vite trong một tuần, với test suite của Next.js làm đặc tả [[cloudflare-2026-vinext-nextjs-bang-ai]]. Cuối 2025 có hai outage do config lan toàn network: ngày 18/11 một file sinh tự động to gấp đôi làm proxy panic [[cloudflare-2025-outage-18-11-feature-file]], ngày 5/12 một killswitch chạm vào nhánh code chưa từng chạy [[cloudflare-2025-outage-5-12-killswitch]]. Ở cỡ một máy, năm 2020 một kỹ sư kể vì sao bloom filter thua hash table khi không vừa CPU cache [[cloudflare-2020-bloom-filter-cham]]. Đầu 2017, một giây nhuận làm DNS server panic vì code tin rằng thời gian không lùi [[cloudflare-2017-leap-second-dns]]. Cùng năm đó, việc điều tra mọi crash dẫn tới một lỗi nằm trong CPU [[cloudflare-2018-loi-cpu-broadwell]]. Đầu 2025, việc ghi audit log chuyển từ từng team sang API Gateway [[cloudflare-2025-audit-log-tu-dong]]. Năm 2017 rate limiting chạy ngay tại PoP bằng bộ đếm xấp xỉ [[cloudflare-2017-rate-limiting]]; năm 2023 health check của consumer Kafka chuyển sang đo tiến độ [[cloudflare-2023-kafka-consumer-restarts]]. Năm 2022, Cloudflare kể cách họ bọc Kafka cho cả công ty, và lần bọc quá kín gây partition skew [[cloudflare-2022-messagebus-kafka]]. Năm 2024, Vectorize đặt vector database trên object storage và chạy ở mọi data center [[cloudflare-2024-vectorize]]. Tháng 11/2023, một data center mất điện làm lộ ra những dependency chưa ai diễn tập trong control plane [[cloudflare-2023-su-co-control-plane]]. Cùng năm, một lỗi packet hỏng dẫn team tới một race trong kernel Linux [[cloudflare-2023-af-xdp-race]]. Năm 2021, team DNS đổi REST sang gRPC và thấy ứng dụng gần như không nhanh hơn, chỉ bớt các đợt latency tăng vọt [[cloudflare-2021-rest-sang-grpc-kubernetes]]. Năm 2018, pipeline thống kê HTTP bỏ Postgres và Citus để sang ClickHouse, và để database tự cộng dồn [[cloudflare-2018-http-analytics-clickhouse]]. Năm 2026, server thế hệ 13 đổi cache lấy core, và chỉ làm được vì proxy đã viết lại bằng Rust [[cloudflare-2026-gen13-servers]]. Năm 2020, họ thử kỹ conntrack trước khi dùng [[cloudflare-2020-conntrack]]; năm 2022, thay đổi DNS của khách được đẩy theo từng record [[cloudflare-2022-dns-build-improvement]]. Ở transport layer, năm 2020 thư viện QUIC của họ có thêm HyStart++ bên cạnh CUBIC [[cloudflare-2020-quiche-cubic]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2010 | 1. Khởi đầu | Ra mắt với một nhà cung cấp transit, reverse proxy cài bằng đổi nameserver. | [[cloudflare-2026-500-tbps-16-nam]] |
| 2017 | 3. Quy mô lớn | Các service bắt đầu dời dữ liệu khỏi cluster Postgres dùng chung `cfdb`. | [[cloudflare-2024-migrate-dns-db]] |
| 2017 | 3. Quy mô lớn | Giây nhuận làm DNS server panic; 0,2% query lỗi lúc đỉnh. | [[cloudflare-2017-leap-second-dns]] |
| 2017→2018 | 3. Quy mô lớn | Core dump vô lý mỗi ngày được truy ra lỗi của CPU Broadwell, sửa bằng microcode. | [[cloudflare-2018-loi-cpu-broadwell]] |
| 2017 | 3. Quy mô lớn | Rate limiting ở edge: đếm theo PoP, sliding window xấp xỉ, đếm bất đồng bộ. | [[cloudflare-2017-rate-limiting]] |
| 2018 | 3. Quy mô lớn | Thống kê HTTP từ Postgres và Citus sang ClickHouse, 6 triệu request mỗi giây. | [[cloudflare-2018-http-analytics-clickhouse]] |
| 2020 | 1. Khởi đầu | Bloom filter không vừa L3 cache bị thay bằng hash table; từ hơn hai phút xuống 2,1 giây. | [[cloudflare-2020-bloom-filter-cham]] |
| 2020 | 3. Quy mô lớn | Thử xem conntrack hỏng ra sao khi đầy, trước khi bật. | [[cloudflare-2020-conntrack]] |
| 2020 | 3. Quy mô lớn | quiche có CUBIC và HyStart++. | [[cloudflare-2020-quiche-cubic]] |
| 2021 | 3. Quy mô lớn | Service DNS trên Kubernetes chuyển từ REST sang gRPC. | [[cloudflare-2021-rest-sang-grpc-kubernetes]] |
| 2022 | 3. Quy mô lớn | Quyết định tách dữ liệu DNS (~40% dung lượng `cfdb`); hơn 20 service chuyển sang gRPC API. | [[cloudflare-2024-migrate-dns-db]] |
| 2022 | 3. Quy mô lớn | Messagebus: thư viện, connector và topic tạo bằng pull request để mọi team dùng Kafka. | [[cloudflare-2022-messagebus-kafka]] |
| 2022 | 3. Quy mô lớn | Zone Builder đẩy từng record thay vì cả zone. | [[cloudflare-2022-dns-build-improvement]] |
| 2023 | 3. Quy mô lớn | Liveness check của Kafka consumer đo tiến độ offset, xử lý rebalance. | [[cloudflare-2023-kafka-consumer-restarts]] |
| 2023 | 3. Quy mô lớn | Control plane và analytics gián đoạn gần hai ngày vì một data center mất điện và dependency ẩn vào Kafka, ClickHouse ở đó. | [[cloudflare-2023-su-co-control-plane]] |
| 2023 | 3. Quy mô lớn | Truy packet hỏng trong AF_XDP tới một race ở driver `veth` của kernel, bằng ftrace. | [[cloudflare-2023-af-xdp-race]] |
| 2024 | 3. Quy mô lớn | CDC tự viết, cutover dưới 2 giây sang `dnsdb`; request/giây tăng gấp đôi mà CPU dưới 10%. | [[cloudflare-2024-migrate-dns-db]] |
| 2024 | 3. Quy mô lớn | Vectorize: index IVF + PQ trên R2, WAL trong Durable Object, đổi phiên bản bằng root manifest. | [[cloudflare-2024-vectorize]] |
| 2025 | 3. Quy mô lớn | Incident dashboard/API: vòng lặp useEffect + deploy Tenant Service; thêm jitter, Argo Rollouts. | [[cloudflare-2025-outage-dashboard-api]] |
| 2025 | 4. Điều chỉnh | Workers KV: sau incident nhà cung cấp 12/6, thêm backend riêng (distributed DB + R2), ghi đua hai bên, đối soát ba lớp. | [[cloudflare-2025-workers-kv-thiet-ke-lai]] |
| 2025 | 3. Quy mô lớn | Outage 18/11: file feature sinh tự động to gấp đôi, lan toàn network, proxy panic; khôi phục hết sau gần sáu giờ. | [[cloudflare-2025-outage-18-11-feature-file]] |
| 2025 | 3. Quy mô lớn | Outage 5/12: killswitch qua config toàn cục chạm lỗi nil trong proxy cũ; khoảng 28% traffic HTTP, 25 phút. | [[cloudflare-2025-outage-5-12-killswitch]] |
| 2025 | 3. Quy mô lớn | Audit log ghi tự động tại API Gateway; độ phủ từ 75% lên 95%. | [[cloudflare-2025-audit-log-tu-dong]] |
| 2026 | 3. Quy mô lớn | 500 Tbps ở hơn 330 thành phố; chống DDoS tự động bằng XDP/eBPF trên mọi server (chặn 31,4 Tbps năm 2025). | [[cloudflare-2026-500-tbps-16-nam]] |
| 2026 | 3. Quy mô lớn | Incident DNSSEC của .de: serve stale cầm cự, tắt xác thực riêng cho .de sau gần 3 giờ. | [[cloudflare-2026-dnssec-de-tld]] |
| 2026 | 3. Quy mô lớn | Security Insights tăng throughput quét hơn 10 lần: consumer Kafka theo lô, làn nhanh/chậm, UNNEST/COPY, API active-passive theo DB, scheduler có jitter và rate limit thích ứng. | [[cloudflare-2026-scaling-security-scans]] |
| 2026 | 3. Quy mô lớn | Workflows V2: bỏ singleton Account làm hot spot, SousChef + Gatekeeper (slot, batch mỗi giây), migrate không downtime. | [[cloudflare-2026-workflows-v2]] |
| 2026 | 4. Điều chỉnh | (Thử nghiệm) vinext: cài lại API Next.js trên Vite bằng AI trong một tuần; pre-render theo traffic thật. | [[cloudflare-2026-vinext-nextjs-bang-ai]] |
| 2026 | 4. Điều chỉnh | Server thế hệ 13: gấp đôi core, chạy trên proxy viết lại bằng Rust. | [[cloudflare-2026-gen13-servers]] |

## Concept liên quan
- [[api-gateway-va-bff]]
- [[audit-log-va-compliance]]
- [[batching-va-round-trip]]
- [[cache-va-invalidation]]
- [[cdn-va-edge]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[coding-agent-trong-engineering]]
- [[counter-va-aggregation-gan-dung]]
- [[deploy-va-release-an-toan]]
- [[dns-va-network]]
- [[do-tin-cay-va-multi-region]]
- [[doi-ngon-ngu-va-runtime]]
- [[dong-ho-va-thoi-gian]]
- [[event-driven-va-message-queue]]
- [[failover-va-replica]]
- [[feature-flag-va-dynamic-config]]
- [[hardware-failure-va-data-corruption]]
- [[he-thong-do-tre-thap]]
- [[hot-partition-va-thundering-herd]]
- [[job-queue-va-workflow]]
- [[kien-truc-frontend]]
- [[load-shedding-va-backpressure]]
- [[migration-khong-downtime]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-noi-bo-cho-service]]
- [[olap-va-query-engine]]
- [[pipeline-du-lieu-va-analytics]]
- [[rpc-va-schema-evolution]]
- [[sharding-va-tach-database]]
- [[su-co-va-postmortem]]
- [[transport-protocol]]
- [[vector-search-va-index-ann]]
- [[xac-thuc-va-phan-quyen]]
