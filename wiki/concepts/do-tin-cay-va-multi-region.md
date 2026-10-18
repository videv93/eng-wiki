---
type: concept
name: Độ tin cậy và multi-region
sources: [netflix-2016-cloud-migration, twitter-2013-tweets-per-second, instagram-2015-multi-datacenter, uber-2016-postgres-sang-mysql, stackoverflow-2016-architecture, netflix-2011-bai-hoc-aws-outage, shopify-2018-pods, dropbox-2017-backbone-network, netflix-2018-evcache-ram-sang-ssd, grab-2019-bulkhead-fallback, uber-2026-m3db-subcluster, discord-2026-voice-outage, linkedin-2017-multi-cluster-monolith, atlassian-2019-multi-region-latency-thap, pinterest-2020-scale-cache, cloudflare-2025-outage-dashboard-api, meta-2025-tien-hoa-ha-tang, goldmansachs-2021-multi-region-rds-aurora, planetscale-2025-su-co-aws-us-east-1, render-2025-song-sot-su-co-aws, notion-2026-multi-region-data, coinbase-2026-postmortem-thang-5, gocardless-2020-su-co-vault-tls, eleme-2020-giao-dich-phan-5, warpstream-2025-chiu-su-co-region, ebay-2020-kafka-dr, cloudflare-2026-500-tbps-16-nam, riotgames-2015-chat-phan-2-servers, wix-2022-cache-cross-region, atlassian-2026-streamhub-kinesis-sang-kafka, railway-2026-su-co-us-east, algolia-2015-dns-fallback, redpanda-2025-su-co-gcp, yelp-2021-failover-strategy, grammarly-2021-aws-nhieu-region, achievers-2022-service-mesh-phan-1, alibaba-2026-polardb-x-ha, alibaba-2021-multi-active-dr, deno-2023-deploy-postmortem, cloudflare-2026-dnssec-de-tld, walmart-2019-bcdr-microservices, alibaba-2025-polardb-smooth-switchover, google-2021-microservice-dependency, railway-2023-horizontal-scaling, redpanda-2026-stretch-cluster, redpanda-2026-shadow-linking, warpstream-2026-delayed-sequencing, airbnb-2026-monitoring-reliably, etcd-2017-trien-khai-tren-aws]
---
# Độ tin cậy và multi-region

## Bài toán
Thay đổi kiến trúc lớn thường không đến từ kế hoạch mà từ **một sự cố đau đớn**. Khi đã chạy nhiều vùng, nhiều giả định của hệ thống một vùng không còn đúng.

## Diễn tiến theo thời gian
- **2008 · Netflix:** DB hỏng dữ liệu, 3 ngày không gửi được DVD. Sự cố này dẫn tới 7 năm lên AWS. Đến 2016 availability tiến gần **bốn số 9**. Theo Netflix: dựng hệ thống tin cậy từ thành phần không tin cậy nhưng dư thừa, cộng với diễn tập thường xuyên bằng **Simian Army**. Vẫn có sự cố, như đêm Giáng sinh 2012. [[netflix-2016-cloud-migration]]
- **2010 · Twitter:** World Cup 2010 làm Twitter liên tục không truy cập được. Họ thiết kế lại theo hướng cô lập lỗi, giảm số máy, thư viện RPC chung. 2013 chịu được đỉnh 143.199 TPS (~25 lần bình thường); gần bốn số 9 trong 6 tháng. [[twitter-2013-tweets-per-second]]
- **2010→2020 · Meta:** phục vụ mỗi phần user từ một region sinh ra **bất nhất cache giữa region** (thấy thông báo tag ảnh mà chưa thấy ảnh), nên họ xây hệ phân phối invalidation rồi consistency API. Che lỗi bằng Kraken (load test bằng traffic thật), Taiji (cân tải ở edge), Maelstrom (rút traffic khi cả DC gặp thảm hoạ). [[meta-2025-tien-hoa-ha-tang]]
- **2011 · Netflix:** sự cố AWS US-East (4/2011) là bài kiểm tra lớn đầu tiên của kiến trúc cloud. Thứ đã đúng: service stateless, dữ liệu nhiều bản ở nhiều zone, fail fast/fallback/bỏ tính năng, dư N+1 với 3 zone cùng active, tránh EBS. Thứ chưa đúng: rút khỏi zone phải làm tay qua từng team; ELB cân bằng theo zone trước nên có thể sụp dây chuyền trong một zone. Bài học: Chaos Monkey chưa mô phỏng mất cả AZ (ý tưởng "Chaos Gorilla"), cần tự động failover zone, cần đa region. [[netflix-2011-bai-hoc-aws-outage]]
- **2012 · Instagram:** bão Virginia làm sập gần nửa số instance, mất 36 giờ dựng lại. Đến 2015 họ chạy 3 data center:
  - phân biệt dữ liệu global và dữ liệu local;
  - ghi Postgres vẫn về primary;
  - cache theo vùng được invalidate qua replication (PgQ);
  - memcache lease, denormalize counter;
  - sửa việc replica không bắt kịp primary khi latency xuyên vùng 60ms.

  Facebook chủ động tắt một data center để diễn tập. [[instagram-2015-multi-datacenter]]
