---
type: "company"
name: "Shopify"
years: "2017–2026"
sources: 28
---
# Shopify

## Mạch tiến hoá
Năm 2015 không còn mua được DB to hơn nên Shopify shard, rồi phát hiện thao tác lặp mọi shard làm mất fault isolation. Kiến trúc **pod** (mỗi request chỉ chạm một tập datastore cô lập, Pod Mover dời pod sang DR) ra đời [[shopify-2018-pods]]. Monolith Rails từ 2006, hơn 1.000 developer. Năm 2016 lợi ích của monolith bắt đầu thua tác hại. Họ **loại microservices**, chọn modular monolith: tổ chức lại ~6.000 class theo domain bằng một PR lớn, theo dõi vi phạm bằng Wedge [[shopify-2019-modular-monolith]]. 18 tháng sau, ý tưởng giữ nguyên nhưng gần như mọi chi tiết đã đổi: Wedge → Packwerk, Rails Engines, Sorbet. Họ cũng nhận ra đây chủ yếu là **bài toán con người** (Architecture Guild, mô hình hành vi Fogg) [[shopify-2020-monolith-state]]. Họ chỉ tách service khi có lý do rõ (storefront, vault thẻ). Năm 2025 họ đưa reservation tồn kho từ Redis về MySQL để có ACID, và phát hiện bottleneck thật là connection [[shopify-2026-redis-sang-mysql]]. Cùng năm 2018, Shopify mô tả vai IMOC (trực để điều phối, không để sửa) và bot Spy cho phép chạy thao tác giảm thiểu như failover data center ngay từ kênh incident [[shopify-2018-chatops-incident]]. Ở phía dữ liệu, năm 2022 Shopify chia sẻ cách chạy Airflow đa tenant với hơn 10.000 DAG, trong đó có lịch ngẫu nhiên deterministic để san tải [[shopify-2022-airflow]]. Một refactor đúng đắn từng gây incident vì cache Marshal của monolith chứa tên class; họ chuyển cache sang MessagePack để dữ liệu không hiểu được chỉ thành cache miss [[shopify-2022-cache-khong-marshal-phan-1]] [[shopify-2022-cache-khong-marshal-phan-2]]. Tháng 9/2026, app mobile chuyển từ React Native về native bằng công cụ agent Helix, nơi mỗi lát nhỏ phải qua test hành vi, so ảnh với bản cũ và review đối kháng [[shopify-2026-helix-native-migration]]. Ở mảng data modelling, năm 2017 app Amazon phải lưu order vì hai domain model khác độ chi tiết [[shopify-2017-hai-domain-model-amazon]]; trong warehouse, lịch sử được giữ bằng Type 2 dimensional model [[shopify-2020-type-2-dimensional]] rồi bằng transition table cộng được [[shopify-2022-double-entry-transition-tables]]. Năm 2021 ProxySQL trở thành chỗ can thiệp query lúc có incident, với dry run trước khi bật rule [[shopify-2021-proxysql-query-rules]]. Cùng năm họ kể cách xoá PII: bỏ mapping trong vault thay vì sửa warehouse [[shopify-2021-tokenization-xoa-pii]]. Năm 2020, class Shop hơn 3.000 dòng trong monolith được rút dần bằng strangler fig [[shopify-2020-strangler-fig]]. Đầu 2022, khoảng 600 ứng dụng Ruby được vá dependency confusion bằng công cụ tự mở pull request [[shopify-2022-dependency-confusion]]. Năm 2019, Payment Service chia mỗi request thành bước để retry không trừ tiền hai lần [[shopify-2019-idempotency-graphql]]. Năm 2021, live map ngày BFCM được cứu bằng cách đặt Flink trước hệ streaming cũ [[shopify-2021-live-map-flink]]. Tháng 9/2021, một chứng chỉ gốc hết hạn suýt làm sập toàn bộ, và việc lock deploy sớm đã chặn lại [[shopify-2022-chung-chi-goc-het-han]]. Năm 2019, Shopify đổi backup MySQL sang snapshot đĩa và mỗi ngày restore thử hơn một petabyte [[shopify-2019-mysql-backup-snapshot]]. Năm 2026, Shopify thay engine GraphQL bằng Cardinal, chạy mỗi field một lần cho cả danh sách [[shopify-2026-graphql-breadth-first]]. Sau vụ sập shard tháng 2/2016, Shopify chặn bớt checkout ngay ở Nginx, và học được rằng hỏi lại ngẫu nhiên không phải là xếp hàng [[shopify-2017-checkout-throttle-phan-1]]. Phần 2 kể cách làm queue đó công bằng mà không cần datastore: giờ tới nằm trong cookie, load balancer tự dời một ngưỡng [[shopify-2017-checkout-throttle-phan-2]]. Năm 2021, Shopify kể vì sao job dài phải tự checkpoint khi mỗi ngày deploy khoảng 40 lần [[shopify-2021-background-jobs]]. Năm 2020, Shopify tự xây data catalog Artifact [[shopify-2020-data-discovery]]. Năm 2022, hơn sáu đường traffic vào Shopify được gộp thành một edge [[shopify-2022-mobius-unified-edge]]. Từ 2019, các team dời traffic qua một hệ DNS chung trên hai nhà cung cấp [[shopify-2020-dns-traffic-management]]. Năm 2020, Shopify chỉ ra rằng circuit breaker cấu hình sai thì gần như vô dụng [[shopify-2020-circuit-breaker-cau-hinh-sai]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2015 | 3. Quy mô lớn | Không còn mua được DB to hơn nên shard; thao tác lặp mọi shard làm mất fault isolation. | [[shopify-2018-pods]] |
| 2016 | 3. Quy mô lớn | Monolith lộ rõ vấn đề: code mong manh, CI chậm, người mới cần quá nhiều ngữ cảnh. | [[shopify-2019-modular-monolith]] |
| 2016 | 3. Quy mô lớn | Kiến trúc pod (datastore cô lập, mỗi request một pod), Sorting Hat, Pod Mover (dời pod sang DR trong ~1 phút). | [[shopify-2018-pods]] |
| 2017 | 3. Quy mô lớn | Bắt đầu Componentization: tổ chức lại code theo domain (một PR big-bang); Wedge chấm điểm vi phạm ranh giới. | [[shopify-2019-modular-monolith]] |
| 2017 | 2. Tăng trưởng | App kênh Amazon bỏ constraint không lưu order: cần giữ fulfillment tới khi Amazon xử lý xong acknowledgement và cần order gốc để chia refund theo item. | [[shopify-2017-hai-domain-model-amazon]] |
| 2017 | 3. Quy mô lớn | Throttle checkout bằng leaky bucket trong Nginx và Lua. | [[shopify-2017-checkout-throttle-phan-1]] |
| 2017 | 3. Quy mô lớn | Queue checkout công bằng, không giữ state, bằng một ngưỡng tự chỉnh. | [[shopify-2017-checkout-throttle-phan-2]] |
| 2018 | 3. Quy mô lớn | IMOC theo Incident Command System; bot Spy (ChatOps) gắn incident vào #war-room, chạy failover và deploy lock từ chat. | [[shopify-2018-chatops-incident]] |
| 2019 | 3. Quy mô lớn | Payment Service mới dùng idempotency key và các bước phục hồi có tên. | [[shopify-2019-idempotency-graphql]] |
| 2019 | 3. Quy mô lớn | Backup MySQL bằng snapshot đĩa mỗi 15 phút; RTO từ hơn 6 giờ xuống dưới 30 phút. | [[shopify-2019-mysql-backup-snapshot]] |
| 2019 | 3. Quy mô lớn | Một hệ dời traffic bằng DNS cho hơn 12 team, trên hai nhà cung cấp. | [[shopify-2020-dns-traffic-management]] |
| 2020 | 3. Quy mô lớn | 37 component; Packwerk (phân tích tĩnh trong PR) thay Wedge, áp dụng ~1/3 component; Rails Engines + Sorbet; Architecture Guild ~400 người. | [[shopify-2020-monolith-state]] |
| 2020 | 3. Quy mô lớn | Incident khi deploy refactor: cache Marshal chứa tên class; chuyển cache monolith sang MessagePack có tiền tố phiên bản (khoảng 6 tháng song song). | [[shopify-2022-cache-khong-marshal-phan-1]] |
| 2020 | 3. Quy mô lớn | Type 2 dimensional model cho ngôn ngữ của user, dựng từ event Kafka sau commit bằng PySpark; hướng tiếp theo là binlog. | [[shopify-2020-type-2-dimensional]] |
| 2020 | 3. Quy mô lớn | Rút dần cài đặt khỏi class Shop hơn 3.000 dòng bằng strangler fig. | [[shopify-2020-strangler-fig]] |
| 2020 | 2. Tăng trưởng | Artifact: data catalog tự xây, có lineage. | [[shopify-2020-data-discovery]] |
| 2020 | 3. Quy mô lớn | Công thức tính circuit breaker tốn bao nhiêu công suất khi Redis chết. | [[shopify-2020-circuit-breaker-cau-hinh-sai]] |
| 2021 | 3. Quy mô lớn | Migrate cache: ghi MessagePack, fallback Marshal kèm log, 95% ngay, long tail bằng type packable, rồi bỏ Marshal. | [[shopify-2022-cache-khong-marshal-phan-2]] |
| 2021 | 3. Quy mô lớn | Query rule động trên hàng nghìn ProxySQL: key-value store toàn cục, sidecar, dry run và TTL. | [[shopify-2021-proxysql-query-rules]] |
| 2021 | 3. Quy mô lớn | PII đổi thành token trước khi vào warehouse; xoá một người là xoá mapping trong vault, hơn 500 tỉ mapping. | [[shopify-2021-tokenization-xoa-pii]] |
| 2021 | 3. Quy mô lớn | Live map BFCM: Flink lọc trước để Cricket chỉ xử lý 1% event. | [[shopify-2021-live-map-flink]] |
| 2021 | 3. Quy mô lớn | Chứng chỉ gốc của Let's Encrypt hết hạn làm hỏng kết nối nội bộ; lock deploy giữ monolith sống. | [[shopify-2022-chung-chi-goc-het-han]] |
| 2021 | 4. Điều chỉnh | Job dài tự checkpoint để dừng và chạy tiếp; extension open source. | [[shopify-2021-background-jobs]] |
| 2022 | 3. Quy mô lớn | Airflow đa tenant (hơn 10.000 DAG): NFS thay GCSFuse, giữ metadata 28 ngày, manifest + DAG policy, lịch ngẫu nhiên deterministic, pool và worker riêng. | [[shopify-2022-airflow]] |
| 2022 | 3. Quy mô lớn | Double entry transition table: mỗi lần đổi state thành hai dòng -1/+1 để đếm merchant dùng Shopify Balance bằng phép cộng. | [[shopify-2022-double-entry-transition-tables]] |
| 2022 | 3. Quy mô lớn | Vá dependency confusion cho khoảng 600 ứng dụng Ruby bằng plugin Bundler và CLI trên CI. | [[shopify-2022-dependency-confusion]] |
| 2022 | 3. Quy mô lớn | Möbius: hơn sáu đường vào gộp thành một edge. | [[shopify-2022-mobius-unified-edge]] |
| 2025 | 4. Điều chỉnh | Reservation tồn kho từ Redis về MySQL (`SKIP LOCKED`); bottleneck thật là connection; shadow mode, rollout từng pod. | [[shopify-2026-redis-sang-mysql]] |
| 2026 | 4. Điều chỉnh | Helix: agent viết lại app hơn 300 màn hình từ React Native sang native qua checkpoint và bốn cổng (bài 9/2026). | [[shopify-2026-helix-native-migration]] |
| 2026 | 4. Điều chỉnh | Engine GraphQL Cardinal chạy theo chiều rộng. | [[shopify-2026-graphql-breadth-first]] |

## Concept liên quan
- [[api-design-va-graphql]]
- [[backup-va-restore]]
- [[bao-mat-ha-tang-va-secret]]
- [[batching-va-round-trip]]
- [[cache-va-invalidation]]
- [[cdn-va-edge]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[coding-agent-trong-engineering]]
- [[connection-pooling-va-database-proxy]]
- [[data-quality-va-catalog]]
- [[data-retention-va-xoa-du-lieu]]
- [[deploy-va-release-an-toan]]
- [[deprecation-va-technical-debt]]
- [[dns-va-network]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[giao-dich-phan-tan]]
- [[hot-partition-va-thundering-herd]]
- [[idempotency-va-dedup]]
- [[job-queue-va-workflow]]
- [[kien-truc-frontend]]
- [[ledger-va-doi-soat-tien]]
- [[load-shedding-va-backpressure]]
- [[migration-khong-downtime]]
- [[mo-hinh-hoa-du-lieu]]
- [[monolith-va-microservices]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-noi-bo-cho-service]]
- [[order-inventory-va-reservation]]
- [[pipeline-du-lieu-va-analytics]]
- [[quan-ly-fleet-va-migrate-code]]
- [[scale-doc-truoc]]
- [[service-mesh-va-load-balancing]]
- [[sharding-va-tach-database]]
- [[stream-processing]]
- [[su-co-va-postmortem]]
- [[supply-chain-va-lo-hong]]
- [[timeout-va-tail-latency]]
- [[tu-dong-hoa-van-hanh]]
- [[webhook-va-event-delivery]]
- [[xu-ly-su-co-va-on-call]]
