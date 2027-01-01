---
type: "company"
name: "LinkedIn"
years: "2009–2026"
sources: 89
---
# LinkedIn

## Mạch tiến hoá
Bài khung là bài nhìn lại năm 2015 [[linkedin-2015-brief-history-scaling]]. LinkedIn bắt đầu năm 2003 là một monolith tên Leo. Service đầu tiên tách ra là member graph, vì đồ thị kết nối có profile tải khác hẳn; DB profile được đỡ bằng scale dọc rồi read synchronous replica qua Databus; khẩu hiệu "Kill Leo" kéo dài nhiều năm, tới 150 service năm 2010 và hơn 750 năm 2015. Cache mid-tier được thêm vào rồi gỡ bớt vì invalidation; fan-out của SOA được gom bằng super block; Java RPC được thay bằng Rest.li; cuối 2011 có đợt Inversion dừng tính năng để sửa hạ tầng; từ khoảng 2013 site chạy nhiều data center với member được ghim vào DC gần.

Trục dữ liệu là log. Theo Jay Kreps, khoảng 2008 việc đưa dữ liệu vào Hadoop chiếm gần hết công sức, và nối từng cặp hệ sẽ thành O(N²) pipeline, nên Kafka ra đời làm log trung tâm [[linkedin-2013-the-log]]; năm 2014 ông đề xuất kiến trúc kappa [[linkedin-2014-questioning-lambda]]. Năm 2015 Kafka đã nhận 800 tỷ message/ngày, chia cluster theo loại, local/aggregate theo DC, kiểm độ đầy đủ bằng số đếm audit [[linkedin-2015-kafka-at-scale]]. Kho chính chuyển từ Oracle và Voldemort sang Espresso (yêu cầu chốt năm 2011): document store trên MySQL, partition key quyết định transaction, Helix quản cluster, Databus làm change stream [[linkedin-2015-espresso]]. Helix được dùng lại cho Venice (2017), kho dữ liệu dẫn xuất nhận cả batch lẫn stream qua Kafka thay Voldemort Read-Only [[linkedin-2017-venice-helix]]; Couchbase (từ 2012) thành nền tảng cache 10 triệu QPS nhờ tooling [[linkedin-2017-couchbase-ecosystem]]. Brooklin (production 10/2016) thay cả Kafka MirrorMaker lẫn Databus [[linkedin-2019-brooklin]]. Ở search, Galene thay các lớp đắp trên Lucene (2013–2014) [[linkedin-2014-galene]] và ba mid-tier federation được gộp về một trong 2015–2018 [[linkedin-2018-search-federation]].

Monolith API mới Voyager-API (2017) không bị tách mà chạy thành nhiều cluster theo vertical [[linkedin-2017-multi-cluster-monolith]]. Cùng năm, SRE mở Waterbear: chaos ở client Rest.li nhắm bằng hệ A/B, graceful degradation theo core flow, sửa mặc định degrader [[linkedin-2017-project-waterbear]] [[linkedin-2018-linkedout-failure-injection]]. Dark canary có từ 2013 và được đưa vào service discovery D2 năm 2020 [[linkedin-2020-dark-canaries]]. Escalation tay của NOC được thay bằng Iris và Oncall từ 2015 [[linkedin-2017-iris-oncall]], lịch on-call sinh tự động từ 2017 [[linkedin-2018-project-star-on-call]]. Quan sát: call graph realtime từ tracing (2015) [[linkedin-2015-real-time-distributed-tracing]], latency luồng bất đồng bộ bằng stream join (2018) [[linkedin-2018-samza-aeon]], alert nhiều chiều trong ThirdEye (2019) [[linkedin-2019-thirdeye-smart-alerts]].

Capacity được đo bằng traffic thật: load test hằng ngày dồn traffic sang một DC, tự động hoá năm 2019 [[linkedin-2019-automated-load-testing]], và khi traffic tăng đột biến làm load test trượt thì Capacity Analyzer chỉ ra service sẽ vỡ trước [[linkedin-2021-capacity-analyzer]]. Hadoop gần gấp đôi mỗi năm. Incident NameNode 3/2015 sinh ra công cụ giả lập Dynamometer [[linkedin-2018-dynamometer-hdfs]]; HDFS lên 1 exabyte nhờ non-fair lock, cluster vệ tinh cho file nhỏ và đọc nhất quán từ Standby [[linkedin-2021-hdfs-exabyte]]; YARN chạm trần scheduler khoảng 11.000 node nên được chia sub-cluster sau bộ định tuyến Robin [[linkedin-2021-yarn-10k-nodes]]. Pipeline ingest được giám sát theo dataset từ 2019 [[linkedin-2019-data-pipeline-monitoring]], còn metadata đi từ WhereHows (crawler, 2016) sang DataHub (2019, changelog) [[linkedin-2019-datahub]] [[linkedin-2020-metadata-architectures]].

