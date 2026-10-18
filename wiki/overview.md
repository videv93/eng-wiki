---
type: overview
name: Lộ trình từ đơn giản đến phức tạp
---
# Lộ trình: hệ thống tiến hoá từ đơn giản đến phức tạp

Tổng hợp từ 346 nguồn (đã đọc toàn văn) của 95 công ty, 1999–2026. Các giai đoạn dưới đây không phải đường bắt buộc: nhiều công ty dừng lại, đi tắt hoặc quay ngược.

## Giai đoạn 1: Khởi đầu đơn giản
Một app, một database quan hệ, công nghệ quen thuộc. Mục tiêu là đội nhỏ vận hành được.
- Instagram 2011: 3 kỹ sư, 14 triệu user, nguyên tắc "đơn giản, không phát minh lại". [[instagram-2011-what-powers-instagram]]
- Twilio 2014: tách dữ liệu cuộc gọi đang chạy và đã xong, đặt service trước DB rồi mới shard MySQL. [[twilio-2014-thay-data-pipeline]]
- Discord 2015: MongoDB một replica set, chọn cố ý để ra sản phẩm trong 2 tháng, kèm đường thoát. [[discord-2017-billions-messages]]
- Grab 2012: Rails + RDS MySQL trên AWS; dưới 10 kỹ sư vận hành nhờ managed service. [[grab-2017-aws]]
- Facebook 2004: LAMP, mỗi trường đại học một DB; rồi Memcache, TAO, data center riêng. [[meta-2025-tien-hoa-ha-tang]]
- Stack Overflow 2009: hai web server và một SQL Server, khi chạm giới hạn thì nâng RAM; "phần cứng rẻ, lập trình viên đắt". [[stackoverflow-2009-architecture]]
- Medium 2012: một monolith Node.js, module hoá theo loại dữ liệu nên 2018 bóc ra service khá dễ. [[medium-2018-microservice-architecture]]
- GitHub, Slack, Uber đều bắt đầu bằng một monolith + một DB quan hệ. [[github-2021-partitioning-mysql]] [[slack-2020-vitess]] [[uber-2015-soa]]

**Thứ vỡ đầu tiên:** lượng ghi lên một DB và ID không còn duy nhất khi phân tán, xem [[sinh-id-phan-tan]].

## Giai đoạn 2: Tăng trưởng, vắt kiệt từng máy rồi chia dữ liệu
- Scale dọc và tối ưu runtime trước: [[scale-doc-truoc]]
- Thêm cache trước DB, rồi trả giá bằng invalidation và miss đồng loạt: [[cache-va-invalidation]]
- Rồi replica, tách dọc, shard ngang: [[sharding-va-tach-database]]
- Đổi DB khi workload không còn hợp: [[chon-database-theo-workload]]
- Trước khi chia hay đổi DB, kiểm tra planner đang chọn plan dựa trên thống kê gì: một con số `n_distinct` sai có thể biến query 50 ms thành quét cả bảng: [[query-planner-va-hieu-nang-truy-van]]
- Tìm kiếm thành một hệ có trạng thái riêng: index dẫn xuất phải dựng lại được, nhiều backend search gom về một: [[ha-tang-tim-kiem]]
- Chia dữ liệu xong thì gặp tải lệch: [[hot-partition-va-thundering-herd]]
- Trước khi thêm máy, đếm chi phí cố định trên mỗi đơn vị việc (round-trip, fsync, PUT, transaction) và gom lô; khoá giữ qua mạng là trần cứng của dòng nóng: [[batching-va-round-trip]]
- Tách tải phân tích khỏi DB giao dịch: mặt phẳng dữ liệu thứ hai (batch, stream, warehouse/lake) với bài toán riêng về độ tươi, độ đầy đủ và điều phối: [[pipeline-du-lieu-va-analytics]]

