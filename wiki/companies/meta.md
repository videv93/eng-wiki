---
type: "company"
name: "Meta"
years: "2008–2026"
sources: 141
---
# Meta

## Mạch tiến hoá
Facebook (nay là Meta) khởi đầu trên LAMP với mỗi trường đại học một DB; mở rộng bằng Memcache, rồi TAO, rồi data center riêng, edge cạnh ISP và region nhiều toà nhà. Giai đoạn 2010–2020 là các ca góc của hệ phân tán: bất nhất cache giữa region, quản lý fleet hàng triệu máy, che lỗi phần cứng [[meta-2025-tien-hoa-ha-tang]]. Ở tầng MySQL, họ bật GTID cho mọi server năm 2014 và phải sửa MySQL để nâng cấp không downtime [[meta-2014-mysql-gtid]]. Năm 2026, hệ ingestion vài PB/ngày từ MySQL vào warehouse được chuyển từ pipeline do từng team sở hữu sang một dịch vụ do nền tảng quản lý, qua shadow và reverse shadow [[meta-2026-migrate-data-ingestion]]. Từ 2020, AI thay đổi mọi giả định về hạ tầng (cluster GPU sync thay vì phần cứng rẻ cộng phần mềm che lỗi) [[meta-2025-tien-hoa-ha-tang]]. Ở phía vận hành, năm 2025 Meta mô tả DrP, nền tảng biến playbook điều tra incident thành code chạy tự động khi alert bắn [[meta-2025-drp-root-cause]]. Ở tầng phần cứng, năm 2021 Facebook mô tả cách tự phát hiện và khắc phục lỗi PCIe trên hàng triệu linh kiện, với rate limit để automation không rút máy hàng loạt [[meta-2021-pcie-faults]]. Một mốc sớm hơn: năm 2011–2013 Facebook gom các backend search riêng về Unicorn, một inverted index trên đồ thị xã hội, làm nền cho Graph Search [[meta-2013-graph-search]]. Ở tầng công cụ, Facebook năm 2018 chọn test theo xác suất học từ lịch sử thay vì theo phụ thuộc build [[meta-2018-predictive-test-selection]]; năm 2022 Meta kể cách đo và truy vết độ nhất quán của TAO, đưa nó từ 6 lên 10 số 9 [[meta-2022-cache-made-consistent]]. Ở frontend, năm 2020 facebook.com được viết lại từ PHP render ở server thành app phía client với ngân sách tài nguyên theo team [[meta-2020-facebook-com-tech-stack]]. Cũng năm 2026, agent được đưa vào hiệu năng hạ tầng: tạo PR sửa tiến cho hồi quy mà FBDetect bắt được và hiện thực cơ hội tối ưu [[meta-2026-agent-capacity-efficiency]], và tìm kernel tối ưu cho fleet phần cứng không đồng nhất [[meta-2026-kernelevolve]]. Ở tầng quyền riêng tư, năm 2022 Meta biến xác thực ẩn danh thành dịch vụ multi-tenant (ACS), với bài học về chi phí tăng theo traffic và đỉnh nhân tạo từ client gửi theo lịch [[meta-2022-anonymous-credential-service]]. World Cup 2026 là bài load testing lớn nhất: đệm capacity cấp trước, giảm cấp theo quốc gia, và lần đầu không đóng băng deploy trong sự kiện [[meta-2026-world-cup-ky-luc-traffic]]. Đợt 59 (đợt đầu của luồng timeline theo công ty, chỉ bài quyết định kỹ thuật và incident) dựng thêm nền móng. Lưu trữ đi từ Haystack cho ảnh [[meta-2009-haystack-luu-tru-anh]] tới TAO cho đồ thị [[meta-2013-tao]], Wormhole để phát thay đổi và invalidation [[meta-2013-wormhole-pubsub]], Presto cho phân tích [[meta-2013-presto]]. Database chuyển từ InnoDB sang MyRocks [[meta-2017-innodb-sang-myrocks]] [[meta-2018-messenger-storage]], lên MySQL 8 [[meta-2021-mysql-8]] và đổi replication sang Raft [[meta-2023-mysql-raft]]; ở giữa là Delos [[meta-2019-delos]] và ZippyDB [[meta-2021-zippydb]]. Lớp nền tảng gồm Twine [[meta-2019-twine]] và Shard Manager [[meta-2020-shard-manager]]; network có data center fabric [[meta-2014-data-center-fabric]]. Ba incident cho bài học liên quan nhau: config tự sửa gây thundering herd [[meta-2010-outage-config-error]], link nghẽn thành metastable do chính sách connection pool [[meta-2014-link-imbalance-metastable]] và outage backbone cùng DNS [[meta-2021-outage-4-thang-10]]. Đợt 60 lấp các hệ thống nền còn thiếu. Cache đi từ việc sửa memcached và kernel [[meta-2008-scaling-memcached]] tới proxy mcrouter [[meta-2014-mcrouter]]. Storage có RocksDB [[meta-2013-rocksdb]] rồi MyRocks [[meta-2016-myrocks]] (dẫn tới migration UDB 2017), HBase cho Messages theo cell [[meta-2011-messages-back-end]] và HydraBase [[meta-2014-hydrabase]], cold storage cho ảnh cũ [[meta-2015-cold-storage]], warehouse 300 PB [[meta-2014-data-warehouse-300-pb]]. Log và dữ liệu chuyển động có LogDevice [[meta-2017-logdevice]] và Scribe [[meta-2019-scribe]]; đặt dữ liệu theo người dùng có Akkio [[meta-2018-akkio]]. Network có F16 [[meta-2019-f16-minipack]] và NetNORAD [[meta-2016-netnorad]]. Vận hành có Chat 2009 với incident load balancer [[meta-2009-chat-stability]] và chương trình đo lỗi user nhìn thấy [[meta-2011-reliable-while-moving-fast]]; ML có FBLearner Flow [[meta-2016-fblearner-flow]]. Đợt 61 thêm lớp nền tảng và vận hành của giai đoạn 2020–2023. Năng lực và chi phí có throughput autoscaling cho web tier [[meta-2020-throughput-autoscaling]] và network hose cho backbone [[meta-2021-network-hose]]. Network và phân phối có QUIC [[meta-2020-quic]], Live streaming [[meta-2020-live-streaming]], peering tự động [[meta-2021-peering-automation]] và Owl [[meta-2022-owl]]. Queue có FOQS [[meta-2021-foqs]], rồi bản global sau bão Florence [[meta-2022-foqs-disaster-ready]]; stream có Turbine [[meta-2020-turbine]]. Storage có Kangaroo [[meta-2021-kangaroo]], Delta cho bootstrap [[meta-2022-delta]] và bản sửa Flexible Paxos của LogDevice [[meta-2022-logdevice-flexible-paxos]]. Độ tin cậy phần cứng có incident silent data corruption [[meta-2021-silent-data-corruption]], cách tìm nó trên cả fleet [[meta-2022-silent-errors]] và Power Loss Siren [[meta-2021-power-loss-siren]]. Từ 10/2021 công ty mang tên Meta; năm 2023 hạ tầng chung đỡ Threads mà không cần hệ riêng [[meta-2023-ha-tang-threads]]. Đợt 62 lấp giai đoạn 2008–2012 và thêm ba bài 2025–2026. Thời Facebook: data center thứ hai ở Virginia với cache invalidation theo replication stream [[meta-2008-scaling-out-virginia]], Cassandra cho Inbox Search [[meta-2008-cassandra]], Hive trên Hadoop [[meta-2009-hive]] rồi cuộc dời warehouse 30 PB [[meta-2011-migrate-hadoop-30-pb]]. Ở tầng web có typeahead [[meta-2010-typeahead]], BigPipe [[meta-2010-bigpipe]], live commenting [[meta-2011-live-commenting]] và Timeline [[meta-2012-timeline]]; Messages có application server trên HBase [[meta-2011-messages-application-server]]; MySQL có backup physical [[meta-2011-mysql-backup-xtrabackup]]. Năm 2011 Facebook tự thiết kế data center Prineville [[meta-2011-data-center-prineville]], chuẩn bị phần mềm bằng region giả lập Triforce [[meta-2011-project-triforce]] và tự động khắc phục lỗi server bằng FBAR [[meta-2011-fbar-tu-sua-loi]]. Thời Meta: reliability phần cứng AI [[meta-2025-do-tin-cay-phan-cung-ai]], bài tắt điện tức thì cả region [[meta-2026-instant-power-loss-storm]] và proxy ZGateway trước ZippyDB [[meta-2026-zgateway]]. Đợt 63 lấp giai đoạn 2012–2015, vẫn thời Facebook. Dữ liệu lớn: Standby cho Namenode [[meta-2012-hdfs-avatarnode]], scheduler Corona [[meta-2012-corona-mapreduce]], Giraph cho graph 1.000 tỉ cạnh [[meta-2013-giraph-trillion-edges]] rồi graph partitioning để shard theo bạn bè [[meta-2014-giraph-graph-partitioning]], HDFS RAID [[meta-2014-hdfs-raid]] và query engine Audience Insights [[meta-2014-audience-insights-query-engine]]. Cache và storage: heatmap Claspin [[meta-2012-claspin-monitoring-cache]], McDipper trên flash [[meta-2013-mcdipper-flash-cache]], Flashcache dưới MySQL [[meta-2013-flashcache]], write-ahead log cho software RAID [[meta-2015-software-raid-wal]]. MySQL được vận hành tự động bằng MPS [[meta-2013-mysql-pool-scanner]] và Windex [[meta-2013-windex-provisioning]]. Ở serving layer: Proxygen [[meta-2014-proxygen]], Autoscale tiết kiệm điện [[meta-2014-autoscale-tiet-kiem-nang-luong]], Messenger mobile-first với Iris [[meta-2014-messenger-mobile-first]] và Multifeed tách aggregator khỏi leaf [[meta-2015-multifeed-redesign]]. Đợt 64 đi tiếp giai đoạn 2016–2020, vẫn thời Facebook. Network: routing platform Open/R [[meta-2016-open-r]], Fabric Aggregator ghép từ switch nhỏ [[meta-2018-fabric-aggregator]], tự động build backbone bằng Vending Machine [[meta-2018-backbone-zero-touch-provisioning]], L4 load balancer Katran trên XDP [[meta-2018-katran-l4-load-balancer]] và DHCPLB thay Kea [[meta-2019-dhcplb-server]]. Bảo mật: TLS 1.3 với Fizz [[meta-2018-fizz-tls13]] và mutual TLS thay Kerberos giữa các service [[meta-2019-service-encryption]]. Dữ liệu: Zstandard [[meta-2016-zstandard]], restore thử backup MySQL liên tục [[meta-2016-mysql-backup-validation]], TSDB in-memory Beringei [[meta-2017-beringei-time-series]], sketch HyperLogLog [[meta-2018-hyperloglog-presto]] và table scan Aria [[meta-2019-aria-presto]] trong Presto. Vận hành: config phân phối theo cây LAD [[meta-2018-location-aware-distribution]], oomd ở userspace [[meta-2018-oomd]], heuristic tự học Spiral [[meta-2018-spiral-self-tuning]]. Client: Messenger iOS viết lại trong Project LightSpeed [[meta-2020-messenger-lightspeed]]. Đợt 65 đi tiếp giai đoạn 2020–2022 (Facebook tới 28/10/2021, Meta từ đó). Nền tảng và capacity: ZooKeeper lên chính Twine [[meta-2020-zookeeper-twine]], Twine một control plane mỗi region [[meta-2020-twine-shared-infrastructure]], rải workload qua fault domain [[meta-2020-workload-placement-fault-tolerance]], capacity toàn cầu [[meta-2022-global-capacity-management]] và memory offloading TMO [[meta-2022-transparent-memory-offloading]]. Network: BGP trong data center [[meta-2021-bgp-data-center]], quota bandwidth backbone [[meta-2022-network-entitlement]], route request theo vị trí backing store [[meta-2021-send-latency]], bắt buộc encryption bằng eBPF [[meta-2021-enforcing-encryption]], dịch vụ thời gian chrony [[meta-2020-ntp-time-service]]. Vận hành: job queue Async [[meta-2020-async-computing]], sửa phần cứng tự động [[meta-2020-hardware-remediation]], SLO store SLICK [[meta-2021-slick-slo]], test khôi phục BellJar [[meta-2022-belljar]], phát hiện regression [[meta-2020-health-compass-incident-tracker]] và root cause analysis Minesweeper [[meta-2021-minesweeper]]. Đợt 66 đi tiếp giai đoạn 2022–2024 (Meta). Dữ liệu: ingestion cho training ML [[meta-2022-ml-data-ingestion]], format logging Tulip [[meta-2022-tulip]] và cuộc migration của nó [[meta-2023-tulip-migration]], execution engine Velox dùng chung [[meta-2024-composable-data-management]]. Hạ tầng AI: cluster GPU cho GenAI [[meta-2024-genai-infrastructure]], training LLM [[meta-2024-llm-training-at-scale]], gợi ý Instagram Explore [[meta-2023-instagram-explore]]. Thời gian và network: PTP [[meta-2022-ptp-future-computing]] [[meta-2022-ptp-deployment]], đo traffic dưới millisecond [[meta-2023-millisampler]]. Nền tảng và vận hành: Async tier làm lại [[meta-2023-async-computing-learnings]], log Logarithm [[meta-2024-logarithm]], compute video Instagram [[meta-2022-instagram-video-compute]]. Công cụ kỹ sư: code review [[meta-2022-code-review-time]], Buck2 [[meta-2023-buck2]], kiến trúc app iOS từ thời Facebook [[meta-2023-facebook-ios-architecture]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2004 | 1. Khởi đầu | LAMP; mỗi trường đại học một DB; social graph liên trường; Memcache rồi TAO. | [[meta-2025-tien-hoa-ha-tang]] |
| 2008 | 2. Tăng trưởng | memcached hơn 800 server, 28 TB RAM: buffer chung theo thread, get qua UDP, sửa lock và interrupt trong kernel; từ 50 nghìn lên 200 nghìn request UDP/giây (theo Facebook). | [[meta-2008-scaling-memcached]] |
| 2008 | 2. Tăng trưởng | Data center thứ hai ở Virginia, MySQL secondary chỉ đọc: secondary xoá memcache khi áp dụng replication stream; load balancer Layer 7 gửi trang chỉ đọc sang Virginia, vừa ghi thì về California 20 giây. | [[meta-2008-scaling-out-virginia]] |
| 2008 | 2. Tăng trưởng | Cassandra cho Inbox Search: column family, consistent hashing giữ thứ tự, gossip, eventual consistency và replication giữa data center. | [[meta-2008-cassandra]] |
| 2009 | 2. Tăng trưởng | Haystack: gộp hàng trăm nghìn ảnh vào một file append-only, index trong RAM, mỗi lần đọc một I/O thay vì nhiều I/O metadata của NFS. | [[meta-2009-haystack-luu-tru-anh]] |
| 2009 | 2. Tăng trưởng | Chat cho 175 triệu user: channel server Erlang, presence nén zlib; incident chập chờn vì load balancer chạm trần connection và client reconnect khuếch đại tải. | [[meta-2009-chat-stability]] |
| 2009 | 2. Tăng trưởng | Hive đưa table, partition và SQL lên Hadoop thay warehouse RDBMS thương mại; 2 PB, 15 TB nạp mỗi ngày. | [[meta-2009-hive]] |
| 2010 | 3. Quy mô lớn | Nhiều DC, edge, region: cache invalidation giữa region, Twine/Shard Manager, Kraken/Taiji/Maelstrom. | [[meta-2025-tien-hoa-ha-tang]] |
| 2010 | 3. Quy mô lớn | Outage khoảng 2,5 giờ: hệ tự kiểm config coi giá trị là invalid, mọi client cùng hỏi lại database và xoá cache nên tải không dừng; phải cắt traffic mới thoát feedback loop. | [[meta-2010-outage-config-error]] |
| 2010 | 2. Tăng trưởng | Typeahead: cache sẵn ở browser, aggregator Thrift không state gọi song song các leaf service chuyên biệt; dark test bằng typeahead cũ. | [[meta-2010-typeahead]] |
| 2010 | 2. Tăng trưởng | BigPipe chia trang thành pagelet và pipeline giữa server và browser; latency cảm nhận giảm khoảng một nửa. | [[meta-2010-bigpipe]] |
| 2010 | 3. Quy mô lớn | Flashcache: flash trước disk dưới MySQL bằng device mapper (từ 2010); bản 3.x năm 2013 nâng hit rate từ 60% lên 80%. | [[meta-2013-flashcache]] |
| 2011–2013 | 3. Quy mô lớn | Unicorn mở rộng thành search engine (2011), mọi backend search cũ chuyển sang trước khi ra Graph Search (bài 3/2013); cạnh đồ thị làm từ khoá, static rank. | [[meta-2013-graph-search]] |
| 2011 | 3. Quy mô lớn | Messages back end: cell gồm application server + ZooKeeper + HBase, consistent hash ring trong cell, cache write-through vì một server là chủ duy nhất của mỗi user. | [[meta-2011-messages-back-end]] |
| 2011 | 3. Quy mô lớn | Đo lỗi user nhìn thấy ở server và browser (mẫu 1%, Scribe, Hive), pipeline gần realtime và phát hiện bất thường; lỗi user thấy giảm 5 lần (theo Facebook). | [[meta-2011-reliable-while-moving-fast]] |
| 2011 | 3. Quy mô lớn | Live commenting: push thay polling, write locally read globally cho 16 triệu association người xem mỗi giây. | [[meta-2011-live-commenting]] |
| 2011 | 3. Quy mô lớn | Backup MySQL từ mysqldump sang physical backup XtraBackup: full hằng tuần, incremental hybrid hằng ngày, restore từng table. | [[meta-2011-mysql-backup-xtrabackup]] |
| 2011 | 3. Quy mô lớn | Data center Prineville tự thiết kế (Open Compute): bỏ UPS tập trung, PDU và chiller; PUE 1,07, CapEx giảm 45%. | [[meta-2011-data-center-prineville]] |
| 2011 | 3. Quy mô lớn | Application server của Messages trên HBase: mỗi user một row và một app server, index ở application layer, action log để replay khi đổi schema hay migration. | [[meta-2011-messages-application-server]] |
| 2011 | 3. Quy mô lớn | Project Triforce giả lập region thứ ba bằng một cluster ở Virginia với traffic thật; Kobold bật cluster mới trong dưới 30 ngày. | [[meta-2011-project-triforce]] |
| 2011 | 3. Quy mô lớn | Dời warehouse Hadoop 30 PB sang data center mới: bulk copy DistCp, replicate theo audit log của Hive, cutover bằng DNS. | [[meta-2011-migrate-hadoop-30-pb]] |
| 2011 | 3. Quy mô lớn | FBAR tự khắc phục lỗi server từ alert monitoring bằng workflow plugin; làm việc của khoảng 200 sysadmin. | [[meta-2011-fbar-tu-sua-loi]] |
| 2011 | 3. Quy mô lớn | Proxygen: HTTP stack C++ tự viết (session, codec, transaction, handler) làm lõi chung cho load balancer và hơn một chục hệ (từ 2011). | [[meta-2014-proxygen]] |
| 2012 | 3. Quy mô lớn | Link imbalance kéo dài hơn hai năm: connection pool MRU của TAO biến một link nghẽn thành trạng thái metastable; sửa bằng LRU và giới hạn tuổi connection (bài 11/2014). | [[meta-2014-link-imbalance-metastable]] |
| 2012 | 3. Quy mô lớn | Timeline: denormalize dữ liệu nhiều năm, row sắp theo (user, time), aggregator chạy trên máy database, chỉ dùng công nghệ đã chứng minh. | [[meta-2012-timeline]] |
| 2012 | 3. Quy mô lớn | Avatarnode: Namenode HDFS có Standby nóng qua ZooKeeper, Datanode gửi block report cho cả hai, failover làm tay; bỏ khoảng 50% downtime bảo trì. | [[meta-2012-hdfs-avatarnode]] |
| 2012 | 3. Quy mô lớn | Claspin: heatmap mỗi pixel một host, màu theo stat nóng nhất so với threshold, để giám sát memcache và TAO. | [[meta-2012-claspin-monitoring-cache]] |
| 2012 | 3. Quy mô lớn | Corona thay scheduler Hadoop MapReduce: cluster manager tách khỏi job tracker mỗi job, push thay heartbeat, rollout theo team trong ba tháng. | [[meta-2012-corona-mapreduce]] |
| 2012 | 3. Quy mô lớn | Encryption giữa service: Kerberos (từ 2012) sang mutual TLS, internal CA cấp certificate lúc dựng container và derive STEK theo identity (bài 2019). | [[meta-2019-service-encryption]] |
| 2013 | 3. Quy mô lớn | TAO: service đồ thị xã hội với cache write-through hai tầng và MySQL chia hàng trăm nghìn shard; API nhỏ, eventual consistency mặc định. | [[meta-2013-tao]] |
| 2013 | 3. Quy mô lớn | Wormhole: pub/sub đọc binlog database, một stream mỗi shard, at-least-once, rewind; phát invalidation cho cache. Hơn 1 nghìn tỉ message/ngày. | [[meta-2013-wormhole-pubsub]] |
| 2013 | 3. Quy mô lớn | Presto: SQL tương tác trên warehouse hơn 300 PB, pipeline stage trong bộ nhớ thay MapReduce; theo Facebook hơn Hive khoảng 10 lần. | [[meta-2013-presto]] |
| 2013 | 3. Quy mô lớn | RocksDB: embedded key-value store LSM cho flash, fork từ LevelDB, ít lock, compaction multi-threaded, các phần cắm thay được. | [[meta-2013-rocksdb]] |
| 2013 | 3. Quy mô lớn | McDipper: cache trên flash nói protocol memcache, delete hold-off; giảm tới 90% server ở pool lớn, hai tier McDipper cache ảnh trước Haystack. | [[meta-2013-mcdipper-flash-cache]] |
| 2013 | 3. Quy mô lớn | Windex: state machine cấp lại host MySQL cho spare pool, retry có giới hạn, kiểm tra lại state trước mỗi bước. | [[meta-2013-windex-provisioning]] |
| 2013 | 3. Quy mô lớn | Giraph cho graph 1.000 tỉ cạnh: input tách vertex và edge, HiveIO, byte array thay object, sharded aggregator. | [[meta-2013-giraph-trillion-edges]] |
| 2013 | 3. Quy mô lớn | MPS: state machine không state riêng tự động copy, promote, replace MySQL theo decision matrix (state, problem). | [[meta-2013-mysql-pool-scanner]] |
| 2013 | 3. Quy mô lớn | HDFS RAID theo thư mục (XOR rồi Reed-Solomon theo tuổi dữ liệu) giải small file problem; hàng chục PB tiết kiệm tới cuối 2013. | [[meta-2014-hdfs-raid]] |
| 2013 | 3. Quy mô lớn | Beringei/Gorilla (từ 2013, open source 2017): TSDB in-memory 24 giờ thay HBase, nén delta-of-delta + XOR ít nhất 90%; 10 tỉ series. | [[meta-2017-beringei-time-series]] |
| 2014 | 3. Quy mô lớn | GTID trên mọi MySQL (fb-mysql), báo 12 bug lên upstream; failover trong 30 giây không mất dữ liệu. | [[meta-2014-mysql-gtid]] |
| 2014 | 3. Quy mô lớn | Data center fabric: bỏ cluster, dùng pod 48 rack và bốn spine plane độc lập, cấu hình ở mức toàn network, tự phát hiện thiết bị, auto-remediation. | [[meta-2014-data-center-fabric]] |
| 2014 | 3. Quy mô lớn | Warehouse Hive 300 PB đổi RCFile sang ORCFile tự sửa: dictionary encoding thích ứng, giải nén lười; nén từ 5 lên 8 lần, lấy lại hàng chục PB. | [[meta-2014-data-warehouse-300-pb]] |
| 2014 | 3. Quy mô lớn | HydraBase: mỗi region HBase do một quorum Raft phục vụ, witness chỉ giữ WAL, failover theo region qua nhiều data center (đang thử lúc viết). | [[meta-2014-hydrabase]] |
| 2014 | 3. Quy mô lớn | mcrouter: proxy protocol memcached cho mọi traffic cache, gần 5 tỉ request/giây; pool replicated, shadow traffic, warm-up, delete stream tin cậy. | [[meta-2014-mcrouter]] |
| 2014 | 3. Quy mô lớn | Graph partitioning trên Giraph để shard theo bạn bè thay hash ID; 76–77% cạnh cục bộ, page rank nhanh gấp đôi. | [[meta-2014-giraph-graph-partitioning]] |
| 2014 | 3. Quy mô lớn | Autoscale: load balancer dồn tải vào active pool do PI controller chọn cỡ; điện web cluster giảm 10–15% mỗi ngày. | [[meta-2014-autoscale-tiet-kiem-nang-luong]] |
| 2014 | 3. Quy mô lớn | Messenger mobile-first: snapshot + delta qua MQTT, Thrift thay JSON, Iris là queue có thứ tự với con trỏ riêng cho app và storage. | [[meta-2014-messenger-mobile-first]] |
| 2014 | 3. Quy mô lớn | Query engine Audience Insights: số nguyên trong memory, bitmap cộng dồn, fan-out cắt leaf chậm; p99 giảm hơn 90%. | [[meta-2014-audience-insights-query-engine]] |
| 2014 | 3. Quy mô lớn | FBiOS 2014–2020: ComponentKit thay Core Data/MVC, dylib lazy load cho startup, plugin system sinh từ Buck, giấu C++ để dùng Swift (bài 2023). | [[meta-2023-facebook-ios-architecture]] |
| 2015 | 3. Quy mô lớn | Cold storage cho ảnh cũ: tòa nhà ít điện, mỗi khay một ổ chạy, erasure coding 1,4 lần, quét chống bit rot, rebalancer khi thêm capacity. | [[meta-2015-cold-storage]] |
| 2015 | 3. Quy mô lớn | Multifeed tách aggregator nặng CPU và leaf nặng memory ra hai loại server; RAM giảm 75–80%. | [[meta-2015-multifeed-redesign]] |
| 2015 | 3. Quy mô lớn | Software RAID 5 với write-ahead log trên SSD bịt write hole, rebuild chỉ replay log; merge vào Linux 4.4. | [[meta-2015-software-raid-wal]] |
| 2016 | 3. Quy mô lớn | NetNORAD: server ping UDP lẫn nhau đo loss/RTT theo cluster và khoảng cách, alert trong 20–30 giây, bắt gray failure mà SNMP không thấy. | [[meta-2016-netnorad]] |
| 2016 | 3. Quy mô lớn | FBLearner Flow: nền tảng ML với workflow Python, DAG dựng bằng futures, UI sinh từ hệ kiểu; hơn một triệu model đã train (theo Facebook). | [[meta-2016-fblearner-flow]] |
| 2016 | 3. Quy mô lớn | MyRocks: RocksDB làm storage engine của MySQL, UDB dùng ít hơn một nửa dung lượng so với InnoDB nén; chạy song song làm secondary và so kết quả. | [[meta-2016-myrocks]] |
| 2016 | 3. Quy mô lớn | Open/R: routing platform tự viết, KV-STORE phát tán state làm message bus, SPF kèm loop-free alternate tính sẵn, FIB gỡ next-hop hỏng không chờ SPF. | [[meta-2016-open-r]] |
| 2016 | 3. Quy mô lớn | Zstandard 1.0: format nén cho CPU hiện đại (stream song song, branchless, FSE), 22 level, dictionary cho dữ liệu nhỏ; giải nén gần gấp đôi zlib. | [[meta-2016-zstandard]] |
| 2016 | 3. Quy mô lớn | ORC restore thử liên tục backup MySQL (dump + binlog), chọn binlog cần replay bằng so tập GTID. | [[meta-2016-mysql-backup-validation]] |
| 2017 | 4. Điều chỉnh | InnoDB sang MyRocks cho UDB: replicate hai chiều, migrate từng replica set, lùi được; storage giảm một nửa. | [[meta-2017-innodb-sang-myrocks]] |
| 2017 | 3. Quy mô lớn | LogDevice: store cho log, tách sequencer khỏi nơi lưu bản sao, LSN theo epoch, rebuild nhiều-nhiều, LogsDB trên RocksDB. | [[meta-2017-logdevice]] |
| 2017 | 3. Quy mô lớn | Sau incident Forest City 2017 (mất 3% capacity nhưng drain cả DC), chia fault domain, rải đều rack, service, replica và giữ buffer một domain (bài 2020). | [[meta-2020-workload-placement-fault-tolerance]] |
| 2018 | 3. Quy mô lớn | Predictive test selection: bắt hơn 99,9% hồi quy với khoảng 1/3 số test phụ thuộc bắc cầu; hiệu suất hạ tầng test gấp đôi. | [[meta-2018-predictive-test-selection]] |
| 2018 | 4. Điều chỉnh | Messenger từ HBase sang MyRocks trên flash cho hơn 1 tỉ tài khoản: state machine từng tài khoản, validate, revert; storage −90%, read latency thấp hơn 50 lần (theo Facebook). | [[meta-2018-messenger-storage]] |
| 2018 | 3. Quy mô lớn | Akkio: microshard đặt ở khoảng ba region gần nơi truy cập thay vì nhân bản mọi region; footprint −40%, traffic WAN −50% (theo Facebook). | [[meta-2018-akkio]] |
| 2018 | 3. Quy mô lớn | Fabric Aggregator: thay chassis bằng nhiều switch Wedge 100 chạy BGP, hai lớp subswitch east/west và north/south scale độc lập. | [[meta-2018-fabric-aggregator]] |
| 2018 | 3. Quy mô lớn | Vending Machine: ZTP qua DHCP + Python agent, các bước của MOP thành step độc lập ghép workflow cho backbone. | [[meta-2018-backbone-zero-touch-provisioning]] |
| 2018 | 3. Quy mô lớn | Katran: L4 load balancer trên XDP/eBPF thay IPVS, Maglev hash có trọng số, chạy chung host với backend trong PoP. | [[meta-2018-katran-l4-load-balancer]] |
| 2018 | 3. Quy mô lớn | Spiral: classifier học online thay blocklist viết tay cho reactive cache; hỗ trợ query mới từ vài tuần xuống vài phút. | [[meta-2018-spiral-self-tuning]] |
| 2018 | 3. Quy mô lớn | Location-Aware Distribution thay watch của ZooKeeper bằng cây peer-to-peer phân phối config; file tới 100 MB, khoảng 40.000 subscriber mỗi distributor. | [[meta-2018-location-aware-distribution]] |
| 2018 | 3. Quy mô lớn | oomd: OOM killer ở userspace theo PSI và cgroup2, kill list theo workload; livelock 30 phút biến mất. | [[meta-2018-oomd]] |
| 2018 | 3. Quy mô lớn | Fizz: TLS 1.3 C++ thay Zero protocol, async mặc định, state machine kiểm lúc compile, 0-RTT có allowlist và replay cache; hơn 50% traffic. | [[meta-2018-fizz-tls13]] |
| 2018 | 3. Quy mô lớn | Presto mở sketch HyperLogLog (APPROX_SET, MERGE) để roll up và đếm distinct theo cửa sổ không quét lại dữ liệu; nhanh hơn 7–1.000 lần. | [[meta-2018-hyperloglog-presto]] |
| 2019 | 3. Quy mô lớn | Delos: VirtualLog nối các log qua thao tác seal, hot-swap ordering ZooKeeper sang log native không downtime, latency giảm 10 lần cho Resource Broker. | [[meta-2019-delos]] |
| 2019 | 3. Quy mô lớn | Twine: một control plane mỗi vùng, Resource Broker, TaskControl cho service stateful, elastic compute mượn/thu hồi server; hướng tới một fleet toàn cầu. | [[meta-2019-twine]] |
| 2019 | 3. Quy mô lớn | F16, HGRID và Minipack: 16 plane 100G thay 4 plane 400G vì điện và optics, gấp 4 capacity, network phẳng hơn, region lên sáu tòa nhà. | [[meta-2019-f16-minipack]] |
| 2019 | 3. Quy mô lớn | Scribe chuyển storage từ HDFS sang LogDevice: hơn 2,5 TB/giây vào, nới thứ tự và cho mất ít log để giữ availability, write quota theo category. | [[meta-2019-scribe]] |
| 2019 | 3. Quy mô lớn | DHCPLB viết bằng Go thay Kea single-thread làm DHCP server, A/B test qua pool stable/candidate; ít hơn 10 lần server. | [[meta-2019-dhcplb-server]] |
| 2019 | 3. Quy mô lớn | Aria: table scan của Presto đẩy filter xuống connector, đổi thứ tự filter theo hiệu quả, skip dòng trong reader; prototype giảm khoảng 20% CPU. | [[meta-2019-aria-presto]] |
| 2019 | 3. Quy mô lớn | SLICK (dựng 2019, bài 12/2021): SLO store chung, dữ liệu một phút giữ hai năm trong MySQL đã shard, SLO làm tiêu chí incident; hơn 1.000 service. | [[meta-2021-slick-slo]] |
| 2020 | 4. Điều chỉnh | Viết lại facebook.com thành app React: atomic CSS (−80%), JS ba tầng, ngân sách JS, Relay preload, @stream/@defer. | [[meta-2020-facebook-com-tech-stack]] |
| 2020 | 3. Quy mô lớn | Shard Manager: nền tảng sharding dùng chung, interface add_shard/drop_shard, hàng chục triệu shard, bộ giải ràng buộc cho rebalance, phối hợp với bảo trì. | [[meta-2020-shard-manager]] |
| 2020 | 3. Quy mô lớn | Turbine quản lý stream processing: đặt task hai tầng qua shard manager, autoscaler dự đoán theo SLO, update job có tính ACID khi nhiều bên cùng sửa. | [[meta-2020-turbine]] |
| 2020 | 3. Quy mô lớn | Throughput autoscaling cho web tier: demand dự đoán cộng phần dồn khi mất region lớn nhất, supply đo bằng load test traffic thật; watchdog, reactive, giảm theo bước nhỏ; máy rảnh vào elastic compute. | [[meta-2020-throughput-autoscaling]] |
| 2020 | 3. Quy mô lớn | QUIC/HTTP/3 (mvfst) cho hơn 75% traffic internet: rollout từ traffic nội bộ rồi từng loại request; regression do heuristic của app tuned cho TCP. | [[meta-2020-quic]] |
| 2020 | 3. Quy mô lớn | Live cho broadcast chuyên nghiệp: ingest kiểu đài TV với stream dự phòng, request coalescing chống thundering herd ở edge, 7,2 triệu người xem đồng thời. | [[meta-2020-live-streaming]] |
| 2020 | 4. Điều chỉnh | Project LightSpeed: viết lại Messenger iOS quanh OS, SQLite/MSYS và server broker; core code từ 1,7 triệu xuống 360.000 dòng. | [[meta-2020-messenger-lightspeed]] |
| 2020 | 3. Quy mô lớn | Health Compass + Incident Tracker: một định nghĩa performance scenario cho mọi tool, phát hiện regression so release với release, gộp thành một task. | [[meta-2020-health-compass-incident-tracker]] |
| 2020 | 3. Quy mô lớn | Thay ntpd bằng chrony cho cả fleet; kiểm bằng 1PPS và thiết bị GNSS, từ khoảng 10 ms xuống khoảng 100 µs; dịch vụ public time.facebook.com. | [[meta-2020-ntp-time-service]] |
| 2020 | 3. Quy mô lớn | Async làm lại: delay tolerance mỗi job, queue riêng theo use case thay bảng MySQL, time shifting, batching, quota và rate limit trên pool multi-tenant. | [[meta-2020-async-computing]] |
| 2020 | 3. Quy mô lớn | 100% ZooKeeper lên Twine shared pool, kể cả ensemble Twine phụ thuộc: task controller NACK thao tác nguy hại quorum, lối thoát DR, kernel patch cho kswapd theo container. | [[meta-2020-zookeeper-twine]] |
| 2020 | 3. Quy mô lớn | Twine một control plane mỗi region tới một triệu máy, host profile, một loại máy nhỏ: tiết kiệm 18% điện, 17% TCO. | [[meta-2020-twine-shared-infrastructure]] |
| 2020 | 3. Quy mô lớn | Sửa phần cứng theo tầng (MachineChecker, FBAR, Cyborg, ticket), báo lỗi memory lai CMCI + SMI, ML đoán cách sửa. | [[meta-2020-hardware-remediation]] |
| 2021 | 3. Quy mô lớn | Phát hiện và khắc phục tự động lỗi PCIe trên hàng triệu linh kiện: ngưỡng theo nền tảng, khắc phục theo bậc, rate limit. | [[meta-2021-pcie-faults]] |
| 2021 | 3. Quy mô lớn | ZippyDB: key-value strong consistency trên RocksDB, Data Shuttle (Multi-Paxos), μshard để reshard trong suốt, tier wildcard đa tenant. | [[meta-2021-zippydb]] |
| 2021 | 4. Điều chỉnh | MySQL 5.6 sang 8.0: phân loại hơn 2.300 patch, chuẩn hoá row-based replication, migrate từng replica set theo năm bước có thể lùi, mất vài năm. | [[meta-2021-mysql-8]] |
| 2021 | 3. Quy mô lớn | Outage toàn cầu 4/10: lệnh bảo trì làm mất backbone, DNS server tự rút BGP, công cụ nội bộ chết theo; phải cử người tới data center, bật lại từ từ vì tải điện. | [[meta-2021-outage-4-thang-10]] |
| 2021 | 3. Quy mô lớn | FOQS: priority queue chung trên MySQL đã shard, lease, Prefetch Buffer, mô hình pull, namespace là đơn vị tenant; gần một nghìn tỉ item/ngày. | [[meta-2021-foqs]] |
| 2021 | 3. Quy mô lớn | Incident silent data corruption: một core CPU tính sai làm mất file khi giải nén; thu hẹp reproducer tới một core rồi đưa vào phát hiện cho cả fleet. | [[meta-2021-silent-data-corruption]] |
| 2021 | 3. Quy mô lớn | Peering tự phục vụ: OAuth PeeringDB, auditing queue, workflow cấu hình BGP session; hơn 1.400 session tự động. | [[meta-2021-peering-automation]] |
| 2021 | 3. Quy mô lớn | Network hose: lập kế hoạch backbone theo tổng ingress/egress mỗi data center thay vì traffic matrix từng cặp, reference demand set theo network cut. | [[meta-2021-network-hose]] |
| 2021 | 3. Quy mô lớn | Kangaroo: flash cache cho object rất nhỏ, KLog nhỏ gom ghi vào KSet, admission theo ngưỡng; miss −29% (paper SOSP). | [[meta-2021-kangaroo]] |
| 2021 | 3. Quy mô lớn | Power Loss Siren: switch rack báo mất điện khi còn pin, MySQL chủ động promote, web tier graceful shutdown (lỗi đỉnh giảm khoảng 100 lần); bỏ dãy rack cấp điện kép. | [[meta-2021-power-loss-siren]] |
| 2021 | 4. Điều chỉnh | FOQS từ regional sang global installation sau bão Florence 2018: queue node đi theo primary MySQL khi failover, routing service; migration Async không downtime (bài 1/2022). | [[meta-2022-foqs-disaster-ready]] |
| 2021 | 3. Quy mô lớn | Minesweeper: root cause analysis cho bug app bằng sequential pattern mining so trace lỗi với trace không lỗi; khoảng 85% đúng. | [[meta-2021-minesweeper]] |
| 2021 | 3. Quy mô lớn | Instagram Threads: route cả request ghi media tới region có backing store của write-through cache; send latency giảm khoảng 29%. | [[meta-2021-send-latency]] |
| 2021 | 3. Quy mô lớn | Routing BGP trong data center: AS number dùng lại, summarization phân cấp, backup path định sẵn, BGP agent tự viết qua emulation và canary. | [[meta-2021-bgp-data-center]] |
| 2021 | 3. Quy mô lớn | SSLWall bắt buộc encryption giữa service bằng eBPF trên mỗi host (passive trước, chặn sau); Transparent TLS cho phần đuôi qua proxy cục bộ. | [[meta-2021-enforcing-encryption]] |
| 2021 | 3. Quy mô lớn | TMO (production từ 2021, bài 2022): PSI + Senpai đẩy memory lạnh ra zswap hoặc SSD, thuật toán swap mới; tiết kiệm 20–32% memory mỗi server. | [[meta-2022-transparent-memory-offloading]] |
| 2022 | 4. Điều chỉnh | LLM: job training 128 → 4k GPU; cluster 24k H100 (2023), 129k H100 bằng cách dọn 5 DC. | [[meta-2025-tien-hoa-ha-tang]] |
| 2022 | 3. Quy mô lớn | Cache made consistent: Polaris đo bất biến từ phía client, consistency tracing; TAO từ 6 lên 10 số 9 nhất quán ở thang 5 phút. | [[meta-2022-cache-made-consistent]] |
| 2022 | 3. Quy mô lớn | ACS: dịch vụ xác thực ẩn danh multi-tenant (Twine, Thrift, ZippyDB); khoá riêng mỗi use case, giới hạn dùng lại credential, dithering + rate limiter toàn cục, cổng tự phục vụ và SDK. | [[meta-2022-anonymous-credential-service]] |
| 2022 | 4. Điều chỉnh | LogDevice sửa Flexible Paxos: leader election theo write set đã ghi bền, hết stuck recovery chặn read. | [[meta-2022-logdevice-flexible-paxos]] |
| 2022 | 3. Quy mô lớn | Tìm silent data corruption bằng opportunistic testing (theo bảo trì) và ripple testing (trong production); cần cả hai. | [[meta-2022-silent-errors]] |
| 2022 | 3. Quy mô lớn | Delta: object storage ít dependency cho bootstrap và DR, chain replication, apportioned queries, control plane tự sửa chain. | [[meta-2022-delta]] |
| 2022 | 4. Điều chỉnh | Owl gộp ba hệ phân phối hot content: data plane P2P, tracker tập trung quyết policy theo chunk; hơn 700 PB/ngày (theo Meta). | [[meta-2022-owl]] |
| 2022 | 3. Quy mô lớn | BellJar: test khôi phục trong môi trường bị cắt mọi thứ, mở lại theo allowlist, runbook thành test trong CI. | [[meta-2022-belljar]] |
| 2022 | 3. Quy mô lớn | Global capacity management cho 14 region: Global Reservations (solver MILP) và Regional Fluidity dời service theo demand source. | [[meta-2022-global-capacity-management]] |
| 2022 | 3. Quy mô lớn | Network Entitlement: quota bandwidth backbone theo service, region, class kèm SLO; phần vượt bị hạ class, chỉ drop khi congestion. | [[meta-2022-network-entitlement]] |
| 2022 | 3. Quy mô lớn | Tầng DPP tách khỏi trainer cho data ingestion của ML; feature flattening, reordering và FlatMaps cắt 35–45% power budget cho ingestion. | [[meta-2022-ml-data-ingestion]] |
| 2022 | 3. Quy mô lớn | Instagram đóng gói lại frame progressive thành ABR cơ bản thay vì transcode: chi phí giảm 94%, watch time encoding advanced tăng 33%. | [[meta-2022-instagram-video-compute]] |
| 2022 | 3. Quy mô lớn | Tulip: format logging binary trên Thrift, field ID do hệ thống gán và giữ vĩnh viễn, thay Hive Text và JSON. | [[meta-2022-tulip]] |
| 2022 | 3. Quy mô lớn | Code review: metric P75 Time In Review kèm guardrail Eyeball Time; Next Reviewable Diff, reviewer recommendation mới, Nudgebot. | [[meta-2022-code-review-time]] |
| 2022 | 3. Quy mô lớn | Quyết định đưa PTP vào mọi data center thay NTP: hardware timestamp, chỉ transparent clock, Time Appliance tự làm. | [[meta-2022-ptp-future-computing]] |
| 2022 | 3. Quy mô lớn | Kiến trúc PTP: Time Card, server ptp4u bằng Go hơn một triệu client mỗi máy, API fbclock trả Window of Uncertainty, linearizability check. | [[meta-2022-ptp-deployment]] |
| 2023 | 4. Điều chỉnh | MySQL Raft (FlexiRaft): leadership trong mysqld, binlog là replicated log; failover khoảng 2 giây thay vì 20–40 giây. | [[meta-2023-mysql-raft]] |
| 2023 | 3. Quy mô lớn | Hạ tầng cho Threads: ZippyDB reshard qua logical shard và dồn capacity nhờ multi-tenancy; Async chạy follow hàng loạt trong rate limit. | [[meta-2023-ha-tang-threads]] |
| 2023 | 3. Quy mô lớn | Migrate hơn 30.000 logging schema sang Tulip: mixed mode trên cùng stream, Reader cho consumer, shadow logger, tự chọn schema đã sẵn sàng. | [[meta-2023-tulip-migration]] |
| 2023 | 3. Quy mô lớn | Async tier làm lại: tailer cho từng nguồn push tới scheduler chung, delay service để stream giữ at-least-once. | [[meta-2023-async-computing-learnings]] |
| 2023 | 3. Quy mô lớn | Buck2 viết lại bằng Rust: rule Starlark tách khỏi core, một dependency graph incremental; build nhanh gấp đôi Buck1. | [[meta-2023-buck2]] |
| 2023 | 3. Quy mô lớn | Millisampler: tc filter eBPF lấy mẫu traffic ở chu kỳ 100 µs tới 10 ms trên mọi server. | [[meta-2023-millisampler]] |
| 2023 | 3. Quy mô lớn | Instagram Explore: retrieval Two Tower với ANN, rank hai tầng (distillation, MTML), tính sẵn giờ thấp điểm. | [[meta-2023-instagram-explore]] |
| 2024 | 3. Quy mô lớn | Hai cluster 24.576 GPU H100 (RoCE và InfiniBand) cho Llama 3; storage checkpoint trên Tectonic, scheduler theo topology. | [[meta-2024-genai-infrastructure]] |
| 2024 | 3. Quy mô lớn | Logarithm: service log multi-tenant hơn 100 GB/s, tách ingestion, query, storage theo tầng, dùng cho debug training AI. | [[meta-2024-logarithm]] |
| 2024 | 3. Quy mô lớn | Composable data management: execution engine Velox dùng chung cho hơn 10 engine, Presto hiệu quả hơn 3–10 lần. | [[meta-2024-composable-data-management]] |
| 2024 | 3. Quy mô lớn | Training LLM: Grand Teton sửa cho H100 700 W, capacity dự phòng để restart job, collective theo topology trên RoCE và InfiniBand. | [[meta-2024-llm-training-at-scale]] |
| 2025 | 3. Quy mô lớn | DrP: playbook điều tra thành code, tự chạy khi alert bắn; 300+ team, 50.000 phân tích/ngày, MTTR giảm 20–80% (theo Meta). | [[meta-2025-drp-root-cause]] |
| 2025 | 4. Điều chỉnh | Reliability phần cứng AI: Fleetscanner, Ripple, Hardware Sentinel tìm silent data corruption; reductive triage, hyper-checkpointing cho training. | [[meta-2025-do-tin-cay-phan-cung-ai]] |
| 2026 | 4. Điều chỉnh | Chuyển hệ ingestion MySQL → warehouse (CDC) sang dịch vụ tự quản: shadow → reverse shadow → dọn dẹp. | [[meta-2026-migrate-data-ingestion]] |
| 2026 | 3. Quy mô lớn | KernelEvolve: agent tìm kernel tối ưu cho GPU và MTIA bằng tree search + harness đánh giá; inference model quảng cáo tăng hơn 60% (bài 4/2026). | [[meta-2026-kernelevolve]] |
| 2026 | 3. Quy mô lớn | Capacity Efficiency: một nền tảng MCP tools + skills cho cả tìm cơ hội tối ưu lẫn sửa tiến hồi quy hiệu năng (FBDetect); hàng trăm MW thu hồi (bài 4/2026). | [[meta-2026-agent-capacity-efficiency]] |
| 2026 | 3. Quy mô lớn | World Cup 2026: đỉnh theo giờ nghỉ của trận; đệm capacity cấp trước, giảm cấp theo quốc gia, chặn lan xuống hệ dữ liệu; WhatsApp không dời tải liên vùng, không đóng băng deploy. | [[meta-2026-world-cup-ky-luc-traffic]] |
| 2026 | 4. Điều chỉnh | Instantaneous PowerLoss Storm: tắt điện tức thì cả region; Belljar và recovery kit cho circular dependency khi bootstrap Twine. | [[meta-2026-instant-power-loss-storm]] |
| 2026 | 4. Điều chỉnh | ZGateway: proxy không state trước ZippyDB, fan-in bị chặn, batching và coalescing giữa client, load shedding theo tenant. | [[meta-2026-zgateway]] |

## Concept liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[batching-va-round-trip]]
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[ci-va-build-quy-mo-lon]]
- [[coding-agent-trong-engineering]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[doi-ngon-ngu-va-runtime]]
- [[event-driven-va-message-queue]]
- [[failover-va-replica]]
- [[giao-dich-phan-tan]]
- [[ha-tang-tim-kiem]]
- [[he-thong-do-tre-thap]]
- [[hot-partition-va-thundering-herd]]
- [[kiem-thu-do-tin-cay]]
- [[kien-truc-frontend]]
- [[load-shedding-va-backpressure]]
- [[load-test-va-capacity]]
- [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]]
- [[migration-khong-downtime]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-ml]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[pipeline-du-lieu-va-analytics]]
- [[quan-ly-fleet-va-migrate-code]]
- [[query-planner-va-hieu-nang-truy-van]]
- [[realtime-va-fan-out]]
- [[scale-doc-truoc]]
- [[sharding-va-tach-database]]
- [[stream-processing]]
- [[su-co-va-postmortem]]
- [[tach-compute-va-storage]]
- [[thu-nghiem-ab-va-experimentation]]
- [[tu-dong-hoa-van-hanh]]
- [[vector-search-va-index-ann]]
- [[xac-thuc-va-phan-quyen]]
- [[xu-ly-su-co-va-on-call]]
