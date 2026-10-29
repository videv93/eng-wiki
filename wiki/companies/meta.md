---
type: "company"
name: "Meta"
years: "2009–2026"
sources: 29
---
# Meta

## Mạch tiến hoá
Facebook khởi đầu trên LAMP với mỗi trường đại học một DB; mở rộng bằng Memcache, rồi TAO, rồi data center riêng, edge cạnh ISP và region nhiều toà nhà. Giai đoạn 2010–2020 là các ca góc của hệ phân tán: bất nhất cache giữa region, quản lý fleet hàng triệu máy, che lỗi phần cứng [[meta-2025-tien-hoa-ha-tang]]. Ở tầng MySQL, họ bật GTID cho mọi server năm 2014 và phải sửa MySQL để nâng cấp không downtime [[meta-2014-mysql-gtid]]. Năm 2026, hệ ingestion vài PB/ngày từ MySQL vào warehouse được chuyển từ pipeline do từng team sở hữu sang một dịch vụ do nền tảng quản lý, qua shadow và reverse shadow [[meta-2026-migrate-data-ingestion]]. Từ 2020, AI thay đổi mọi giả định về hạ tầng (cluster GPU sync thay vì phần cứng rẻ cộng phần mềm che lỗi) [[meta-2025-tien-hoa-ha-tang]]. Ở phía vận hành, năm 2025 Meta mô tả DrP, nền tảng biến playbook điều tra incident thành code chạy tự động khi alert bắn [[meta-2025-drp-root-cause]]. Ở tầng phần cứng, năm 2021 Meta mô tả cách tự phát hiện và khắc phục lỗi PCIe trên hàng triệu linh kiện, với rate limit để automation không rút máy hàng loạt [[meta-2021-pcie-faults]]. Một mốc sớm hơn: năm 2011–2013 Facebook gom các backend search riêng về Unicorn, một inverted index trên đồ thị xã hội, làm nền cho Graph Search [[meta-2013-graph-search]]. Ở tầng công cụ, Facebook năm 2018 chọn test theo xác suất học từ lịch sử thay vì theo phụ thuộc build [[meta-2018-predictive-test-selection]]; năm 2022 Meta kể cách đo và truy vết độ nhất quán của TAO, đưa nó từ 6 lên 10 số 9 [[meta-2022-cache-made-consistent]]. Ở frontend, năm 2020 facebook.com được viết lại từ PHP render ở server thành app phía client với ngân sách tài nguyên theo team [[meta-2020-facebook-com-tech-stack]]. Cũng năm 2026, agent được đưa vào hiệu năng hạ tầng: tạo PR sửa tiến cho hồi quy mà FBDetect bắt được và hiện thực cơ hội tối ưu [[meta-2026-agent-capacity-efficiency]], và tìm kernel tối ưu cho fleet phần cứng không đồng nhất [[meta-2026-kernelevolve]]. Ở tầng quyền riêng tư, năm 2022 Meta biến xác thực ẩn danh thành dịch vụ multi-tenant (ACS), với bài học về chi phí tăng theo traffic và đỉnh nhân tạo từ client gửi theo lịch [[meta-2022-anonymous-credential-service]]. World Cup 2026 là bài load testing lớn nhất: đệm capacity cấp trước, giảm cấp theo quốc gia, và lần đầu không đóng băng deploy trong sự kiện [[meta-2026-world-cup-ky-luc-traffic]]. Đợt 59 (đợt đầu của luồng timeline theo công ty, chỉ bài quyết định kỹ thuật và incident) dựng thêm nền móng. Lưu trữ đi từ Haystack cho ảnh [[meta-2009-haystack-luu-tru-anh]] tới TAO cho đồ thị [[meta-2013-tao]], Wormhole để phát thay đổi và invalidation [[meta-2013-wormhole-pubsub]], Presto cho phân tích [[meta-2013-presto]]. Database chuyển từ InnoDB sang MyRocks [[meta-2017-innodb-sang-myrocks]] [[meta-2018-messenger-storage]], lên MySQL 8 [[meta-2021-mysql-8]] và đổi replication sang Raft [[meta-2023-mysql-raft]]; ở giữa là Delos [[meta-2019-delos]] và ZippyDB [[meta-2021-zippydb]]. Lớp nền tảng gồm Twine [[meta-2019-twine]] và Shard Manager [[meta-2020-shard-manager]]; network có data center fabric [[meta-2014-data-center-fabric]]. Ba incident cho bài học liên quan nhau: config tự sửa gây thundering herd [[meta-2010-outage-config-error]], link nghẽn thành metastable do chính sách connection pool [[meta-2014-link-imbalance-metastable]] và outage backbone cùng DNS [[meta-2021-outage-4-thang-10]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2004 | 1. Khởi đầu | LAMP; mỗi trường đại học một DB; social graph liên trường; Memcache rồi TAO. | [[meta-2025-tien-hoa-ha-tang]] |
| 2009 | 2. Tăng trưởng | Haystack: gộp hàng trăm nghìn ảnh vào một file append-only, index trong RAM, mỗi lần đọc một I/O thay vì nhiều I/O metadata của NFS. | [[meta-2009-haystack-luu-tru-anh]] |
| 2010 | 3. Quy mô lớn | Nhiều DC, edge, region: cache invalidation giữa region, Twine/Shard Manager, Kraken/Taiji/Maelstrom. | [[meta-2025-tien-hoa-ha-tang]] |
| 2010 | 3. Quy mô lớn | Outage khoảng 2,5 giờ: hệ tự kiểm config coi giá trị là invalid, mọi client cùng hỏi lại database và xoá cache nên tải không dừng; phải cắt traffic mới thoát feedback loop. | [[meta-2010-outage-config-error]] |
| 2011–2013 | 3. Quy mô lớn | Unicorn mở rộng thành search engine (2011), mọi backend search cũ chuyển sang trước khi ra Graph Search (bài 3/2013); cạnh đồ thị làm từ khoá, static rank. | [[meta-2013-graph-search]] |
| 2012 | 3. Quy mô lớn | Link imbalance kéo dài hơn hai năm: connection pool MRU của TAO biến một link nghẽn thành trạng thái metastable; sửa bằng LRU và giới hạn tuổi connection (bài 11/2014). | [[meta-2014-link-imbalance-metastable]] |
| 2013 | 3. Quy mô lớn | TAO: service đồ thị xã hội với cache write-through hai tầng và MySQL chia hàng trăm nghìn shard; API nhỏ, eventual consistency mặc định. | [[meta-2013-tao]] |
| 2013 | 3. Quy mô lớn | Wormhole: pub/sub đọc binlog database, một stream mỗi shard, at-least-once, rewind; phát invalidation cho cache. Hơn 1 nghìn tỉ message/ngày. | [[meta-2013-wormhole-pubsub]] |
| 2013 | 3. Quy mô lớn | Presto: SQL tương tác trên warehouse hơn 300 PB, pipeline stage trong bộ nhớ thay MapReduce; theo Meta hơn Hive khoảng 10 lần. | [[meta-2013-presto]] |
| 2014 | 3. Quy mô lớn | GTID trên mọi MySQL (fb-mysql), báo 12 bug lên upstream; failover trong 30 giây không mất dữ liệu. | [[meta-2014-mysql-gtid]] |
| 2014 | 3. Quy mô lớn | Data center fabric: bỏ cluster, dùng pod 48 rack và bốn spine plane độc lập, cấu hình ở mức toàn network, tự phát hiện thiết bị, auto-remediation. | [[meta-2014-data-center-fabric]] |
| 2017 | 4. Điều chỉnh | InnoDB sang MyRocks cho UDB: replicate hai chiều, migrate từng replica set, lùi được; storage giảm một nửa. | [[meta-2017-innodb-sang-myrocks]] |
| 2018 | 3. Quy mô lớn | Predictive test selection: bắt hơn 99,9% hồi quy với khoảng 1/3 số test phụ thuộc bắc cầu; hiệu suất hạ tầng test gấp đôi. | [[meta-2018-predictive-test-selection]] |
| 2018 | 4. Điều chỉnh | Messenger từ HBase sang MyRocks trên flash cho hơn 1 tỉ tài khoản: state machine từng tài khoản, validate, revert; storage −90%, read latency thấp hơn 50 lần (theo Meta). | [[meta-2018-messenger-storage]] |
| 2019 | 3. Quy mô lớn | Delos: VirtualLog nối các log qua thao tác seal, hot-swap ordering ZooKeeper sang log native không downtime, latency giảm 10 lần cho Resource Broker. | [[meta-2019-delos]] |
| 2019 | 3. Quy mô lớn | Twine: một control plane mỗi vùng, Resource Broker, TaskControl cho service stateful, elastic compute mượn/thu hồi server; hướng tới một fleet toàn cầu. | [[meta-2019-twine]] |
| 2020 | 4. Điều chỉnh | Viết lại facebook.com thành app React: atomic CSS (−80%), JS ba tầng, ngân sách JS, Relay preload, @stream/@defer. | [[meta-2020-facebook-com-tech-stack]] |
| 2020 | 3. Quy mô lớn | Shard Manager: nền tảng sharding dùng chung, interface add_shard/drop_shard, hàng chục triệu shard, bộ giải ràng buộc cho rebalance, phối hợp với bảo trì. | [[meta-2020-shard-manager]] |
| 2021 | 3. Quy mô lớn | Phát hiện và khắc phục tự động lỗi PCIe trên hàng triệu linh kiện: ngưỡng theo nền tảng, khắc phục theo bậc, rate limit. | [[meta-2021-pcie-faults]] |
| 2021 | 3. Quy mô lớn | ZippyDB: key-value strong consistency trên RocksDB, Data Shuttle (Multi-Paxos), μshard để reshard trong suốt, tier wildcard đa tenant. | [[meta-2021-zippydb]] |
| 2021 | 4. Điều chỉnh | MySQL 5.6 sang 8.0: phân loại hơn 2.300 patch, chuẩn hoá row-based replication, migrate từng replica set theo năm bước có thể lùi, mất vài năm. | [[meta-2021-mysql-8]] |
| 2021 | 3. Quy mô lớn | Outage toàn cầu 4/10: lệnh bảo trì làm mất backbone, DNS server tự rút BGP, công cụ nội bộ chết theo; phải cử người tới data center, bật lại từ từ vì tải điện. | [[meta-2021-outage-4-thang-10]] |
| 2022 | 4. Điều chỉnh | LLM: job training 128 → 4k GPU; cluster 24k H100 (2023), 129k H100 bằng cách dọn 5 DC. | [[meta-2025-tien-hoa-ha-tang]] |
| 2022 | 3. Quy mô lớn | Cache made consistent: Polaris đo bất biến từ phía client, consistency tracing; TAO từ 6 lên 10 số 9 nhất quán ở thang 5 phút. | [[meta-2022-cache-made-consistent]] |
| 2022 | 3. Quy mô lớn | ACS: dịch vụ xác thực ẩn danh multi-tenant (Twine, Thrift, ZippyDB); khoá riêng mỗi use case, giới hạn dùng lại credential, dithering + rate limiter toàn cục, cổng tự phục vụ và SDK. | [[meta-2022-anonymous-credential-service]] |
| 2023 | 4. Điều chỉnh | MySQL Raft (FlexiRaft): leadership trong mysqld, binlog là replicated log; failover khoảng 2 giây thay vì 20–40 giây. | [[meta-2023-mysql-raft]] |
| 2025 | 3. Quy mô lớn | DrP: playbook điều tra thành code, tự chạy khi alert bắn; 300+ team, 50.000 phân tích/ngày, MTTR giảm 20–80% (theo Meta). | [[meta-2025-drp-root-cause]] |
| 2026 | 4. Điều chỉnh | Chuyển hệ ingestion MySQL → warehouse (CDC) sang dịch vụ tự quản: shadow → reverse shadow → dọn dẹp. | [[meta-2026-migrate-data-ingestion]] |
| 2026 | 3. Quy mô lớn | KernelEvolve: agent tìm kernel tối ưu cho GPU và MTIA bằng tree search + harness đánh giá; inference model quảng cáo tăng hơn 60% (bài 4/2026). | [[meta-2026-kernelevolve]] |
| 2026 | 3. Quy mô lớn | Capacity Efficiency: một nền tảng MCP tools + skills cho cả tìm cơ hội tối ưu lẫn sửa tiến hồi quy hiệu năng (FBDetect); hàng trăm MW thu hồi (bài 4/2026). | [[meta-2026-agent-capacity-efficiency]] |
| 2026 | 3. Quy mô lớn | World Cup 2026: đỉnh theo giờ nghỉ của trận; đệm capacity cấp trước, giảm cấp theo quốc gia, chặn lan xuống hệ dữ liệu; WhatsApp không dời tải liên vùng, không đóng băng deploy. | [[meta-2026-world-cup-ky-luc-traffic]] |

## Concept liên quan
- [[batching-va-round-trip]]
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[ci-va-build-quy-mo-lon]]
- [[coding-agent-trong-engineering]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[failover-va-replica]]
- [[ha-tang-tim-kiem]]
- [[hot-partition-va-thundering-herd]]
- [[kiem-thu-do-tin-cay]]
- [[kien-truc-frontend]]
- [[load-shedding-va-backpressure]]
- [[load-test-va-capacity]]
- [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]]
- [[migration-khong-downtime]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[pipeline-du-lieu-va-analytics]]
- [[quan-ly-fleet-va-migrate-code]]
- [[scale-doc-truoc]]
- [[sharding-va-tach-database]]
- [[su-co-va-postmortem]]
- [[tu-dong-hoa-van-hanh]]
- [[xac-thuc-va-phan-quyen]]
- [[xu-ly-su-co-va-on-call]]