Nền tảng cho dev: phụ thuộc giữa hơn 10.000 multiproduct chuyển từ graph DB sang Espresso (2018) [[linkedin-2018-software-dependency]]; CI dùng `git submit` với pre/post-merge tuỳ repo [[linkedin-2020-merging-code-ci]]; Nuage là cổng self-service cho hơn 15 hệ hạ tầng [[linkedin-2019-nuage]]; ACL giữa hơn 700 service thực thi trong bộ nhớ [[linkedin-2019-authorization-quy-mo]]. Thí nghiệm A/B đi từ bucket xin qua email (2009) tới T-REX [[linkedin-2020-t-rex-experimentation]], và engine Lix viết bằng Clojure (2012) được viết lại bằng Java, nhanh 20 lần [[linkedin-2020-experimentation-engine-20x]]. Tối ưu runtime và nền tảng: tune GC cho feed (2014) [[linkedin-2014-gc-optimization]], hồi quy ext4 khi reimage fleet (2020) [[linkedin-2020-linux-filesystem-regressions]]. Hướng gần realtime: thông báo từ Hadoop sang Samza (Concourse, 2018) [[linkedin-2018-concourse-notifications]], presence bằng heartbeat và actor [[linkedin-2018-realtime-presence]], feature 96 giờ trong Pinot (2022) [[linkedin-2022-near-realtime-features]].