- **~2014–2016 · Uber:** thêm colocation bờ Đông để DR. Replication vật lý của Postgres tốn băng thông xuyên lục địa, và lưu trữ WAL không theo kịp lúc cao điểm. Đây là một trong các lý do *theo Uber* để chuyển sang MySQL. [[uber-2016-postgres-sang-mysql]]
- **2015–2017 · Dropbox:** backbone nhắm 99,999%: QoS bốn lớp ưu tiên traffic user; MPLS-TE đẩy traffic nội bộ sang đường dài trước khi thiếu băng thông; tách tầng mạng cho traffic giữa các data center. [[dropbox-2017-backbone-network]]
- **2015 · Riot Games:** cụm chat mỗi region 6–12 node tự trị; bảng định tuyến nhân bản đầy đủ trong Mnesia; sau netsplit mỗi node xoá session của node mất liên lạc và **tự đồng bộ lại khi nối lại**, mỗi node là nguồn chính thức cho dữ liệu của mình. Theo Riot, đạt năm số 9 ở mọi region năm 2015. [[riotgames-2015-chat-phan-2-servers]]
- **2015 · Algolia:** đếm cả DNS là điểm hỏng: API client tự viết dùng hai tên miền, `algolia.net` (NSONE, đường chính) và `algolianet.com` (Route53, khi đường chính lỗi), khác cả TLD; không hạ nhà cung cấp chính xuống tập tính năng chung. [[algolia-2015-dns-fallback]]
- **2016 · Stack Overflow:** dư thừa toàn phần trong một data center (rack A/B, nguồn điện, ISP) + data center DR ở Colorado với replica SQL bất đồng bộ. [[stackoverflow-2016-architecture]]
- **2016–2018 · Shopify:** shard DB năm 2015 làm mất khả năng chịu lỗi (thao tác lặp qua mọi shard). **Pod** = tập shop trên datastore cô lập, mỗi request chỉ chạm một pod; mỗi pod có một cặp data center, Pod Mover dời một pod sang DR trong khoảng một phút. [[shopify-2018-pods]]
- **2016 · Ele.me:** cụm message broadcast dùng chung (chỉ tách bằng virtual host) là blast radius chung: client sai của một nghiệp vụ làm hỏng cả đơn hàng. Họ dựng cụm riêng 7 node. [[eleme-2020-giao-dich-phan-5]]
- **2017 · LinkedIn:** monolith Voyager-API chạy thành nhiều cụm theo vertical (cùng code), nên một vertical hỏng không kéo sập cả site. [[linkedin-2017-multi-cluster-monolith]]
- **2017 · etcd:** HA mức region cần tối thiểu 3 thành viên trên 2 AZ, latency thêm thường không đáng kể; nhưng nếu ứng dụng dùng etcd chỉ ở một AZ thì trải etcd qua AZ có thể vô nghĩa. Placement group một AZ giảm latency, đổi lại chịu lỗi kém hơn. [[etcd-2017-trien-khai-tren-aws]]
- **2018 · Netflix:** kiến trúc global cloud (phục vụ user từ bất kỳ region nào) nhân ba lượng dữ liệu cache phải replicate ở mỗi region; EVCache chuyển sang SSD để chịu được chi phí, dùng snapshot để có độ bền khi gặp thảm hoạ. [[netflix-2018-evcache-ram-sang-ssd]]
- **2019 · Grab:** bulkhead ở nhiều mức (AZ, container, process, pool kết nối/luồng) và fallback; Grab còn dựng một backup service sao chép chức năng lõi, theo nguyên tắc phải đơn giản và độc lập hẳn với hệ thống chính. [[grab-2019-bulkhead-fallback]]
- **2019 · Atlassian:** Tenant Context Service có mặt ở mọi region, client sidecar **gọi song song nhiều region và lấy kết quả về trước**; chaos trên production (tắt cả region, chèn latency). Một ELB mới chưa kịp scale khi deploy đã làm sập 2 region Mỹ 5 phút. [[atlassian-2019-multi-region-latency-thap]]
- **2019 · Walmart:** DR cho hệ fulfillment microservice theo "Ring": GSLB đổi VIP, Monitor hai tầng ra lệnh failover; client lưu cục bộ và đồng bộ nền nên RTO người dùng thấy gần như tức thì dù quy trình mất vài phút; ghép cặp Ring để bỏ active-passive tốn kém. [[walmart-2019-bcdr-microservices]]
- **2020 · Pinterest:** cache tự failover khi server chết hoặc chậm, replicate xuyên AZ cho use case quan trọng (mất một AZ không downtime), tiêm lỗi và latency trên traffic thật. [[pinterest-2020-scale-cache]]
- **2020 · GoCardless:** Vault (secret) là phụ thuộc lúc chạy của mọi service, nên chứng chỉ của nó hỏng là cả hệ sập. Sửa bằng cách chỉ nạp secret lúc khởi động container, để mất Vault không giết app đang chạy. [[gocardless-2020-su-co-vault-tls]]
- **2020 · eBay:** Kafka đa region khi event phải đúng thứ tự: mirror active/active mất thứ tự (compaction, tombstone); ghi toàn cục thì đọc trùng và mất phần chưa mirror; active/passive thì offset consumer lệch giữa cluster; sắp lại theo version thì tốn kém. Theo tác giả, nhiều trường hợp một cluster trải 3 AZ là đủ. [[ebay-2020-kafka-dr]]
- **~2021 · Goldman Sachs:** vì quy định, DB quan hệ (RDS Oracle, Aurora) phải chịu được mất region: ứng dụng **active/passive**, replication bất đồng bộ (chấp nhận mất dữ liệu), công cụ failover tự xây không phụ thuộc region chính hay IaC. CNAME theo region; đồng bộ cả secret giữa region. Theo họ, DynamoDB global table đơn giản hơn nhiều. [[goldmansachs-2021-multi-region-rds-aurora]]
- **2021 · Yelp:** failover giữa hai region chỉ là sửa một file YAML (có duyệt, diễn tập đều); vì từng "làm chảy" region khoẻ, mỗi service luôn chạy đủ container cho **2 lần traffic** (dùng khoảng 50%), nên không phải scale lúc khẩn cấp. [[yelp-2021-failover-strategy]]
- **2021 · Grammarly:** chuẩn bị nhiều region bằng nền tài khoản và mạng: mỗi tài khoản AWS một môi trường của một project, VPC dùng chung khi cần latency thấp, Transit Gateway với route tổng hợp theo khối IP mỗi region thay VPC peering, tạo tài khoản self-service trong khoảng 2 giờ. [[grammarly-2021-aws-nhieu-region]]
- **2021 · Alibaba:** ba thế hệ DR: cold backup (theo Alibaba, không ai dám chuyển sang) → active-active cùng vùng / ba datacenter hai vùng → **multi-active nhiều nơi**. Unitization theo user, gắn nhãn request để cả chuỗi gọi ở lại một unit (thay vì đổi DNS), **chặn ghi** ở đích tới khi dữ liệu bắt kịp; chỉ làm cho nghiệp vụ lõi. [[alibaba-2021-multi-active-dr]]
- **2021 · Google (InfoQ):** theo tác giả, chạy trên cloud nhiều vùng **không tự động là cô lập**: DB toàn cục dùng chung khiến một lần ra tính năng ở một vùng làm hỏng cả hai. Đặt các thành phần của stack cùng miền lỗi; service stateless dễ cô lập, DB thì đọc cục bộ qua cache và chấp nhận nhất quán chậm. [[google-2021-microservice-dependency]]
- **2022 · Wix:** cache trong RAM xuyên region: DynamoDB Global Table lo replication DB, một sync service đẩy CDC (qua Kinesis) thành Kafka để **mọi pod ở mọi region** cập nhật bản cache; chỉ replication DB thì region khác vẫn đọc giá trị cũ. [[wix-2022-cache-cross-region]]
- **2022 · Achievers:** đa region trên GKE với data residency: chọn Istio (bỏ Kong) để có failover theo locality giữa các cụm, mTLS; sidecar làm lộ vấn đề thứ tự khởi động, ngưỡng HPA lệch, 503 do ứng dụng không xử lý SIGTERM, agent metrics managed bị OOM. [[achievers-2022-service-mesh-phan-1]]
- **2023 · Deno:** website công ty và registry package chung một ứng dụng nên DDoS vào website làm hỏng build của cả hệ sinh thái; hướng sửa là tách cách host code module. [[deno-2023-deploy-postmortem]]
- **2023 · Railway:** replica của một service trải trên nhiều máy, mạng tự chuyển khi một replica chết; nhưng vẫn **giới hạn trong một region**, multi-region failover còn là kế hoạch (theo Railway). [[railway-2023-horizontal-scaling]]
- **2025 · Cloudflare:** lỗi ở control plane (Tenant Service nằm trên đường phân quyền của mọi API) không ảnh hưởng data plane nhờ tách bạch hai tầng. [[cloudflare-2025-outage-dashboard-api]]
- **2025 · PlanetScale, Render:** cùng sự cố AWS us-east-1, cả hai sống nhờ **tách control plane khỏi data plane** (static stability) và giữ máy đang có khi không launch được máy mới. Render còn cố ý né us-east-1 cho hạ tầng lõi. PlanetScale: 3 AZ chỉ chịu được mất 1 AZ nếu mạng giữa 2 AZ còn lại ổn. [[planetscale-2025-su-co-aws-us-east-1]] [[render-2025-song-sot-su-co-aws]]
- **2025 · Notion:** đa region vì **data residency** chứ không vì dự phòng: dữ liệu khách EU không được rời EU. Workspace ID là khoá định tuyến; data lake, search, AI, logging tách theo region; điều phối (Airflow) và config vẫn tập trung. [[notion-2026-multi-region-data]]
- **2025 · WarpStream:** đa region với **RPO=0**: data plane ghi quorum 3 bucket ở 3 region (không dùng replication bucket bất đồng bộ, vì 99,99% object mất tới 15 phút); control plane trên DynamoDB Global Tables hoặc Spanner đa region nhất quán mạnh, **một leader** được bầu theo latency. Mất trọn region leader: latency tăng khoảng 10 giây, không mất record. Giá phải trả: p50 cao hơn khoảng 80–100 ms. [[warpstream-2025-chiu-su-co-region]]
- **2025 · Redpanda:** cùng sự cố GCP 12/6/2025, theo Redpanda các cluster BYOC không bị ảnh hưởng vì không có metadata hay dịch vụ quan trọng nằm ngoài cluster (cell-based), dữ liệu chính trên NVMe cục bộ; chỉ phần alerting thuê ngoài bị mất thông báo. [[redpanda-2025-su-co-gcp]]
- **2025 · Alibaba:** PolarDB đưa ra bốn mức DR nhiều zone, từ async chỉ storage (phải dựng compute khi chuyển) đến ba node đồng bộ mạnh bằng X-Paxos (RTO dưới 15 giây, không mất dữ liệu); nhiều region dùng GDN đồng bộ redo log, chuyển region bằng tay. Theo Alibaba (nhà cung cấp). [[alibaba-2025-polardb-smooth-switchover]]
- **2026 · Uber:** subcluster trong M3DB thu hẹp blast radius của một node hỏng từ gần cả cụm xuống một subcluster, và cho phép bảo trì song song. [[uber-2026-m3db-subcluster]]
- **2026 · Discord:** postmortem sự cố voice hơn 3 giờ do một thay đổi cấu hình; một đợt tải lớn "tìm ra" nút thắt mới ở một service cách đó nhiều bước. Họ sửa bằng guard rail khi scale-down, PartitionSupervisor, rate limit, và giám sát mailbox. [[discord-2026-voice-outage]]
- **2026 · Coinbase:** co-location trong một placement group vì latency của matching engine là đánh đổi trực tiếp với việc chịu mất AZ. Thiếu failover xuyên AZ đã diễn tập thì mất một toà nhà thành mất cả sàn. Họ cam kết warm standby xuyên AZ và diễn tập failover trên production. [[coinbase-2026-postmortem-thang-5]]
- **2010→2026 · Cloudflare:** từ một transit provider tới 500 Tbps; phần lớn năng lực là **ngân sách DDoS**. Chống tấn công tự động trên từng server (XDP/eBPF, luật lan toàn cầu trong vài giây), chặn đợt 31,4 Tbps năm 2025 mà không ai bị gọi dậy. [[cloudflare-2026-500-tbps-16-nam]]
- **2026 · Atlassian:** Kafka managed (MSK) khi một AZ suy giảm thì **control plane báo sai và chặn mọi thay đổi** đúng lúc cần; họ dựng runbook failover sang cụm sạch dựng từ IaC (khoảng 2 giờ) và **companion region** trong cùng ranh giới data residency. [[atlassian-2026-streamhub-kinesis-sang-kafka]]
- **2026 · Railway:** mỗi site nối ít nhất ba nhà mạng Tier 1, nhưng một site đời đầu nhận default route từ nhà mạng thay vì tự sinh; ngắt nhà mạng cuối cùng cấp route làm site mất internet 20 phút. Redundancy chỉ đúng khi mọi site cùng thiết kế. [[railway-2026-su-co-us-east]]
- **2026 · Alibaba (nhà cung cấp):** topology triển khai theo mức rủi ro: một DC, hai DC cùng thành phố (mất DC giữ leader thì cần người), ba DC cùng thành phố (tự động), ba DC hai thành phố. [[alibaba-2026-polardb-x-ha]]
- **2026 · Cloudflare:** lỗi ký DNSSEC ở TLD `.de` làm mọi domain bên dưới lỗi với mọi resolver xác thực, bất kể host ở đâu: **dependency theo cấp bậc** không kiến trúc nào phía dưới tránh được, chỉ giảm tác động (serve stale, NTA, phối hợp giữa các operator). [[cloudflare-2026-dnssec-de-tld]]
- **2026 · Redpanda:** hai cách chịu mất region cho streaming (theo nhà cung cấp): cụm Raft trải ba region (đồng bộ, RPO = 0, cần đa số còn sống) hoặc hai cụm **reciprocal active-passive** bằng hai shadow link ngược chiều, tiền tố tên topic theo site. [[redpanda-2026-stretch-cluster]] [[redpanda-2026-shadow-linking]]
- **2026 · WarpStream:** Ripcord Mode cho Agent **tiếp tục nhận produce khi Control Plane sập** (service discovery chuyển sang object storage, cache ưu tiên availability); đọc, quản lý topic và khởi động Agent mới vẫn chặn. Thử cắt Control Plane một giờ (bài nhà cung cấp). [[warpstream-2026-delayed-sequencing]]
- **2026 · Airbnb:** metrics platform có phụ thuộc vòng vào chính hạ tầng nó quan sát; tách sang cluster Kubernetes riêng (vẫn do team Cloud vận hành) và tầng ingress Envoy riêng ngoài service mesh, meta-monitoring khác AZ. [[airbnb-2026-monitoring-reliably]]

