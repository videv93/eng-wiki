---
type: "company"
name: "Dropbox"
years: "2014–2026"
sources: 39
---
# Dropbox

## Mạch tiến hoá
Dropbox luôn là hybrid: metadata ở data center riêng, nội dung file trên S3. Ở ~500 PB họ tự xây Magic Pocket, theo Dropbox vì hiệu năng và unit economics [[dropbox-2016-magic-pocket]]. Cái giá kèm theo là phải tự dựng cả backbone và edge network [[dropbox-2017-backbone-network]]. Đổi lại là những tối ưu không có trên cloud: chuyển sang ổ SMR mật độ cao (90% fleet năm 2023, điện năng/TB giảm 5–6 lần) [[dropbox-2023-smr-storage]], và bỏ SSD cache khi chính nó thành bottleneck và shared point of failure [[dropbox-2022-magic-pocket-bo-ssd-cache]]. Mạch chung: **mật độ tăng thì bottleneck dời chỗ**. Năm 2021 Dropbox mô tả quy trình xử lý incident để giữ mục tiêu 99,95%: tự khai báo SEV, chuẩn hoá on-call, và loại bỏ các kịch bản phục hồi lâu hơn 20 phút [[dropbox-2021-incident-management]]. Năm 2022 họ ra thế hệ phần cứng tự thiết kế thứ 6, giữ chỉ bốn loại máy đa dụng thay vì cấu hình riêng cho từng service [[dropbox-2022-phan-cung-the-he-6]]. Năm 2022, một đợt phishing lấy được quyền vào một GitHub organization và 130 repo, dẫn tới việc chuyển toàn bộ sang WebAuthn [[dropbox-2022-su-co-phishing]]. Năm 2023, một tích hợp với vendor kiểm link độc làm lộ URL người dùng cho khách khác của vendor, khiến Dropbox chuyển sang phát hiện bằng tín hiệu hành vi [[dropbox-2023-vendor-kiem-link-doc]]. Năm 2025, feature store cho ranking của Dash ghép Feast với kho tương thích DynamoDB tự làm, và viết lại đường phục vụ bằng Go vì GIL của Python [[dropbox-2025-feature-store-dash]]. Năm 2021, search ảnh theo nội dung được làm thưa để chạy trên chính search engine sẵn có thay vì dựng kho vector riêng [[dropbox-2021-image-search]]. Ở metadata layer, Edgestore thêm transaction chéo shard bằng 2PC (2018) [[dropbox-2018-cross-shard-transactions]] rồi cache nhất quán Chrono (2024) [[dropbox-2024-chrono-metadata-cache]]; ở application layer, monolith Python không bị tách thành service tự vận hành mà thành nền tảng managed Atlas [[dropbox-2021-atlas-python-monolith]], chạy trên edge đã chuyển sang Envoy [[dropbox-2020-nginx-sang-envoy]]. Khoảng 2018–2019, khi monolith được tách, mọi service nói chuyện qua Courier, framework gRPC đặt sẵn deadline và chống quá tải [[dropbox-2019-courier-grpc]]; Magic Pocket thêm tier lạnh giảm 25% đĩa mà vẫn giữ các region độc lập [[dropbox-2019-magic-pocket-cold-storage]]; còn app desktop đổi sang Python 3 bằng cách chạy hai runtime song song [[dropbox-2018-migrate-python-3]]. Các bài cũ hơn kể nền móng: tháng 1/2014 một script nâng OS cài lại cả cặp master-replica đang chạy và việc khôi phục từ backup kéo dài gần hai ngày, dẫn tới kiểm trạng thái ngay trên máy đích [[dropbox-2014-outage-post-mortem]]. Bandaid, service proxy tự viết bằng Go, dùng queue LIFO trong user-space và canary theo trọng số (2018) [[dropbox-2018-bandaid-service-proxy]], rồi load balancing theo utilization do backend tự báo (2019) [[dropbox-2019-bandaid-load-balancing]]. Năm 2019 đội Jetstream tự động tìm biên throughput của Kafka [[dropbox-2019-kafka-throughput-limit]], và đội desktop kể cách chuyển hơn 1 triệu dòng Python sang Python 3 mà vẫn phát bản Python 2 [[dropbox-2019-python-3-tang-dan]]. Về config, bài năm 2017 kể Stormcrow, hệ feature gate đẩy config thành file tới mọi server để không phải hỏi database [[dropbox-2017-stormcrow-feature-gate]]. Sync engine trên desktop được viết lại từ 2016 tới 2020 vì data model cũ không có ID cho file [[dropbox-2020-viet-lai-sync-engine]], kèm hệ test ngẫu nhiên tái hiện được từ một seed [[dropbox-2020-test-sync-engine]]. Cùng đợt đó, file được nén bằng một biến thể Brotli trước khi sync [[dropbox-2020-broccoli]]. Để giữ dữ liệu trong Magic Pocket, năm 2016 hơn nửa tải đĩa dành cho việc tự kiểm tra [[dropbox-2016-pocket-watch]]. Ở Dropbox Passwords, bản gộp theo timestamp bị thay bằng three-way merge vì giờ của thiết bị lệch [[dropbox-2022-clock-skew-passwords]]. Năm 2024, Nautilus có thêm semantic search [[dropbox-2024-chon-model-semantic-search]]. Năm 2022, Dropbox kể về Panda, lớp key-value có transaction chấm dứt việc tách đôi mọi máy khi hết chỗ [[dropbox-2022-panda]]. Cũng năm 2016, Dropbox kể cách Magic Pocket đặt block, bucket và volume, và tránh consensus phân tán tới mức có thể [[dropbox-2016-ben-trong-magic-pocket]]. Năm 2018, Magic Pocket nhận đĩa SMR chỉ ghi tuần tự, nhờ block vốn bất biến [[dropbox-2018-smr-magic-pocket]]. Năm 2026, một service mới lấp volume chưa tới 5% buộc Dropbox chia compaction thành ba kiểu [[dropbox-2026-compaction-magic-pocket]]. Về edge, từ 2014 tới 2016 Dropbox đi từ 5 lên 14 PoP [[dropbox-2017-edge-network]], rồi tới 2018 thì bài toán khó chuyển sang chọn PoP nào cho user [[dropbox-2018-traffic-infrastructure]]. Trong data center, năm 2019 Dropbox thay router chassis bằng fabric bốn plane [[dropbox-2019-data-center-fabric]]. Ở transport layer, Dropbox thử BBRv2 (2019) [[dropbox-2019-bbrv2-edge]], cùng Microsoft lần lỗi upload chậm trên Windows (2021) [[dropbox-2021-upload-windows-tcp]], và đo HTTP/3 trên user thật trước khi đầu tư (2023) [[dropbox-2023-http3-search]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2008 | 1. Khởi đầu | Ra mắt; nội dung file trên Amazon S3, metadata ở data center riêng. | [[dropbox-2016-magic-pocket]] |
| 2013 | 3. Quy mô lớn | Bắt đầu Magic Pocket sau một prototype để hiểu workload. | [[dropbox-2016-magic-pocket]] |
| 2014 | 3. Quy mô lớn | Script nâng OS cài lại cả cặp master-replica đang chạy; khôi phục từ backup mất gần hai ngày; thêm kiểm trạng thái tại máy và replay binlog song song. | [[dropbox-2014-outage-post-mortem]] |
| 2015 | 3. Quy mô lớn | Dark launch (8/2014) → phục vụ in-house (2/2015) → 90% dữ liệu in-house (10/2015), không mất dữ liệu. | [[dropbox-2016-magic-pocket]] |
| 2015→2019 | 4. Điều chỉnh | Python 2 → 3 cho app desktop: Hack Week 2015/2016, CI chế độ Python 3, bật dần test và mypy, code chạy cả hai, giai đoạn lai khoảng 7 tháng (bài 2/2019). | [[dropbox-2019-python-3-tang-dan]] |
| 2016→2020 | 4. Điều chỉnh | Viết lại sync engine bằng Rust trong bốn năm vì data model cũ không có ID cho file. | [[dropbox-2020-viet-lai-sync-engine]] |
| 2016 | 3. Quy mô lớn | Magic Pocket chạy sáu verifier liên tục, chiếm hơn 50% tải đĩa và database. | [[dropbox-2016-pocket-watch]] |
| 2016 | 3. Quy mô lớn | Bên trong Magic Pocket: block bất biến, index trên MySQL chia shard, Master điều phối sửa chữa. | [[dropbox-2016-ben-trong-magic-pocket]] |
| 2016 | 3. Quy mô lớn | 14 PoP tự dựng, edge proxy kết thúc TLS gần user. | [[dropbox-2017-edge-network]] |
| 2017 | 3. Quy mô lớn | Backbone riêng: IS-IS, full mesh iBGP theo vùng, MPLS-TE, QoS 4 lớp, network 2 tầng, dark fiber; WAN lên 100G (6/2017, +~300% dung lượng). | [[dropbox-2017-backbone-network]] |
| 2017 | 3. Quy mô lớn | Stormcrow: feature gate cho mọi hệ, đẩy file JSON tới mọi server, thay đổi ra production trong 10 phút. | [[dropbox-2017-stormcrow-feature-gate]] |
| 2018 | 3. Quy mô lớn | Dùng ổ SMR mật độ cao (2019 ~25% fleet; 2023 ~90%). | [[dropbox-2023-smr-storage]] |
| 2018 | 3. Quy mô lớn | Edgestore: transaction chéo shard bằng 2PC có transaction record ngoài, staging copy-on-write; kiểm bằng harness đồ thị thứ tự và shadow run trên production. | [[dropbox-2018-cross-shard-transactions]] |
| 2018 | 4. Điều chỉnh | App desktop Python 2 → 3: bỏ freezer, nhúng runtime, ship hai runtime song song chọn bằng feature gate; 7 tháng mở dần tới mọi bản cài. | [[dropbox-2018-migrate-python-3]] |
| 2018 | 3. Quy mô lớn | Bandaid (Go): service proxy với queue LIFO user-space, worker pool cố định, canary theo trọng số, nhiều thuật toán LB, retry loại host đã thử. | [[dropbox-2018-bandaid-service-proxy]] |
| 2018 | 3. Quy mô lớn | Magic Pocket chuyển sang đĩa SMR, bỏ filesystem, dùng SSD đón ghi. | [[dropbox-2018-smr-magic-pocket]] |
| 2018 | 3. Quy mô lớn | 20 PoP; thử chọn PoP bằng số đo từ desktop client. | [[dropbox-2018-traffic-infrastructure]] |
| 2019 | 3. Quy mô lớn | Courier: RPC framework trên gRPC với mTLS, deadline bắt buộc, queue LIFO giới hạn thời gian; migrate bằng đóng băng RPC cũ + interface chung. | [[dropbox-2019-courier-grpc]] |
| 2019 | 3. Quy mô lớn | Cold tier của Magic Pocket: fragment + XOR trải 3 region thay bản đầy đủ ở 2 region, giảm 25% đĩa; huỷ thiết kế erasure code toàn cục sau 9 tháng. | [[dropbox-2019-magic-pocket-cold-storage]] |
| 2019 | 3. Quy mô lớn | Kafka: test tự động tìm biên throughput bằng binary search, khoảng 60 MB/s/broker, cấp 50 MB/s để chịu 20% broker offline. | [[dropbox-2019-kafka-throughput-limit]] |
| 2019 | 3. Quy mô lớn | Bandaid LB dùng utilization do backend gắn vào response + lỗi gần đây + decay; tải giữa backend đều hơn. | [[dropbox-2019-bandaid-load-balancing]] |
| 2019 | 3. Quy mô lớn | Network data center: fabric bốn plane thay bốn router chassis. | [[dropbox-2019-data-center-fabric]] |
| 2019 | 3. Quy mô lớn | Thử BBRv2 trên một PoP thật, so với BBRv1 và CUBIC. | [[dropbox-2019-bbrv2-edge]] |
| 2020 | 4. Điều chỉnh | Edge proxy Nginx → Envoy: control plane xDS, cấu hình protobuf, giải phóng tới 60% server; chuyển dần bằng DNS. | [[dropbox-2020-nginx-sang-envoy]] |
| 2020 | 4. Điều chỉnh | Atlas: monolith Python Metaserver thành nền tảng managed, mỗi Atlasservlet một cluster có canary/autoscale tự động; hơn 25% traffic năm 2021 (bài 3/2021). | [[dropbox-2021-atlas-python-monolith]] |
| 2020 | 4. Điều chỉnh | Test sync engine bằng mô phỏng ngẫu nhiên tái hiện được từ seed, hàng chục triệu lượt mỗi đêm. | [[dropbox-2020-test-sync-engine]] |
| 2020 | 4. Điều chỉnh | Broccoli: Brotli nén song song trước khi sync; upload p50 nhanh hơn khoảng 35%. | [[dropbox-2020-broccoli]] |
| 2020→2022 | 2. Tăng trưởng | Dropbox Passwords chuyển từ so timestamp sang three-way merge vì giờ của thiết bị lệch. | [[dropbox-2022-clock-skew-passwords]] |
| 2021 | 3. Quy mô lớn | Quy trình SEV: tự khai báo incident availability, kiểm tra on-call bắt buộc, luật 20 phút cho kịch bản phục hồi. | [[dropbox-2021-incident-management]] |
| 2021 | 3. Quy mô lớn | Search ảnh theo nội dung: vector theo lớp của classifier + word vector, làm thưa (top 10/top 50) để chạy trên inverted index của Nautilus; index mỗi ảnh khoảng 500 byte. | [[dropbox-2021-image-search]] |
| 2021 | 3. Quy mô lớn | Upload chậm trên Windows vì NIC đảo thứ tự packet. | [[dropbox-2021-upload-windows-tcp]] |
| 2022 | 4. Điều chỉnh | Bỏ SSD write cache khỏi Magic Pocket (sau incident nhiều SSD hỏng cùng lúc đầu 2020); throughput ghi +15–20%. | [[dropbox-2022-magic-pocket-bo-ssd-cache]] |
| 2022 | 3. Quy mô lớn | Phần cứng tự thiết kế thế hệ 6: bốn loại máy (storage hơn 2 PB/máy, database, compute 1U, edge) thay vì máy riêng cho 100+ service. | [[dropbox-2022-phan-cung-the-he-6]] |
| 2022 | 3. Quy mô lớn | Phishing giả CircleCI lấy mật khẩu GitHub + OTP khoá phần cứng; mất 130 repo có API key; chuyển sang WebAuthn. | [[dropbox-2022-su-co-phishing]] |
| 2022 | 4. Điều chỉnh | Panda: key-value store có transaction giữa Edgestore và MySQL, dời được từng range. | [[dropbox-2022-panda]] |
| 2023 | 3. Quy mô lớn | SMR: điện năng/TB giảm 5–6 lần; thế hệ 6 cần ít hơn 5 MW và chỉ 1/3 diện tích rack cho mỗi exabyte; chuẩn bị cho HAMR. | [[dropbox-2023-smr-storage]] |
| 2023 | 3. Quy mô lớn | URL trong tài liệu gửi vendor kiểm malware bị lộ cho khách khác của vendor (lỗi tích hợp); dừng gửi, chuyển sang tín hiệu hành vi. | [[dropbox-2023-vendor-kiem-link-doc]] |
| 2023 | 3. Quy mô lớn | Đo HTTP/3 cho search: p95 bớt 21%. | [[dropbox-2023-http3-search]] |
| 2024 | 3. Quy mô lớn | Chrono: cache metadata nhất quán (read-after-write) dựa trên timestamp lần thử ghi, đọc linearizable từ follower; kiểm bằng TLA+. | [[dropbox-2024-chrono-metadata-cache]] |
| 2024 | 3. Quy mô lớn | Semantic search trong Nautilus: chọn embedding model trong 11 ứng viên, hai vector 8 bit mỗi tài liệu. | [[dropbox-2024-chon-model-semantic-search]] |
| 2025 | 4. Điều chỉnh | Feature store cho ranking của Dash: Feast + Dynovault, phục vụ viết lại Python → Go (p95 25–35 ms), batch chỉ ghi bản ghi đã đổi (> 1 giờ → < 5 phút). | [[dropbox-2025-feature-store-dash]] |
| 2026 | 3. Quy mô lớn | Thêm hai kiểu compaction sau khi một service tạo volume gần rỗng. | [[dropbox-2026-compaction-magic-pocket]] |

## Concept liên quan
- [[backup-va-restore]]
- [[bao-mat-ha-tang-va-secret]]
- [[cache-va-invalidation]]
- [[cdn-va-edge]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[compression]]
- [[deploy-va-release-an-toan]]
- [[dns-va-network]]
- [[do-tin-cay-va-multi-region]]
- [[doi-ngon-ngu-va-runtime]]
- [[dong-ho-va-thoi-gian]]
- [[embedded-database-va-local-first]]
- [[event-driven-va-message-queue]]
- [[failover-va-replica]]
- [[feature-flag-va-dynamic-config]]
- [[giao-dich-phan-tan]]
- [[ha-tang-tim-kiem]]
- [[hardware-failure-va-data-corruption]]
- [[he-thong-do-tre-thap]]
- [[hot-partition-va-thundering-herd]]
- [[key-value-store]]
- [[kiem-thu-do-tin-cay]]
- [[load-shedding-va-backpressure]]
- [[load-test-va-capacity]]
- [[migration-khong-downtime]]
- [[monolith-va-microservices]]
- [[nen-tang-ml]]
- [[nen-tang-noi-bo-cho-service]]
- [[object-storage-va-file-system]]
- [[observability-va-monitoring]]
- [[rpc-va-schema-evolution]]
- [[scale-doc-truoc]]
- [[service-mesh-va-load-balancing]]
- [[sharding-va-tach-database]]
- [[storage-engine]]
- [[su-co-va-postmortem]]
- [[thu-nghiem-ab-va-experimentation]]
- [[timeout-va-tail-latency]]
- [[transport-protocol]]
- [[tu-dong-hoa-van-hanh]]
- [[vector-search-va-index-ann]]
- [[xu-ly-su-co-va-on-call]]