Đợt 55 lấp phần sản phẩm lõi. Về lưu trữ sớm: Voldemort (2009) cho tính năng nhiều ghi [[linkedin-2009-voldemort-phan-1]], Databus làm CDC nuôi search index và replica [[linkedin-2013-databus]], Pinot cho phân tích hướng member như Who's Viewed Your Profile [[linkedin-2014-pinot]]. Giao thức giữa service là Rest.li với D2 (2013) [[linkedin-2013-restli]], nâng cấp không tương thích bằng handshake qua D2 [[linkedin-2015-restli-2x-nang-cap-giao-thuc]]. Profile đi từ Oracle sang Espresso năm 2014 rồi thêm Couchbase làm cache layer không fallback khi Espresso chạm trần [[linkedin-2023-profile-datastore]]. Feed là bài toán fan-out: năm 2014 Feed-Mixer đọc Activities Index [[linkedin-2014-network-distribution]], kiến trúc first/second pass ranker [[linkedin-2015-feed-relevance-phan-1]], rồi FollowFeed thay Sensei, chọn fan-out-on-read và chạy relevance ngay trên index node [[linkedin-2016-followfeed]], kèm kho feature chuẩn hoá [[linkedin-2017-activity-graph-phan-2]], một lần sụp ở load test vì queue và retry [[linkedin-2018-feed-chiu-tai-dinh]], đo coverage feature [[linkedin-2019-followfeed-features-auditing]] và tách model khỏi deploy [[linkedin-2019-feed-cong-dong]]. Đồ thị kết nối đi từ graph service chỉ lưu `(source, dest, score)` tới LIquid, graph DB quan hệ dùng Datalog [[linkedin-2020-liquid-phan-1]] [[linkedin-2020-liquid-phan-2]], đủ nhanh để PYMK chuyển từ tính offline sang online [[linkedin-2023-liquid-ket-noi]]. Song song, một knowledge graph chuẩn hoá dữ liệu thành viên tự gõ thành entity và quan hệ có điểm tin cậy [[linkedin-2016-knowledge-graph]]. Với thông báo, LinkedIn tối ưu số email gửi đi [[linkedin-2016-toi-uu-luong-email]], rồi đặt mọi thông báo sau một cổng quyết định chung, partition theo người nhận [[linkedin-2018-air-traffic-controller]]. Năm 2015, đội traffic thử nén HTTP bằng từ điển chung [[linkedin-2015-sdch]]. Năm 2021, việc ước lượng số người của chiến dịch quảng cáo chuyển sang theta sketch trong Pinot [[linkedin-2021-theta-sketch]]. Năm 2026, HDFS đặt replica theo nhóm bảo trì để vá máy mà không phải copy dữ liệu [[linkedin-2026-hdfs-block-placement]]. Đầu 2017, một kỹ sư kể việc tắt service tin nhắn cũ theo từng endpoint [[linkedin-2017-khai-tu-inbox-war]]. Năm 2022, team MySQL kể cách chặn Orchestrator failover nhầm khi database chỉ đang bận [[linkedin-2022-mysql-orchestrator]]. Cho quá tải, Hodor tự phát hiện và cắt tải [[linkedin-2022-hodor-overload]], rồi thêm detector và traffic tier [[linkedin-2023-hodor-evolution]]; với Kafka, TopicGC dọn topic bỏ hoang để giảm áp lực metadata [[linkedin-2022-topicgc]]. Năm 2026, shuffle của Spark và Flink rời máy tính toán sang Celeborn [[linkedin-2026-celeborn-shuffle]]. Cũng năm 2026, tracing được nối từ cú chạm trên app tới database bằng OpenTelemetry [[linkedin-2026-tracing-member-journey]]. Từ cuối 2023 tới 2025, LinkedIn dựng serving layer cho LLM trên vLLM cho hơn 50 use case [[linkedin-2025-vllm-serving]]. Trên đó, Hiring Assistant dùng speculative decoding để sinh token nhanh hơn [[linkedin-2025-speculative-decoding]]. Năm 2026, search ứng viên có thêm MUSE, một embedding dùng cho cả retrieval lẫn ranking [[linkedin-2026-muse-semantic-search]]. Năm 2025, FishDB viết bằng Rust thay FollowFeed sau gần mười năm [[linkedin-2025-fishdb]]. Năm 2019, Ambry có compaction tự động sau khi log được chia thành segment [[linkedin-2019-ambry-compaction]]. Năm 2023, Rest.li đổi từ JSON sang Protobuf mà không ai phải sửa schema [[linkedin-2023-protobuf-trong-restli]]. Năm 2022, Marketing API được đánh phiên bản sau thời kỳ breaking change gần như hằng tháng [[linkedin-2022-versioning-marketing-api]]. Cũng năm 2023, GraphQL thay ngôn ngữ query tự làm Deco, với endpoint nằm trong từng service frontend [[linkedin-2023-graphql-khong-gateway]]. Năm 2025, service discovery rời ZooKeeper sau mười năm, chọn sẵn sàng thay vì consistency [[linkedin-2025-service-discovery-kafka-xds]]. Năm 2017, pipeline lấy dữ liệu từ Oracle thôi query theo giờ sửa mà đọc redo log [[linkedin-2017-cdc-oracle-goldengate]]. Năm 2022, Opal cho sửa từng dòng trong lake bằng cách đánh dấu dòng cũ thay vì viết lại file [[linkedin-2022-opal-mutable-dataset]]. Năm 2024, LakeChime báo cho pipeline biết dữ liệu đã đổi, làm cầu nối từ Hive sang Iceberg [[linkedin-2024-lakechime-data-trigger]]. Với Pinot, năm 2019 LinkedIn thêm star-tree index để query nhiều dòng vẫn nhanh [[linkedin-2019-pinot-star-tree]]; từ 2024, mỗi bảng mới tự có pipeline nạp riêng do Hoptimator dựng [[linkedin-2025-pinot-hoptimator]]. Từ 2021, mọi dataset trên HDFS được theo dõi sẵn qua metadata [[linkedin-2022-data-health-monitor]]. Về network, LinkedIn chuyển việc chịu hỏng từ thiết bị sang code với Altair (2016) [[linkedin-2016-project-altair]], rồi thay NSCD bằng DNS client tự viết (2025) [[linkedin-2025-dns-caching-layer]]. Ở transport layer, LinkedIn chia anycast theo châu lục (2015) [[linkedin-2015-tcp-anycast]], đổi congestion control cho thị trường ở xa (2017) [[linkedin-2017-tcp-hybla]], rồi đưa HTTP/2 vào giữa các tầng của Ambry (2021) [[linkedin-2021-ambry-http2]]. Về tail latency, LinkedIn lần ra hai thủ phạm nằm dưới ứng dụng: cách Linux dọn bộ nhớ (2013) [[linkedin-2013-numa-zone-reclaim]] và các đợt dồn network mà metric theo giây không thấy (2015) [[linkedin-2015-p99-microburst]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2003–2015 | 1. Khởi đầu | Monolith Leo → member graph tách đầu tiên, replica đọc qua Databus, "Kill Leo": 150 service (2010) → 750 (2015); gỡ cache mid-tier, super block, Rest.li, Inversion (cuối 2011), multi-DC. | [[linkedin-2015-brief-history-scaling]] |
| 2005→2013 | 2. Tăng trưởng | Databus (2005; bản production từ 2011, open source 2/2013): CDC theo thứ tự commit, relay + bootstrap snapshot cho infinite lookback; nuôi search index và read replica profile. | [[linkedin-2013-databus]] |
| 2008–2013 | 2. Tăng trưởng | Kreps: đưa dữ liệu vào Hadoop là phần việc chính, nối từng cặp hệ là O(N²) → Kafka làm log trung tâm; 60 tỷ message/ngày (2013). | [[linkedin-2013-the-log]] |
| 2009 | 2. Tăng trưởng | Thí nghiệm A/B: từ bucket `member_id mod 1000` xin qua email sang nền tảng T-REX tập trung (khoảng 2010), evaluate cục bộ có cache (2013); 41.000 test cùng lúc năm 2020. | [[linkedin-2020-t-rex-experimentation]] |
| 2009 | 2. Tăng trưởng | Voldemort (KV kiểu Dynamo, open source 2/2009) cho tính năng nhiều ghi như Who's Viewed My Profile và dữ liệu tính offline; hơn 400 ms → dưới 10 ms. | [[linkedin-2009-voldemort-phan-1]] |
| 2011–2015 | 3. Quy mô lớn | Espresso thay Oracle/Voldemort cho dữ liệu chính: document trên MySQL, partition key = phạm vi transaction, Helix, Databus, replicate xuyên DC; 30 ứng dụng (2015). | [[linkedin-2015-espresso]] |
| 2012 | 3. Quy mô lớn | Couchbase làm nền tảng cache: 200 cluster, 10 triệu QPS (2017), client/monitoring/dashboard dựng sẵn. | [[linkedin-2017-couchbase-ecosystem]] |
| 2012–2020 | 4. Điều chỉnh | Lix Engine (Clojure, 2012) viết lại bằng Java: nhanh 20 lần, giải phóng 4 TB RAM; kiểm tương đương bằng 8 tỷ test case, rollout bằng A/B test (bài 2020). | [[linkedin-2020-experimentation-engine-20x]] |
| 2012→2014 | 3. Quy mô lớn | Pinot (bắt đầu khoảng 2012): OLAP dạng cột trên Helix, ingest Kafka + Hadoop; Who's Viewed Your Profile vài chục ms, 18 sản phẩm cho member (bài 9/2014). | [[linkedin-2014-pinot]] |
| 2013–2014 | 3. Quy mô lớn | Galene: bỏ các lớp đắp trên Lucene (Sensei, Zoie...), index dựng offline trên Hadoop + live update theo field, static rank; typeahead nhanh gấp đôi với một phần ba phần cứng. | [[linkedin-2014-galene]] |
| 2013–2020 | 3. Quy mô lớn | Dark canary host-host (2013) → dark canary cluster trong D2 (2020), fork theo tỉ lệ số instance. | [[linkedin-2020-dark-canaries]] |
| 2013 | 3. Quy mô lớn | Multi-DC và TrafficShift (2013) → load test hằng ngày bằng traffic thật, tự động hoá ba giai đoạn (bài 2019). | [[linkedin-2019-automated-load-testing]] |
| 2013 | 3. Quy mô lớn | Rest.li open source (2/2013): REST+JSON, IDL, batch, R2 trên Netty, D2 discovery + client-side load balancing qua ZooKeeper; chuyển toàn bộ service sang. | [[linkedin-2013-restli]] |
| 2013 | 3. Quy mô lớn | GraphDB: tắt tối ưu NUMA của Linux, query chậm còn một phần tư. | [[linkedin-2013-numa-zone-reclaim]] |
| 2014 | 3. Quy mô lớn | Jay Kreps (O'Reilly): phản biện lambda, đề xuất kappa (một hệ stream, xử lý lại bằng job thứ hai từ đầu log Kafka); LinkedIn giữ hơn 1 PB Kafka online. | [[linkedin-2014-questioning-lambda]] |
| 2014 | 3. Quy mô lớn | Tune GC cho feed data platform: ParNew/CMS thắng G1, p99.9 60 ms. | [[linkedin-2014-gc-optimization]] |
| 2014→2015 | 3. Quy mô lớn | Rest.li 2.0 không tương thích ngược: handshake phiên bản qua cấu hình D2, beta kín ramp bằng A/B, khoảng 100 service trong Q4/2014 (bài 3/2015). | [[linkedin-2015-restli-2x-nang-cap-giao-thuc]] |
| 2014 | 3. Quy mô lớn | Bài viết của member toả ra feed (Feed-Mixer đọc Activities Index trên Espresso), thông báo cho kết nối mạnh qua Rest.li, email Pulse bằng Hadoop. | [[linkedin-2014-network-distribution]] |
| 2014→2016 | 3. Quy mô lớn | FollowFeed thay Sensei (2014→2016): timeline theo entity trên RocksDB, fan-out-on-read (on-write lớn gấp 62 lần), 720 partition, relevance chạy trên index node, ingest qua Kafka; p99 nhanh 5 lần, capex −50%. | [[linkedin-2016-followfeed]] |
| 2014→2023 | 4. Điều chỉnh | Profile: Oracle → Espresso (2014), rồi Couchbase làm cache layer không fallback (bài 2023): SCN last-writer-wins, tombstone, bootstrap định kỳ; storage node −90%, đỉnh 4,8 triệu profile/giây. | [[linkedin-2023-profile-datastore]] |
| 2015 | 4. Điều chỉnh | Gộp ba mid-tier search/typeahead về một, workflow theo vertical; parity check; QPS 16K → 8K. | [[linkedin-2018-search-federation]] |
| 2015 | 3. Quy mô lớn | inCapacity: call graph realtime từ trace (Samza/Kafka), pagekey, self-latency, tìm root cause tự động, chi phí và capacity theo trang. | [[linkedin-2015-real-time-distributed-tracing]] |
| 2015 | 3. Quy mô lớn | Kafka 800 tỷ message/ngày, 1.100 broker: cluster theo loại, local + aggregate theo DC, Kafka Audit đếm độ đầy đủ. | [[linkedin-2015-kafka-at-scale]] |
| 2015 | 3. Quy mô lớn | Iris (hè 2015) + Oncall thay escalation tay của NOC; bão alert phải sửa ở nguồn (bài 2017). | [[linkedin-2017-iris-oncall]] |
| 2015 | 3. Quy mô lớn | Incident 3/2015 sau khi thêm 500 máy HDFS → Dynamometer giả lập NameNode bằng FsImage + audit log, dưới 5% phần cứng (bài 2018). | [[linkedin-2018-dynamometer-hdfs]] |
| 2015–2020 | 3. Quy mô lớn | HDFS 20 PB → 500 PB (2015–2020), 1 exabyte tổng: non-fair lock, cluster vệ tinh file nhỏ, Observer đọc nhất quán (throughput gấp 3), Wormhole (bài 2021). | [[linkedin-2021-hdfs-exabyte]] |
| 2015 | 3. Quy mô lớn | Feed ba tầng: các first pass ranker trả top-k, second pass ranker (logistic regression) trong feed mixer, re-ranker đa dạng hoá. | [[linkedin-2015-feed-relevance-phan-1]] |
| 2015 | 3. Quy mô lớn | Nén HTTP bằng từ điển chung (SDCH): nhỏ hơn gzip thêm 24%, sinh từ điển mất 7 giờ. | [[linkedin-2015-sdch]] |
| 2015 | 3. Quy mô lớn | Anycast theo châu lục để đưa user tới đúng PoP. | [[linkedin-2015-tcp-anycast]] |
| 2015 | 3. Quy mô lớn | Lần p99 xấu tới các đợt dồn network dài vài trăm mili giây. | [[linkedin-2015-p99-microburst]] |
| 2016 | 3. Quy mô lớn | Brooklin (10/2016): thay MirrorMaker (hàng trăm cluster → khoảng một chục) và Databus; 2 nghìn tỷ message/ngày (bài 2019). | [[linkedin-2019-brooklin]] |
| 2016 | 4. Điều chỉnh | WhereHows (2016, crawler) → DataHub: push, aspect, Metadata Change/Audit Event, index dựng từ log (bài 2019). | [[linkedin-2019-datahub]] |
| 2016→2020 | 3. Quy mô lớn | LIquid (khoảng 2016→2020): graph DB quan hệ, cạnh là bộ ba chuỗi, graph log một writer + index wait-free; network cấp 2 tính lúc đọc vì materialize write amplification khoảng 250 lần. | [[linkedin-2020-liquid-phan-1]] |
| 2016 | 3. Quy mô lớn | Knowledge graph: chuẩn hoá chức danh, kỹ năng, công ty do 450 triệu thành viên gõ thành entity có ID; edge explicit và inferred kèm điểm tin cậy. | [[linkedin-2016-knowledge-graph]] |
| 2016 | 3. Quy mô lớn | Quyết định gửi hay bỏ từng email bằng linear programming giải offline và model đoán click, phàn nàn. | [[linkedin-2016-toi-uu-luong-email]] |
| 2016 | 3. Quy mô lớn | Altair: network data center từ switch nhỏ, không có load balancer. | [[linkedin-2016-project-altair]] |
| 2017 | 3. Quy mô lớn | Multi-clustering Voyager-API theo vertical; fan-out tới service phía dưới giảm còn 35%. | [[linkedin-2017-multi-cluster-monolith]] |
| 2017 | 3. Quy mô lớn | Project STAR*: lịch on-call app flagship (600+ engineer) sinh tự động từ commit, on-call tính vào đánh giá. | [[linkedin-2018-project-star-on-call]] |
| 2017 | 3. Quy mô lớn | Venice thay Voldemort Read-Only: batch + stream qua Kafka, Helix state model, 100 TB/ngày. | [[linkedin-2017-venice-helix]] |
| 2017 | 3. Quy mô lớn | Waterbear: LinkedOut, FireDrill, graceful degradation theo core flow, D2Tuner sửa mặc định degrader. | [[linkedin-2017-project-waterbear]] |
| 2017 | 3. Quy mô lớn | Activity Graph: feature lưu chuẩn hoá trong EntityFeatureStore (Bloom filter + Caffeine + RocksDB, cache không cold start); PathsToRoots để decorate URN song song. | [[linkedin-2017-activity-graph-phan-2]] |
| 2017 | 3. Quy mô lớn | Tắt service frontend inbox-war từ 2009, từng endpoint, gần bốn tháng. | [[linkedin-2017-khai-tu-inbox-war]] |
| 2017 | 3. Quy mô lớn | Lấy thay đổi từ Oracle bằng redo log (GoldenGate, Kafka) thay cho SQL theo giờ sửa. | [[linkedin-2017-cdc-oracle-goldengate]] |
| 2017 | 3. Quy mô lớn | So bốn congestion control; Hybla hợp Ấn Độ và Trung Quốc. | [[linkedin-2017-tcp-hybla]] |
| 2018 | 3. Quy mô lớn | LinkedOut: lỗi theo request trong Rest.li, nhắm bằng LiX hoặc invocation context, test tự động bằng Selenium. | [[linkedin-2018-linkedout-failure-injection]] |
| 2018 | 3. Quy mô lớn | Presence: heartbeat + TTL, một Akka actor mỗi member online làm trigger offline, p99 dưới 200 ms. | [[linkedin-2018-realtime-presence]] |
| 2018 | 3. Quy mô lớn | Concourse: thông báo nội dung từ Hadoop (trễ 6–10 giờ) sang Samza, partition theo người nhận, feature trong RocksDB local. | [[linkedin-2018-concourse-notifications]] |
| 2018 | 3. Quy mô lớn | Samza Aeon: latency luồng bất đồng bộ bằng join tracking event đầu-cuối. | [[linkedin-2018-samza-aeon]] |
| 2018 | 3. Quy mô lớn | Service phụ thuộc cho 10.000 multiproduct: graph DB → Espresso, đồ thị đã giải ở mức module. | [[linkedin-2018-software-dependency]] |
| 2018 | 3. Quy mô lớn | Load test 2/2018 làm FollowFeed sụp: queue Jetty 5.000 → 500, retry budget toàn cục → theo host, timeout thư viện khớp timeout ứng dụng. | [[linkedin-2018-feed-chiu-tai-dinh]] |
| 2018 | 3. Quy mô lớn | Air Traffic Controller trên Samza quyết định mọi thông báo: kênh, giờ gửi, gộp, lọc; hơn một tỉ request mỗi ngày. | [[linkedin-2018-air-traffic-controller]] |
| 2019 | 3. Quy mô lớn | Giám sát pipeline ingest Hadoop: sự kiện Gobblin, lag/loss/availability theo dataset, tương quan alert và auto-remediation bằng Nurse. | [[linkedin-2019-data-pipeline-monitoring]] |
| 2019 | 3. Quy mô lớn | ACL giữa hơn 700 microservice: client giữ ACL trong bộ nhớ, làm mới định kỳ, CDC xoá cache, log mọi lần check qua Kafka. | [[linkedin-2019-authorization-quy-mo]] |
| 2019 | 3. Quy mô lớn | Nuage: cổng self-service cho 15 hệ hạ tầng, tập trung → phân tán, bị động → dự đoán, quota và ACL chung. | [[linkedin-2019-nuage]] |
| 2019 | 3. Quy mô lớn | ThirdEye Smart Alert: detection flow tách notification flow, dimension exploration, preview. | [[linkedin-2019-thirdeye-smart-alerts]] |
| 2019 | 3. Quy mô lớn | YARN gộp cluster (2019) làm job chờ hàng giờ → sửa scheduler, DynoYARN dự báo trần 11.000 node, Robin chia sub-cluster (bài 2021). | [[linkedin-2021-yarn-10k-nodes]] |
| 2019 | 3. Quy mô lớn | Đo feature coverage của FollowFeed: response lấy mẫu 0,1% từ broker dark canary, Spark so với 30 ngày ingest, alert qua ThirdEye. | [[linkedin-2019-followfeed-features-auditing]] |
| 2019 | 3. Quy mô lớn | Chọn ứng viên feed: engine Quasar, model deploy như data pack (3 ngày → 30 phút), tracking feature join bằng Samza, một cây XGBoost, đo bằng recall. | [[linkedin-2019-feed-cong-dong]] |
| 2019 | 3. Quy mô lớn | Ambry chia log thành segment để dọn object đã xoá mà không ngừng ghi. | [[linkedin-2019-ambry-compaction]] |
| 2019 | 3. Quy mô lớn | Star-tree index cho Pinot: cộng sẵn một phần để latency có trần. | [[linkedin-2019-pinot-star-tree]] |
| 2020 | 3. Quy mô lớn | CI: `git submit` rebase và push hộ, pre/post-merge tuỳ repo, không FIFO. | [[linkedin-2020-merging-code-ci]] |
| 2020 | 3. Quy mô lớn | Reimage private cloud Rain: hồi quy ext4 trên HDD, bisect kernel, lỗi config vendor. | [[linkedin-2020-linux-filesystem-regressions]] |
| 2020 | 4. Điều chỉnh | Ba thế hệ kiến trúc catalog metadata (crawler, push API, event-sourced); DataHub 10 triệu event/ngày. | [[linkedin-2020-metadata-architectures]] |
| 2020 | 3. Quy mô lớn | LIquid: index băm (2–3 L3 miss mỗi cạnh), Datalog, query planner động theo kích thước tập, compound edge cho quan hệ n-ngôi. | [[linkedin-2020-liquid-phan-2]] |
| 2021 | 3. Quy mô lớn | Capacity Analyzer: chấm hồi quy service theo Site QPS và call graph; qua load test trên 95%, incident capacity giảm 73%. | [[linkedin-2021-capacity-analyzer]] |
| 2021 | 4. Điều chỉnh | Theta sketch trong Pinot để ước lượng số người ở giao nhiều tập; từ gần 1 TB còn 120 GB. | [[linkedin-2021-theta-sketch]] |
| 2021 | 3. Quy mô lớn | Data Health Monitor theo dõi sẵn mọi dataset trên HDFS. | [[linkedin-2022-data-health-monitor]] |
| 2021 | 3. Quy mô lớn | Ambry dùng HTTP/2 giữa frontend và storage, 30 kết nối còn 4. | [[linkedin-2021-ambry-http2]] |
| 2022 | 3. Quy mô lớn | Feature gần realtime: Samza SQL → Pinot 96 giờ, tính lúc cần dưới 50 ms. | [[linkedin-2022-near-realtime-features]] |
| 2022 | 3. Quy mô lớn | Đưa Orchestrator vào MySQL dùng chung và sửa bốn kiểu quyết định sai. | [[linkedin-2022-mysql-orchestrator]] |
| 2022 | 3. Quy mô lớn | Hodor: phát hiện quá tải CPU trong JVM, cắt theo concurrency, client retry trong budget. | [[linkedin-2022-hodor-overload]] |
| 2022 | 4. Điều chỉnh | TopicGC xoá topic Kafka bỏ hoang bằng state machine, chặn ghi trước khi xoá. | [[linkedin-2022-topicgc]] |
| 2022 | 4. Điều chỉnh | Marketing API có phiên bản, mid-tier tách API ngoài khỏi model nội bộ. | [[linkedin-2022-versioning-marketing-api]] |
| 2022 | 3. Quy mô lớn | Opal: bảng sửa được từng dòng trong lake, bằng bitmap. | [[linkedin-2022-opal-mutable-dataset]] |
| 2023 | 3. Quy mô lớn | PYMK chuyển từ GAIA sang LIquid: 120 → 18.000 QPS, hơn 1 s → dưới 50 ms; Economic Graph 270 tỷ cạnh, 2 triệu query/giây. | [[linkedin-2023-liquid-ket-noi]] |
| 2023 | 4. Điều chỉnh | Hodor thêm detector GC và thread pool, lọc bằng latency, traffic tier. | [[linkedin-2023-hodor-evolution]] |
| 2023 | 4. Điều chỉnh | Protobuf thay JSON trong Rest.li, số của field do máy sinh. | [[linkedin-2023-protobuf-trong-restli]] |
| 2023 | 4. Điều chỉnh | GraphQL thay Deco cho phần đọc của frontend, không dựng gateway. | [[linkedin-2023-graphql-khong-gateway]] |
| 2024 | 4. Điều chỉnh | LakeChime: trigger pipeline theo partition và snapshot, chung cho Hive và Iceberg. | [[linkedin-2024-lakechime-data-trigger]] |
| 2024 | 4. Điều chỉnh | Pinot tự đặt hàng pipeline nạp qua Hoptimator. | [[linkedin-2025-pinot-hoptimator]] |
| 2025 | 3. Quy mô lớn | vLLM cho hơn 50 use case: offline → async → engine v1 → server gRPC tách khỏi engine. | [[linkedin-2025-vllm-serving]] |
| 2025 | 3. Quy mô lớn | Speculative decoding bằng n-gram cho Hiring Assistant: throughput gần gấp 4. | [[linkedin-2025-speculative-decoding]] |
| 2025 | 4. Điều chỉnh | FishDB (Rust) thay FollowFeed (Java): gấp đôi QPS mỗi host, phần cứng cho feed giảm 50%. | [[linkedin-2025-fishdb]] |
| 2025 | 4. Điều chỉnh | Service discovery rời ZooKeeper sang Kafka và Observer theo xDS. | [[linkedin-2025-service-discovery-kafka-xds]] |
| 2025 | 3. Quy mô lớn | DCL: DNS client tự viết trên mọi host, thay NSCD. | [[linkedin-2025-dns-caching-layer]] |
| 2026 | 3. Quy mô lớn | HDFS đặt ba replica theo upgrade domain; dời hơn 3 exabyte cùng nhịp vá OS, bảo trì không còn phải copy dữ liệu. | [[linkedin-2026-hdfs-block-placement]] |
| 2026 | 4. Điều chỉnh | Shuffle của Spark và Flink: Magnet → Celeborn chạy trên worker riêng. | [[linkedin-2026-celeborn-shuffle]] |
| 2026 | 3. Quy mô lớn | Tracing OpenTelemetry nối client với backend, gom theo lượt xem trang. | [[linkedin-2026-tracing-member-journey]] |
| 2026 | 3. Quy mô lớn | MUSE: embedding Matryoshka cho cả retrieval và ranking trên hơn 1 tỉ hồ sơ. | [[linkedin-2026-muse-semantic-search]] |

## Concept liên quan
- [[api-design-va-graphql]]
- [[api-gateway-va-bff]]
- [[batching-va-round-trip]]
- [[cache-va-invalidation]]
- [[cdc-va-lakehouse]]
- [[cdn-va-edge]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[ci-va-build-quy-mo-lon]]
- [[compression]]
- [[consensus-va-consistency]]
- [[counter-va-aggregation-gan-dung]]
- [[data-placement-va-locality]]
- [[data-quality-va-catalog]]
- [[data-retention-va-xoa-du-lieu]]
- [[deploy-va-release-an-toan]]
- [[deprecation-va-technical-debt]]
- [[dns-va-network]]
- [[do-tin-cay-va-multi-region]]
- [[doi-ngon-ngu-va-runtime]]
- [[event-driven-va-message-queue]]
- [[event-sourcing-va-cqrs]]
- [[failover-va-replica]]
- [[ha-tang-llm-inference]]
- [[ha-tang-tim-kiem]]
- [[he-thong-do-tre-thap]]
- [[hot-partition-va-thundering-herd]]
- [[key-value-store]]
- [[kiem-thu-do-tin-cay]]
- [[kien-truc-frontend]]
- [[load-shedding-va-backpressure]]
- [[load-test-va-capacity]]
- [[migration-khong-downtime]]
- [[mo-hinh-hoa-du-lieu]]
- [[monolith-va-microservices]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-ml]]
- [[nen-tang-noi-bo-cho-service]]
- [[notification-platform]]
- [[object-storage-va-file-system]]
- [[observability-va-monitoring]]
- [[olap-va-query-engine]]
- [[pipeline-du-lieu-va-analytics]]
- [[quan-ly-fleet-va-migrate-code]]
- [[query-planner-va-hieu-nang-truy-van]]
- [[realtime-va-fan-out]]
- [[rpc-va-schema-evolution]]
- [[scale-doc-truoc]]
- [[service-mesh-va-load-balancing]]
- [[sharding-va-tach-database]]
- [[storage-engine]]
- [[stream-processing]]
- [[su-co-va-postmortem]]
- [[tach-compute-va-storage]]
- [[thu-nghiem-ab-va-experimentation]]
- [[timeout-va-tail-latency]]
- [[tracing-phan-tan]]
- [[transport-protocol]]
- [[tu-dong-hoa-van-hanh]]
- [[vector-search-va-index-ann]]
- [[xac-thuc-va-phan-quyen]]
- [[xu-ly-su-co-va-on-call]]