## Các lựa chọn và đánh đổi
| Mức | Ví dụ | Cái giá |
|---|---|---|
| Dư thừa trong một DC + DR lạnh/ấm | Stack Overflow | Failover vùng là sự kiện hiếm, ít được tập |
| Đa DC, ghi về một primary | Instagram 2015 | Ghi xuyên vùng chậm; cache phải invalidate qua replication |
| Đa vùng cloud, chủ động dịch chuyển tải | Netflix 2016 | Phải xây lại thành cloud-native, mất nhiều năm |

## Quy tắc rút ra
1. Một vùng hoặc một DB duy nhất là rủi ro sống còn khi sản phẩm đã lớn (Netflix 2008, Instagram 2012).
2. **Đa vùng làm vỡ các giả định cũ.** Cập nhật cache trực tiếp không còn đúng; sửa chỗ này lại đẩy tải sang DB (Instagram).
3. **Cách replicate quyết định chi phí xuyên vùng**: replication vật lý dài dòng, replication logic gọn (theo Uber).
4. Thiết kế cho đỉnh traffic, không cho mức trung bình (Twitter: ~25 lần).
5. **Chỉ diễn tập thật mới chứng minh được** (Facebook tắt DC giờ cao điểm; Netflix Simian Army). Nhưng diễn tập chỉ chứng minh thứ nó mô phỏng: Chaos Monkey năm 2011 không giúp gì khi mất cả AZ (Netflix).
6. **Cô lập theo ô (cell/pod/subcluster)** thu nhỏ blast radius: Shopify pod (theo tenant), Uber subcluster (theo shard), Grab bulkhead (theo thao tác).
7. **Quy trình khôi phục bằng tay không scale được** (Netflix 2011 rút zone qua từng team; Discord 2026 phải dựng máy bằng tay).
8. **Đường dự phòng không chạy thì mục** (Cloudflare 2025 không bật lại được backend thứ hai đã gỡ, xem [[failover-va-replica]]). Đếm cả dependency ngoài hạ tầng: DNS, TLD (Algolia 2015), metadata/control plane ngoài cluster, alerting thuê ngoài (Redpanda 2025).
9. Thành phần nằm trên **đường đi của mọi request** (Atlassian TCS, Cloudflare Tenant Service) phải được thiết kế khắt khe nhất: cache trên node, gọi song song nhiều region, cấp dư.
10. **Hệ quan sát không được chung miền lỗi với hệ nó quan sát** (Airbnb 2026); thành phần trung tâm trên đường ghi nên có chế độ giảm cấp cho phép tiếp tục ghi khi nó sập, kèm danh sách rõ cái gì vẫn chết (WarpStream 2026 Ripcord).

## Câu hỏi mở
- Chaos engineering: đã có Netflix 2011 ([[netflix-2011-bai-hoc-aws-outage]]), nơi khai sinh ý tưởng "Chaos Gorilla". Còn thiếu bài về active-active multi-region (2013) của Netflix.
- Postmortem chi tiết: đã có Discord 2026 ([[discord-2026-voice-outage]]). Vẫn thiếu Netflix Christmas Eve 2012 và sự cố bão 2012 của Instagram.
- Liên hệ: [[scale-doc-truoc]], [[hot-partition-va-thundering-herd]].
- Liên hệ: [[cache-va-invalidation]] (lease/single-flight, invalidate giữa region, cache như một dịch vụ).
- Liên hệ: [[su-co-va-postmortem]] (giải phẫu các sự cố lớn và bẫy khi khôi phục).
- Liên hệ: [[tu-dong-hoa-van-hanh]] (failover tự động, health check, tự sửa: khi automation giúp và khi nó khuếch đại).
- Liên hệ: [[failover-va-replica]] (cơ chế bên trong một cụm: promote replica, RPO, replication và backup, active-active hay active-passive). Trang này giữ phần kiến trúc nhiều vùng/AZ.