## Giai đoạn 3: Quy mô lớn, nhiều team và nhiều vùng
- Tách service vì **tổ chức** nhiều hơn vì traffic: [[monolith-va-microservices]]
- Tách xong phải có "đường ray" chung (contract, RPC, observability): [[nen-tang-noi-bo-cho-service]]
- Đổi ngôn ngữ có phạm vi, không viết lại toàn bộ: [[doi-ngon-ngu-va-runtime]]
- Một sự cố lớn dẫn tới đa vùng: [[do-tin-cay-va-multi-region]]
- Bên trong một cụm: promote replica, RPO, replication không thay backup, active-active hay active-passive: [[failover-va-replica]]
- Bài toán đặc thù của sản phẩm realtime: [[realtime-va-fan-out]]
- Service nói chuyện qua event thay vì gọi nhau: thứ tự, trùng, dead letter, broker dùng chung: [[event-driven-va-message-queue]]
- Dữ liệu bị chia thì giao dịch cũng bị chia; gom lại, để hạ tầng lo, hay để ứng dụng lo: [[giao-dich-phan-tan]]
- Mọi bước trên đều phải làm khi hệ thống đang chạy: [[migration-khong-downtime]]
- Đưa thay đổi lên production mà giới hạn được thiệt hại: [[deploy-va-release-an-toan]]
- Khi cầu vượt cung: rate limit, cắt tải, giảm chất lượng có kiểm soát, worker tự lùi: [[load-shedding-va-backpressure]]
- Để máy tự phát hiện và tự sửa (failover, health check, operator, tự sửa fleet), và giới hạn quyền của nó: [[tu-dong-hoa-van-hanh]]
- Sự cố lớn thường là tổ hợp thay đổi nhỏ + bộ khuếch đại + giới hạn ẩn, và hay là lý do của thay đổi kiến trúc: [[su-co-va-postmortem]]
- Hàng trăm service, hàng trăm người: ai được gọi, ai chỉ huy, lịch trực sinh tự động, ChatOps: [[xu-ly-su-co-va-on-call]]
- Ít SRE, nhiều team: đội reliability đứng ở trung tâm, nhúng vào team hay chia theo mức, và nhân rộng thực hành bằng mặc định: [[mo-hinh-to-chuc-sre]]
- Hệ quan sát thành một hệ phân tán riêng: pipeline log/metric phải đo độ đầy đủ, tách nóng/lạnh, và không được chết cùng hạ tầng nó quan sát: [[observability-va-monitoring]]
- Hoá đơn hạ tầng thành một trục scale riêng; tự xây hay thuê: [[chi-phi-ha-tang]]
- Dữ liệu bền rời khỏi máy xử lý (đĩa qua mạng, storage dùng chung, object storage) để compute co giãn và thay thế mà không chép dữ liệu, đổi lại latency mỗi lần ghi: [[tach-compute-va-storage]]

## Giai đoạn 4: Điều chỉnh, sửa chính những gì đã làm
- Segment gom 140+ service về một và chấp nhận mất cô lập lỗi. [[segment-2018-goodbye-microservices]]
- Uber gom 2.200 microservice thành 70 domain. [[uber-2020-doma]]
- Shopify nhìn lại modular monolith sau 18 tháng: ý tưởng giữ nguyên, chi tiết đổi gần hết. [[shopify-2020-monolith-state]]
- Discord thay Cassandra mà họ từng ca ngợi năm 2017. [[discord-2023-trillions-messages]]
- Twitter thay Gizzard tự xây (2010) bằng Vitess (2023). [[twitter-2023-scale-doc-users-db]]
- Shopify đưa reservation từ Redis về MySQL. [[shopify-2026-redis-sang-mysql]]
- Etsy thay tầng sharding tự xây (2010) bằng Vitess mà không dời dữ liệu. [[etsy-2026-sharding-sang-vitess]]
- Pinterest bỏ feed sinh sẵn, chuyển sang sinh lúc đọc. [[pinterest-2018-kien-truc-feed]]
- Dropbox bỏ SSD cache từng là lựa chọn đúng năm 2017. [[dropbox-2022-magic-pocket-bo-ssd-cache]]
- Zalando bổ sung read API cho kiến trúc "chỉ có event" (2016) vì mỗi team tự dựng bản sao dữ liệu. [[zalando-2025-event-driven-sang-api]]
- LinkedIn gộp ba mid-tier search về một, rồi phải lo cô lập vertical trong service gộp. [[linkedin-2018-search-federation]]

## Mẫu lặp lại xuyên công ty
1. **Giữ engine quen thuộc, thêm một tầng phía trên:** Slack và GitHub (MySQL + Vitess), Figma (Postgres + DBProxy), Instagram (Postgres + shard logic). Lý do chung là chuyên môn vận hành nhiều năm.
2. **Tách logic trước, tách vật lý sau:** GitHub (linter), Figma (PgBouncer rồi view), Instagram (shard logic nhiều hơn máy).
3. **Kiểm chứng bằng traffic thật:** shadow traffic (Grab), đọc kép có diff (Slack, Discord), Scientist (GitHub), shadow reads (Figma).
4. **GC là nhân vật phụ quen thuộc:** Instagram tắt GC; Discord bỏ Go và bỏ Cassandra (JVM) vì GC.
5. **Khoá chia dữ liệu theo thời gian hoặc theo khách hàng sẽ tạo hot spot:** Twitter, Slack, Figma.
6. **Cô lập theo ô để thu nhỏ blast radius:** Shopify pod, Uber subcluster, Grab bulkhead, Netflix 3 zone cùng active.
7. **Một đợt tải đủ lớn sẽ tìm ra nút thắt mới; mật độ tăng thì nút thắt dời chỗ:** Discord 2026, Dropbox SSD/SMR, Shopify (connection, không phải CPU).
8. **Xem lại quyết định cũ:** những gì đúng ở một quy mô hoặc một phiên bản engine có thể sai ở quy mô khác (Shopify, Twitter, Dropbox, Figma 2019 → 2024).
9. **Giữ monolith nhưng tách deploy:** LinkedIn chạy một codebase thành nhiều cụm; Shopify modular monolith. Số người không tự động buộc phải tách service.
10. **Thành phần trên đường đi của mọi request là điểm hỏng chung:** index DB của Etsy, Tenant Context Service của Atlassian, Tenant Service của Cloudflare.
11. **Giải bài toán đơn giản hơn thay vì bài toán đúng 100%:** Monzo bỏ cache invalidation chuẩn và chỉ cắt tải khi quá tải; Atlassian gửi ID thay vì dữ liệu qua kênh realtime để khỏi phân quyền trên kênh. [[monzo-2023-giam-tai-khi-spike]] [[atlassian-2019-jira-event-driven]]
12. **Đổi quy trình trước, đổi nền tảng sau:** GitLab làm CD trên hạ tầng cũ trước khi lên Kubernetes; Allegro dùng đợt dời DC để chuẩn hoá. [[gitlab-2019-hanh-trinh-cicd-kubernetes]] [[allegro-2016-chuyen-data-center-dc5]]
13. **Static stability: data plane phải sống khi control plane chết.** Cùng sự cố AWS us-east-1 năm 2025, PlanetScale và Render chạy tiếp nhờ điều này; Coinbase 2026 thì ngược lại, mất một AZ thành mất cả sàn vì thiếu failover xuyên AZ. [[planetscale-2025-su-co-aws-us-east-1]] [[render-2025-song-sot-su-co-aws]] [[coinbase-2026-postmortem-thang-5]]
14. **Trạng thái kẹt sau khi lỗi đã hết:** kết nối hay pool bắt lấy trạng thái xấu trong lúc bất ổn và giữ nó sau khi gốc đã lành: Railway 2026 (kết nối storage trên mạng quản trị, tunnel sai địa chỉ), Inngest 2026 (PgBouncer hồi sau DB 10 phút), Neon 2025 (IP trong cooldown). Phục hồi cần một bước khẳng định lại trạng thái. [[railway-2026-su-co-us-east]] [[inngest-2026-su-co-thang-9]] [[neon-2025-aws-cni-outage]]
15. **Dự phòng không chạy thường xuyên thì mục:** Cloudflare rút Workers KV về một nhà cung cấp để bớt phức tạp, khi nhà cung cấp đó sập thì hạ tầng và code của backend thứ hai đã không bật lại được; GoCardless có failover tự động chạy tốt hai năm rồi không promote được. Ngược lại, Algolia giữ đường DNS dự phòng ngay trong client. [[cloudflare-2025-workers-kv-thiet-ke-lai]] [[gocardless-2017-incident-postgres]] [[algolia-2015-dns-fallback]]
16. **Năng lực dự phòng phải nằm sẵn, không đợi scale:** Yelp từng "làm chảy" region khoẻ khi failover nên mọi service luôn chạy đủ container cho 2 lần traffic; Atlassian coi headroom theo broker nóng nhất là tính năng độ tin cậy; Redpanda chừa sẵn dung lượng đĩa thu hồi được. Scale lúc khẩn cấp vừa chậm vừa có thể hỏng. [[yelp-2021-failover-strategy]] [[atlassian-2026-streamhub-kinesis-sang-kafka]] [[redpanda-2025-su-co-gcp]]
17. **Các bên cùng thao tác trên một hệ va vào nhau:** hai operator cùng rút máy, hoặc operator làm việc khác giữa lúc automation rolling reboot, làm Kafka thiếu replica (Twitter 2023, sửa bằng một trọng tài chung); Yelp tắt self-healing khi migrate Kafka; Karpenter evict pod lúc Flink đang tự rescale (Zalando); công cụ deploy lấy khoá hạ tầng để không va với autoscaler (Dream11 2022). An toàn đến từ một nơi biết mọi thao tác đang diễn ra, không từ kỷ luật của từng bên. [[twitter-2023-constraint-management]] [[yelp-2022-kafka-on-paasta-phan-2]] [[zalando-2026-chuyen-sang-flink]] [[dream11-2022-oneclick-blue-green]]
18. **Trao quyền cho team, giữ guardrail ở nền tảng:** Monzo cho deploy chỉ với một review nhưng pipeline chặn thao tác sai và phát sẵn metric, alert (2022), và để mỗi team tự trực trên nền tảng định tuyến alert chung (2021); Tinder để mỗi team dựng gateway riêng bằng cấu hình trên một framework chung giữ session và auth (2022). Khi số team tăng, phần chung chuyển từ người duyệt sang công cụ. [[monzo-2022-deploy-100-lan-ngay]] [[monzo-2022-scaling-on-call]] [[tinder-2022-api-gateway]]
19. **Đội reliability đứng ở đâu thay đổi theo tổ chức, nhưng team sở hữu vẫn trực:** Netflix có team trung tâm không sở hữu service, canh KPI kinh doanh và chỉ huy sự cố (2020); Mercari nhúng SRE vào từng team sản phẩm (2021–2022); Booking chia việc theo ba mức hỗ trợ do lãnh đạo sản phẩm chọn theo độ quan trọng, nhưng developer luôn giữ pager (2019). [[netflix-2020-centralized-sre]] [[mercari-2022-embedded-sre]] [[booking-2019-reliability-va-product-team]]
20. **Đổi nền tảng chạy là migration xuyên mọi tầng:** đưa máy Arm vào đội x86 buộc Uber gỡ phụ thuộc vòng giữa công cụ build, CI và nền tảng stateful, rồi chuyển theo tier và zone (2023–2025); chuyển monolith PHP từ VM sang Kubernetes vấp quota của load balancer cloud (Mercari 2022). Điều kiện chung: một artifact chạy được ở cả hai nơi để chuyển dần theo phần trăm. [[uber-2025-arm-bootstrapping]] [[uber-2025-arm-multi-architecture]] [[mercari-2022-embedded-sre]]
21. **Hệ giám sát chung miền lỗi với hệ được giám sát thì tắt đúng lúc cần:** Airbnb 2026 tách metrics platform khỏi cluster và service mesh dùng chung, thêm meta-monitoring và dead man's switch [[airbnb-2026-monitoring-reliably]]; Upstash giám sát từ bên ngoài, mỗi replica một check [[upstash-2026-uptime-monitoring]]; cùng ý với mẫu 13 (control plane chết thì data plane vẫn phải sống), mà WarpStream 2026 áp vào đường ghi [[warpstream-2026-delayed-sequencing]].
22. **Đổi mặc định ở nền tảng, kèm lối thoát có kiểm soát:** Slack 2023 bật IMDSv2 trong module Terraform chung với danh sách account ngoại lệ co dần, dùng cùng danh sách cho policy chặn [[slack-2023-migrate-imdsv2]]; Achievers 2022 sinh dashboard và alert mặc định cho mọi service, team tắt hay tuỳ biến được [[achievers-2022-observability-phan-2]]; Notion 2026 đưa đánh đổi spot/on-demand ra thành vài mức có tên [[notion-2026-spark-kubernetes-chi-phi]]; Amazon Apollo (2014) gói logic deploy an toàn vào một dịch vụ chung [[amazon-2014-apollo-deployment]].
23. **Một cơ chế làm hai việc thì kẹt khi một việc tăng:** GitHub 2026 dùng cùng bản sao đầy đủ cho độ bền và cho đọc, nên thêm replica để đỡ đọc làm push chậm đi, và tách storage khỏi compute [[github-2026-git-cho-agent]]; LinkedIn 2014 dựng index tăng dần nên không dựng lại được, và tách index offline bất biến khỏi lớp cập nhật [[linkedin-2014-galene]]; Chubby (2006) được thiết kế làm khoá nhưng thành name service, phải thêm đường chuyên cho tra tên [[google-2006-chubby]].
24. **Dữ liệu dẫn xuất chỉ cần luồng cập nhật "đủ tốt" nếu dựng lại hay đối chiếu được:** Instagram 2015 chấp nhận mất sự kiện trên Firehose vì có base build từ snapshot [[instagram-2015-search-unicorn]]; Allegro 2024 chọn batch idempotent và so số dòng thay vì CDC [[allegro-2024-db-sang-data-warehouse]]; Instacart 2023 làm mới theo lượt search nhưng vẫn quét toàn bộ định kỳ [[instacart-2023-item-availability-kien-truc]]; Meta 2026 so checksum trong suốt migration ingest [[meta-2026-migrate-data-ingestion]].

25. **Chờ tín hiệu thật thay vì đoán giờ:** Render 2026 bỏ việc chạy dbt hai, ba lần mỗi ngày bằng cách chờ một dòng sentinel do job nguồn ghi [[render-2026-workflows-data-pipeline]]; Grab 2026 cho test chất lượng dữ liệu chạy khi nhận event "pipeline xong" thay vì cron chép tay kèm offset, nên bớt alert nhiễu và DPI báo sai [[grab-2026-data-mesh-certification]]; cùng họ với lịch ngẫu nhiên tất định của Shopify 2022 (đừng để mọi thứ phụ thuộc vào cùng một mốc giờ) [[shopify-2022-airflow]]. Pipeline nối bằng khoảng thời gian vừa chạy thừa vừa khó gỡ lỗi.
26. **Trần ghi nằm ở chỗ ít ai nhìn:** replication đơn luồng giới hạn master ở khoảng một core, và parallel replication chỉ nâng 1,3 đến 3,8 lần (Booking 2015–2016) [[booking-2015-parallel-replication-benchmark]] [[booking-2016-optimistic-parallel-replication]]; mỗi index là một lần ghi WAL nữa trên mọi dòng (Tiger Data 2026) [[tigerdata-2026-chi-phi-mot-insert]]; hệ đồng thuận thêm node là ghi chậm đi (etcd 2017) [[etcd-2017-trien-khai-tren-aws]].
27. **Chi phí cố định mỗi thao tác thắng chi phí của việc thật:** Cloudflare 2026 ghi kết quả quét từng dòng, có lần nửa triệu round-trip trong một lời gọi API, đổi sang `UNNEST`/`COPY` [[cloudflare-2026-scaling-security-scans]]; TigerBeetle 2024 cho rằng row lock giữ qua round-trip làm database đa dụng không scale được ghi sổ kép [[tigerbeetle-2024-transaction-processing]]; Redis 2026 dời cả slot thay vì từng key, nhanh tới 30 lần [[redis-2026-atomic-slot-migration]]. Tổng hợp ở [[batching-va-round-trip]].
## Các phản ví dụ nên đọc sớm
- LinkedIn: monolith API 400+ kỹ sư, cô lập lỗi bằng nhiều cụm chứ không bằng microservices. [[linkedin-2017-multi-cluster-monolith]]
- Stack Overflow: monolith, 209 triệu request/ngày, thực tế chỉ cần 1 web server, nhưng mọi thứ đều dư thừa. [[stackoverflow-2016-architecture]] Lựa chọn scale up có từ 2009. [[stackoverflow-2009-architecture]]
- WhatsApp: một máy 2,28 triệu kết nối. [[whatsapp-2012-2-trieu-ket-noi]]
- Zerodha: một cặp master-replica Postgres chứa hàng tỷ dòng trong nhiều năm; tới gần 20 TB mới shard, và shard theo năm tài chính bằng `postgres_fdw` trong dưới hai giờ. [[zerodha-2021-working-with-postgresql]]
- TigerBeetle (nhà cung cấp): lập luận rằng với OLTP có tranh chấp, scale dọc phần nóng thắng sharding. [[tigerbeetle-2026-trillion-transactions]]

## Thứ tự đọc gợi ý cho SWE
1. [[instagram-2011-what-powers-instagram]] → [[instagram-2011-sharding-ids]] → [[twitter-2010-snowflake]]
2. [[twilio-2014-thay-data-pipeline]] → [[notion-2021-shard-postgres]] → [[figma-2023-db-growing-pains]] → [[figma-2024-horizontal-sharding]] → [[github-2021-partitioning-mysql]] → [[slack-2020-vitess]]
3. [[discord-2017-billions-messages]] → [[discord-2023-trillions-messages]] (cùng một bài toán qua 6 năm)
4. [[uber-2015-soa]] → [[segment-2018-goodbye-microservices]] → [[shopify-2019-modular-monolith]] → [[shopify-2020-monolith-state]] → [[uber-2020-doma]]
5. [[stackoverflow-2016-architecture]] (để cân bằng lại) → [[stackoverflow-2023-teams-len-azure]]
6. Độ tin cậy: [[netflix-2011-bai-hoc-aws-outage]] → [[quora-2016-chiu-tham-hoa]] → [[instagram-2015-multi-datacenter]] → [[shopify-2018-pods]] → [[grab-2019-bulkhead-fallback]] → [[discord-2026-voice-outage]]
7. Chi phí: [[segment-2017-dynamodb-trieu-do]] → [[dropbox-2016-magic-pocket]] → [[dropbox-2023-smr-storage]] → [[grab-2025-counter-service-rust]]
8. Migration: [[zalando-2021-parallel-run]] → [[wix-2021-3-cach-migrate-db]] → [[cloudflare-2024-migrate-dns-db]] → [[etsy-2026-sharding-sang-vitess]] → [[meta-2026-migrate-data-ingestion]]
9. Postmortem (tổng hợp ở [[su-co-va-postmortem]]): [[gocardless-2017-incident-postgres]] → [[canva-2024-su-co-api-gateway]] → [[planetscale-2025-su-co-aws-us-east-1]] → [[coinbase-2026-postmortem-thang-5]] → [[cloudflare-2025-outage-dashboard-api]] → [[discord-2026-voice-outage]] → [[neon-2026-cai-thien-do-tin-cay]] (cách viết postmortem)
10. Một hệ thống kể từ đầu tới cuối (hồi ký Ele.me 2012–2016): [[eleme-2020-tien-hoa-he-thong-giao-dich]] → [[eleme-2020-giao-dich-phan-2]] → [[eleme-2020-giao-dich-phan-3]] → [[eleme-2020-giao-dich-phan-4]] → [[eleme-2020-giao-dich-phan-5]] → [[eleme-2020-giao-dich-phan-6]]
11. Đa region và RPO (cơ chế failover tổng hợp ở [[failover-va-replica]]): [[goldmansachs-2021-multi-region-rds-aurora]] (active/passive) → [[warpstream-2025-chiu-su-co-region]] (quorum, RPO=0) → [[coinbase-2026-postmortem-thang-5]] (khi co-location gặp mất AZ)
12. Giao dịch xuyên service: [[wix-2015-mysql-thay-nosql]] → [[notion-2021-shard-postgres]] → [[mercari-2019-giao-dich-thanh-toan]] → [[ebay-2019-grit-giao-dich-phan-tan]] → [[shopify-2026-redis-sang-mysql]]
13. Scale một cụm Kubernetes: [[openai-2018-kubernetes-2500-node]] → [[openai-2021-kubernetes-7500-node]] → [[uber-2025-compute-len-kubernetes]]
14. Giảm cầu khi quá tải (tổng hợp ở [[load-shedding-va-backpressure]]): [[netflix-2011-bai-hoc-aws-outage]] → [[grab-2019-bulkhead-fallback]] → [[monzo-2023-giam-tai-khi-spike]] → [[zalando-2025-query-tu-dos-search]] → [[airbnb-2026-adaptive-traffic-kv-store]] → [[canva-2026-worker-backpressure]] → [[salesforce-2026-load-shedding-tier-0]] → [[atlassian-2026-events-rail-webhook]]
15. Kafka từ queue tới nền tảng (tổng hợp ở [[event-driven-va-message-queue]]): [[eleme-2020-giao-dich-phan-2]] → [[tinder-2019-geosharding-consistency]] → [[ebay-2020-kafka-dr]] → [[monzo-2024-queue-tren-kafka]] → [[yelp-2021-kafka-on-paasta-phan-1]] → [[yelp-2022-kafka-on-paasta-phan-2]] → [[atlassian-2026-streamhub-kinesis-sang-kafka]] → [[line-2026-e2ee-kafka]]
16. Viết consumer cho đúng (tổng hợp ở [[event-driven-va-message-queue]]): [[wix-2020-6-event-driven-patterns-phan-1]] → [[wix-2020-6-event-driven-patterns-phan-2]] → [[doximity-2022-ruby-kafka]] → [[trivago-2026-kafka-consumer-chi-phi]] → [[notion-2026-dlq-explorer]]
17. Cùng một ngày sự cố (12/6/2025): [[cloudflare-2025-workers-kv-thiet-ke-lai]] (rút dự phòng rồi mất nhà cung cấp còn lại) ↔ [[redpanda-2025-su-co-gcp]] (không có dependency ngoài cluster)
18. Tự động hoá vận hành (tổng hợp ở [[tu-dong-hoa-van-hanh]]): [[gocardless-2017-incident-postgres]] (automation không chạy) → [[twilio-2017-ratequeue]] (chaos mỗi 4 giờ) → [[openai-2018-kubernetes-2500-node]] (autoscaler xoá hết worker) → [[monzo-2020-autoscaling]] (evict không giới hạn) → [[pinterest-2021-ads-streaming-ha]] (chuyển pipeline có hysteresis) → [[stripe-2026-tu-sua-fleet-database]] (tìm đường trên đồ thị trạng thái)
19. Migration online trong chính kho dữ liệu: [[gocardless-2015-postgres-migration-khong-downtime]] → [[gocardless-2020-postgres-migration-rails]] (khoá DDL) → [[instacart-2020-logical-replica-tu-snapshot]] (snapshot + phát lại) → [[atlassian-2026-opensearch-aosc]] (resharding OpenSearch) → [[github-2026-search-ha-ghes]] (đổi kiến trúc replication của bản tự host)
20. Failover của một cụm (tổng hợp ở [[failover-va-replica]]): [[meta-2014-mysql-gtid]] (GTID làm promote tự động được) → [[gocardless-2017-incident-postgres]] (automation không promote) → [[vitess-2022-vtorc]] (orchestrator dùng shard lock) → [[upstash-2026-redis-khi-mat-az]] (từ chối promote bản thiếu) → [[vitess-2026-emergency-reparent]] (không chờ bản không thể thắng, split-brain do người chọn)
21. Cache khi hỏng (tổng hợp ở [[cache-va-invalidation]]): [[railway-2026-su-co-cache-du-lieu-user]] (cache nhầm, lộ dữ liệu giữa user) → [[cloudflare-2026-dnssec-de-tld]] (serve stale cứu khi nguồn lỗi) → [[zerodha-2021-working-with-postgresql]] (Postgres làm hot cache, xoá mỗi đêm)
22. Bỏ hay giữ failover chéo region: [[capitalone-2021-dynamodb-resiliency]] (đổi sang active-active để khỏi failover) ↔ [[render-2024-ha-postgresql]] (giữ single-primary, failover nhanh và chạy thường xuyên)
23. Quy trình xử lý sự cố khi tổ chức lớn lên (tổng hợp ở [[xu-ly-su-co-va-on-call]]): [[booking-2017-incidents-day-after]] (escalations are cheap) → [[shopify-2018-chatops-incident]] (IMOC, ChatOps) → [[linkedin-2018-project-star-on-call]] (lịch trực tự động) → [[monzo-2022-scaling-on-call]] (team tự trực) → [[dropbox-2021-incident-management]] (ngân sách 21 phút, tự khai báo SEV, luật 20 phút) → [[upstash-2026-uptime-monitoring]] (giám sát từ phía khách, định nghĩa "xong"); đọc thêm ba mô hình đặt SRE: [[booking-2019-reliability-va-product-team]] (mức hỗ trợ) ↔ [[netflix-2020-centralized-sre]] (trung tâm) ↔ [[mercari-2022-embedded-sre]] (nhúng), và [[zalando-2023-incident-playbooks]] (playbook giảm cấp duyệt trước)
24. Fan-out khi ghi hay khi đọc: [[soundcloud-2014-roshi]] (fan-in on read, dữ liệu vừa RAM) ↔ [[pinterest-2018-kien-truc-feed]]
25. Chuyển hệ có trạng thái gắn với nơi chạy: [[coinbase-2026-temporal-cloud]] (workflow Temporal: drain and switch hoặc dual workers) ↔ [[line-2026-flava-dbaas]] (database: dump, replication hay CDC)
26. Tải do chính hệ thống tạo ra: [[canva-2026-session-revocations]] (mỗi lần deploy hàng trăm pod cùng nạp cache từ MySQL) ↔ [[gitlab-2019-tyranny-of-the-clock]] (job định kỳ cùng chạy đầu phút) ↔ [[medium-2020-email-digest]] (bỏ việc vô ích làm tải dồn cụm mỗi 10 phút)
27. Migration bằng proxy ở giữa: [[warpstream-2026-orbit-kafka-migration]] (producer trỏ sang hệ mới trước, cutover từng topic) ↔ [[coinbase-2026-temporal-cloud]] (drain and switch)
28. Đổi kiến trúc CPU cho hàng nghìn service: [[uber-2025-arm-bootstrapping]] (gỡ phụ thuộc vòng, ảnh đa kiến trúc) → [[uber-2025-arm-multi-architecture]] (chuyển theo tier, zone, goal-state)
29. Sao chép giữa region cho streaming: [[redpanda-2026-shadow-linking]] (bất đồng bộ, giữ offset) ↔ [[redpanda-2026-stretch-cluster]] (một cụm Raft, RPO = 0)
30. Một công ty qua hai mốc: [[stackoverflow-2009-architecture]] → [[stackoverflow-2016-architecture]] (scale up suốt 7 năm); [[medium-2018-microservice-architecture]] → [[medium-2020-email-digest]] (tách service, rồi phụ thuộc vào service của team khác)
31. Hạ tầng quan sát (tổng hợp ở [[observability-va-monitoring]]): [[salesforce-2017-log-pipeline]] (đo độ đầy đủ pipeline log) → [[miro-2020-prometheus-ha]] (HA cho Prometheus, lưu dài hạn rẻ) → [[airbnb-2026-monitoring-reliably]] (gỡ phụ thuộc vòng) → [[meta-2025-drp-root-cause]] (chẩn đoán tự động khi alert bắn)
32. HA không thêm bản sao, khi storage đã tự dự phòng: [[alibaba-2025-polardb-smooth-switchover]] (PolarDB, lease và fence) ↔ [[alibaba-2026-rocketmq-ha]] (RocketMQ, NVMe PR trên đĩa chung)
33. Capacity và chi phí theo hình dạng tải: [[expedia-2020-hpa]] (HPA: target, trễ, maxReplicas) ↔ [[fastly-2026-gini-edge-capacity]] (độ tập trung traffic quyết định cache và CPU)
34. Đội reliability trong tổ chức (tổng hợp ở [[mo-hinh-to-chuc-sre]]): [[booking-2019-reliability-va-product-team]] (mức hỗ trợ theo độ quan trọng) → [[netflix-2020-centralized-sre]] (nhóm trung tâm canh KPI kinh doanh) → [[mercari-2022-gioi-thieu-embedded-sre]] (SRE nhúng, luân chuyển) → [[mercari-2022-embedded-sre]] (một SRE nhúng kể lại) → [[achievers-2022-observability-phan-2]] (mặc định cho team tự sở hữu)
35. Dữ liệu quan sát lớn và đắt: [[linkedin-2019-data-pipeline-monitoring]] (lag, độ đầy đủ theo dataset) ↔ [[clickhouse-2025-observability-100pb]] (collector đa dụng quá đắt, đường riêng cho nguồn lớn nhất, wide event) ↔ [[ebay-2026-minerva-observability]] (telemetry ra khỏi đường nóng, alert theo chỉ số kinh doanh)
36. Hạ tầng tìm kiếm (tổng hợp ở [[ha-tang-tim-kiem]]): [[meta-2013-graph-search]] (gom backend về Unicorn) → [[linkedin-2014-galene]] (index offline + live update) → [[linkedin-2018-search-federation]] (gộp tầng giữa) → [[gitlab-2019-elasticsearch-phan-1]] → [[gitlab-2019-elasticsearch-phan-2]] (index quá lớn, bật chọn lọc) → [[zalando-2025-query-tu-dos-search]] (query nặng làm nóng cụm) → [[atlassian-2026-opensearch-aosc]] (đổi hình index online)
37. Lịch định kỳ và client retry tự tạo đỉnh tải: [[google-2006-chubby]] (retry vô hạn, làm đường sai rẻ đi) → [[gitlab-2019-tyranny-of-the-clock]] (cron đầu phút) → [[shopify-2022-airflow]] (lịch ngẫu nhiên tất định)
38. Pipeline dữ liệu (tổng hợp ở [[pipeline-du-lieu-va-analytics]]): [[pinterest-2014-analytics-pipeline]] (batch hằng ngày + HBase gộp sẵn) → [[walmart-2018-item-availability-analytics]] (lambda) → [[linkedin-2019-data-pipeline-monitoring]] (job thành công chưa phải dữ liệu đúng) → [[allegro-2024-db-sang-data-warehouse]] (batch có đối chiếu) → [[instacart-2023-item-availability-ml]] (tính lại theo độ nóng) → [[grab-2026-data-mesh-dpi]] (hợp đồng dữ liệu, sự cố dữ liệu tự động)
39. Search từ nhỏ tới lớn: [[mozilla-2021-mdn-autocomplete-search]] (ngay trên trình duyệt) → [[github-2023-docs-search]] (bộ nhớ tiến trình sang Elasticsearch) → [[tinder-2019-elasticsearch-plugins-phan-1]] → [[tinder-2019-elasticsearch-plugins-phan-2]] (code tuỳ biến trong cụm) → [[instagram-2015-search-unicorn]] (dùng lại Unicorn của công ty mẹ)
40. Query planner (tổng hợp ở [[query-planner-va-hieu-nang-truy-van]]): [[gocardless-2019-postgres-query-planner]] (`n_distinct` ước thiếu do lấy mẫu theo page) ↔ [[render-2024-postgres-stats]] (thiếu thống kê trên biểu thức JSON) → [[zerodha-2021-working-with-postgresql]] (tinh chỉnh trước khi shard) → [[render-2024-postgres-query-don-gian]] (tìm query gây hại: tuổi transaction, `pg_blocking_pids`) → [[tigerdata-2026-chi-phi-mot-insert]] ↔ [[tigerdata-2026-composite-index-chi-phi-ghi]] (mặt ghi của index, nhà cung cấp)
41. Data mesh của Grab, ba phần: [[grab-2025-data-mesh-signals-marketplace]] (chủ sở hữu, chứng nhận, chỉ số chung) → [[grab-2026-data-mesh-certification]] (chứng nhận tính từ event, test theo lần chạy pipeline) → [[grab-2026-data-mesh-dpi]] (sự cố dữ liệu tự động)
42. Thay đổi trên hàng nghìn repo, thư viện, job: [[allegro-2024-tu-dong-migrate-code]] (PR tự động, người gây breaking change viết recipe) ↔ [[ebay-2022-library-releases]] (DAG + worker kéo việc) ↔ [[slack-2026-emr-ssh-sang-rest]] (700 job, migrate theo loại operator) ↔ [[slack-2023-migrate-imdsv2]]
43. Tách compute khỏi storage (tổng hợp ở [[tach-compute-va-storage]]): [[etcd-2017-trien-khai-tren-aws]] (EBS vs instance store) → [[alibaba-2018-polardb-tien-hoa]] (storage dùng chung, một ghi nhiều đọc) → [[yelp-2020-cassandra-kubernetes-operator]] (compute theo dữ liệu) → [[warpstream-2025-grafana-labs-kien-truc]] ↔ [[warpstream-2025-robinhood-logging]] (Kafka trên object storage: tách đường đọc/ghi, phí giữa AZ) → [[github-2026-git-cho-agent]] (một cơ chế cho bền và đọc thì kẹt) → [[neon-2026-restore-theo-branch]] (restore thành thao tác metadata); đối trọng: [[alibaba-2026-rocketmq-ha]] (không tách, chỉ làm lại failover).
44. Batching (tổng hợp ở [[batching-va-round-trip]]): [[booking-2015-slave-group-commit]] (group commit chia chi phí fsync) → [[deno-2023-deno-kv-internals]] (giao dịch không tương tác) → [[tigerbeetle-2024-transaction-processing]] (8000 giao dịch một round-trip) → [[scylladb-2026-storage-io-pitfalls]] (kích thước request, Little's Law) → [[cloudflare-2026-scaling-security-scans]] (ghi từng dòng sang `UNNEST`/`COPY`)
45. Operator như vòng điều khiển: [[planetscale-2026-k8s-feedback-loops]] (level-triggered, snapshot quan sát) ↔ [[kubernetes-2026-controller-runtime-cache]] (cache và work queue bên dưới) ↔ [[kubernetes-2024-cozystack-api-server]] (khi không cần reconcile: extension API server proxy thẳng)
