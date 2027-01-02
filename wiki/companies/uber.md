---
type: "company"
name: "Uber"
years: "2015–2026"
sources: 80
---
# Uber

## Mạch tiến hoá
Một vòng đủ: monolith → microservices → tổ chức lại microservices. Năm 2012–2013 Uber có hai monolith; khi lên hàng trăm kỹ sư thì tách. Lý do chủ yếu là tổ chức. Năm 2015 họ có 500+ service và phải chuẩn hoá contract bằng Thrift [[uber-2015-soa]]. Storage layer đổi từ Postgres sang MySQL làm nền cho Schemaless, *theo Uber* vì write amplification, replication xuyên vùng và khó nâng cấp [[uber-2016-postgres-sang-mysql]]. Năm 2020, với ~2.200 service, họ gom thành 70 domain có layer, gateway, extension (DOMA) [[uber-2020-doma]]. Ở storage layer, M3DB chuyển sang placement theo subcluster để thu hẹp blast radius [[uber-2026-m3db-subcluster]]. Ở đỉnh bùng nổ (2016: 2.000 kỹ sư, khoảng 1.000 service, hơn 8.000 repo), Matt Ranney tổng kết những điều ước gì biết sớm: truyền context, tracing, log có cấu trúc, "chỉ dùng cà rốt, không dùng gậy" [[uber-2016-bai-hoc-2000-ky-su]]. Năm 2025 Uber đang hội tụ từ Peloton (Mesos, tự xây) về Kubernetes, ví dụ chuyển hàng nghìn phiên notebook mà không gián đoạn [[uber-2025-compute-len-kubernetes]]. Cũng năm 2026, Odin (điều phối workload stateful) chuyển từ cấp trọn core sang cấp lai core riêng và core chia sẻ để giảm cấp thừa cho workload bùng nổ [[uber-2026-hybrid-core-allocation]]. Cùng lúc lên cloud (từ 2/2023), Uber đưa máy Arm vào đội x86: phải gỡ circular dependency giữa công cụ build, CI và nền tảng stateful để build được ảnh đa kiến trúc [[uber-2025-arm-bootstrapping]], rồi chuyển hơn 2.800 service theo tier và zone bằng một hệ goal-state tự revert [[uber-2025-arm-multi-architecture]]. Cùng năm, internal network công ty chuyển sang stack giám sát open source với cấu hình sinh từ inventory [[uber-2026-monitoring-sang-observability]]. Trước đó, năm 2021, CI của monorepo Go bị một thay đổi lớn chặn cả merge queue hàng giờ; họ chuyển từ chặn theo giờ sang shard theo cây phụ thuộc và remote cache, để thay đổi ảnh hưởng toàn repo land dưới 15 phút [[uber-2022-giam-nua-ci-go-monorepo]]. Năm 2024, SubmitQueue (queue giữ main luôn xanh) được đổi chiến lược ưu tiên build, giảm 53% tài nguyên CI và 37% thời gian chờ [[uber-2025-giam-chi-phi-ci]]. Về bảo mật, hơn 150.000 secret được gom về kho do một đội sở hữu, có metadata và xoay vòng tự động [[uber-2025-quan-ly-secret-multi-cloud]]. Phân quyền giữa service đi qua Charter (policy tập trung, thực thi tại chỗ), mở rộng sang ABAC năm 2023 [[uber-2023-abac-charter]]. Năm 2026 Uber đăng loạt bài về nhiều tầng của hệ. Dữ liệu: Hudi từ khoảng 2015 đưa ACID và upsert vào data lake, nay 19.500 dataset [[uber-2026-hudi-data-lake-nghin-ty-ban-ghi]]; chuyển lake sang active-passive năm 2022 dồn nhân bản DR vào HiveSync [[uber-2026-nhan-ban-du-lieu-petabyte]]; database Hive nguyên khối được tách theo domain bằng đổi con trỏ [[uber-2026-database-federation-hive]]; COUNT(DISTINCT) chính xác vượt giới hạn 2 GB của JVM [[uber-2026-count-distinct-chinh-xac]]; query export toàn lịch sử được làm rẻ bằng sắp xếp và thống kê cột [[uber-2026-export-workload-tiet-kiem]]; một abstraction layer dữ liệu cho báo cáo quảng cáo [[uber-2026-data-abstraction-layer]]. Độ tin cậy: rate limit chuyển vào service mesh [[uber-2026-he-thong-rate-limiting]], bảo vệ quá tải DB chuyển xuống storage node với ưu tiên và PID [[uber-2026-quan-ly-tai-database]], error ownership chặn retry storm (incident 18/11/2025) [[uber-2026-chong-retry-storm]] dựa trên phân tích phụ thuộc fail-close [[uber-2026-phan-tich-phu-thuoc-service-mesh]], consumer proxy Kafka [[uber-2026-uforwarder-kafka-consumer-proxy]], và nhiều controller scale một workload để failover lấy capacity của tier thấp [[uber-2026-nhieu-horizontal-scaling-controller]]. Thanh toán: Gulfstream từ 2016 dựa trên money order bất biến và tổng bằng không [[uber-2026-payments-platform-10-nam]], tài khoản nóng giải bằng gom batch 250 ms [[uber-2026-xu-ly-tai-khoan-thanh-toan]]. Search: semantic search có blue/green hai cột [[uber-2026-delivery-search-platform]], gRPC trong OpenSearch [[uber-2026-grpc-opensearch]], latency giảm một nửa [[uber-2026-uber-eats-search-pipeline]]; feature logging cho ML [[uber-2026-feature-consistency-ml]]. Công cụ và bảo mật: JUnit 5 bằng OpenRewrite [[uber-2026-migrate-junit]], kho artifact lên SaaS [[uber-2026-artifact-storage]], stack Go 32 KB [[uber-2026-stack-allocation-go]], Ansible cho office network [[uber-2026-ansible-corporate-network]], Superuser Gateway [[uber-2026-superuser-gateway]], Verify with Wallet [[uber-2026-verify-wallet-dinh-danh]]. Agent: hơn 70% PR do agent, chi phí giữ ổn định bằng chọn model theo benchmark và cắt token [[uber-2026-software-factory]], tool cho agent qua MCP Gateway [[uber-2026-mcp-gateway]]. Năm 2025 Uber tự xây AI code review uReview vì Phabricator không hợp công cụ ngoài, tối ưu precision bằng pipeline nhiều bước [[uber-2025-ureview-ai-code-review]]. Hệ kế toán có chuỗi cổng riêng cho mỗi thay đổi, từ capture–replay tới shadow so bằng tiền và completeness check [[uber-2024-accounting-data-testing]]. Ở phía mobile, RAMEN thay polling bằng push có priority và TTL [[uber-2020-ramen-push-platform]], rồi đổi giao thức sang gRPC vì ack chậm hơn hạn của offer [[uber-2022-push-platform-grpc]]. API gateway chung cho mọi app từng nghẽn ở build và merge conflict, nên từ 2021 chỉ config được land [[uber-2021-scale-api-gateway]]. Năm 2024, lần nâng M3DB đầu tiên sau ba năm vẫn mất dữ liệu dù đã test bằng shadow traffic [[uber-2024-nang-cap-m3db]], còn Pinot có cách xoá thật key trong bảng upsert để giữ dữ liệu vô hạn [[uber-2024-pinot-xoa-upsert]]. Config động nằm trong Flipr (bài khoảng năm 2021), được giao qua host agent ghi xuống đĩa để service chạy tiếp khi Flipr sập [[uber-2021-flipr-dynamic-config]]. Về vị trí, năm 2016 Uber tra geofence bằng cách lọc theo thành phố rồi quét tuần tự [[uber-2016-geofence-go]], năm 2018 open source H3, lưới lục giác dùng để tính giá theo khu [[uber-2018-h3]]. Đầu 2016, dữ liệu chuyến đi trong Schemaless được nén bằng MessagePack và zlib [[uber-2016-nen-json-schemaless]]. Năm 2024, một team dùng Pinot để đếm số chuyến của từng người và phải thêm bloom filter mới chịu được tải [[uber-2024-dem-chuyen-bang-pinot]]. Năm 2020, Uber open source Piranha, công cụ tự sinh diff xoá feature flag hết hạn [[uber-2020-piranha-xoa-flag]]. Năm 2021, hệ quảng cáo của Uber Eats đếm click exactly-once bằng Flink, Kafka và Pinot [[uber-2021-exactly-once-quang-cao]]. Năm 2024, LedgerStore có hơn 2 nghìn tỉ index, chia theo mức nhất quán từng use case cần [[uber-2024-ledgerstore-index]]. Cũng trong 2024, Uber kể lại việc chuyển hơn một nghìn tỉ bản ghi sổ cái khỏi DynamoDB [[uber-2024-dynamodb-sang-ledgerstore]]. Năm 2023 load shedder Cinnamon thay QALM để khỏi cấu hình tay [[uber-2023-cinnamon-load-shedder]], tự ước lượng concurrency limit [[uber-2023-cinnamon-auto-tuner]]. Đầu 2020, pipeline gom session chạy kappa bằng cách cho Spark Streaming đọc thẳng từ Hive [[uber-2020-kappa-backfill-hive]]. Cùng năm 2020, Uber mô tả cách consumer Kafka đổi region mà không mất message [[uber-2020-kafka-da-region]]. Đầu 2017, Uber kể đường từ Merckx tới Jaeger khi số microservice vượt 2.000 [[uber-2017-jaeger]]. Năm 2024, Uber thử vector search trên OpenSearch với 1,5 tỉ item [[uber-2025-opensearch-vector-ty-item]]. Năm 2021, Uber mô tả bên trong Edge Gateway, nơi cấu hình được sinh thành code Go [[uber-2021-kien-truc-api-gateway]]. Năm 2023, Uber kể cách sửa ba lỗi chặn automation trên hàng chục nghìn node Cassandra [[uber-2023-van-hanh-cassandra]]. Năm 2024, Uber tự làm differential backup cho MyRocks vì công cụ sẵn có không hỗ trợ [[uber-2024-myrocks-differential-backup]]. Năm 2025, Uber kể hệ điều phối backup và restore thử chung cho mọi loại database [[uber-2025-continuous-backup-restore]]. Năm 2021, LedgerStore rời DynamoDB sang Docstore và chứng minh bằng checksum của từng cửa sổ thời gian [[uber-2021-dynamodb-sang-docstore]]. Năm 2023, một SSD cache trong DataNode giúp HDFS chuyển sang đĩa dung lượng lớn [[uber-2023-hdfs-datanode-cache]]. Năm 2024, HDFS Balancer được sửa thuật toán để theo kịp việc tháo node liên tục [[uber-2024-can-bang-hdfs-datanode]]. Bài 2022 kể cách mỗi proxy trong service mesh tự tính nên nối tới bao nhiêu backend [[uber-2022-dynamic-subsetting]]. Bài 2024 kể phần tiếp: request vốn đã chia đều, CPU lệch vì máy khác đời, nên phải cân theo tải thật [[uber-2024-can-tai-hardware-khac-nhau]]. Năm 2021, workflow engine Cadence được làm lại phần xử lý task để một team không làm chậm các team khác [[uber-2021-cadence-multi-tenant]]. Năm 2023, ETL chuyển sang chỉ tính phần đổi, nhờ Hudi [[uber-2023-incremental-etl-hudi]]. Cùng năm, Uber thử index tới từng dòng để không phải viết lại cả file Parquet [[uber-2023-parquet-copy-on-write]]. Ở mảng phân tích, năm 2021 Pinot bỏ được phụ thuộc cứng vào HDFS [[uber-2021-pinot-real-time-ingestion]], năm 2022 Presto có cache trên đĩa của worker [[uber-2022-presto-alluxio-local-cache]], và tới 2024 người dùng tự tạo bảng Pinot từ data lake [[uber-2024-pinot-low-latency]]. Về chất lượng dữ liệu, năm 2020 Uber chấm điểm bất thường cho cả bảng [[uber-2020-data-quality-monitor]], năm 2021 có một nền tảng test chung, từ sinh test tới đóng incident [[uber-2021-data-quality-platform]]. Năm 2019, app của Uber chuyển sang QUIC để bớt tail latency trên sóng di động [[uber-2019-quic]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2012 | 1. Khởi đầu | Monolith Python + Postgres; một sản phẩm (UberBLACK), một thành phố. | [[uber-2015-soa]] |
| 2015 | 2. Tăng trưởng | 500+ microservice; Thrift làm IDL, thư viện chịu lỗi theo mẫu Hystrix/Finagle. | [[uber-2015-soa]] |
| 2015 | 3. Quy mô lớn | Hudi: ACID, index + upsert, đọc tăng dần cho data lake; 2026: 19.500 dataset, 6 nghìn tỉ dòng/ngày, Metadata Table, Record Index thay HBase (bài 1/2026). | [[uber-2026-hudi-data-lake-nghin-ty-ban-ghi]] |
| 2015→2020 | 3. Quy mô lớn | RAMEN thay polling bằng push qua SSE: Node.js và gossip, rồi từ 2017 Netty, ZooKeeper, Helix; hơn 1,5 triệu kết nối, 250.000 message/giây. | [[uber-2020-ramen-push-platform]] |
| 2016 | 2. Tăng trưởng | Phần lớn DB chuyển sang Schemaless trên MySQL; Postgres còn lại ở bản 9.2. | [[uber-2016-postgres-sang-mysql]] |
| 2016 | 3. Quy mô lớn | 2.000 kỹ sư (1,5 năm trước là 200), khoảng 1.000 service, hơn 8.000 repo; nhiều ngôn ngữ (Node, Python, Go, Java); tracing lấy mẫu 1% (theo HighScalability). | [[uber-2016-bai-hoc-2000-ky-su]] |
| 2016 | 3. Quy mô lớn | Gulfstream: money order bất biến, tổng bằng không, bút toán kép, số dư strong consistency trên DynamoDB; 10 năm không kiến trúc lại (bài 8/2026). | [[uber-2026-payments-platform-10-nam]] |
| 2016 | 2. Tăng trưởng | Geofence: lọc theo thành phố rồi quét tuần tự, dữ liệu nằm trọn trong RAM mỗi máy; 170.000 QPS trên 40 máy. | [[uber-2016-geofence-go]] |
| 2016 | 2. Tăng trưởng | Chọn MessagePack với zlib cho Schemaless sau khi thử mọi cặp; mỗi chuyến nhỏ đi 86%. | [[uber-2016-nen-json-schemaless]] |
| 2017 | 3. Quy mô lớn | Tracing: Merckx → TChannel → Jaeger với client bốn ngôn ngữ và agent trên mỗi host. | [[uber-2017-jaeger]] |
| 2018 | 4. Điều chỉnh | Độ phức tạp bùng nổ: một incident phải điều tra qua ~50 service của 12 team. | [[uber-2020-doma]] |
| 2018 | 3. Quy mô lớn | H3: lưới lục giác nhiều cỡ cho tính giá và phân tích, open source. | [[uber-2018-h3]] |
| 2019 | 3. Quy mô lớn | QUIC thay TCP trong app, tail latency bớt 10–30%. | [[uber-2019-quic]] |
| 2020 | 4. Điều chỉnh | DOMA: 2.200 service → 70 domain, 5 layer, gateway, extension; onboarding nhanh hơn 25–50%. | [[uber-2020-doma]] |
| 2020 | 3. Quy mô lớn | Piranha tự sinh diff xoá feature flag hết hạn; khoảng 2.000 flag đã xoá trên Android và iOS. | [[uber-2020-piranha-xoa-flag]] |
| 2020 | 3. Quy mô lớn | Backfill pipeline session bằng chính job streaming, đọc từ Hive. | [[uber-2020-kappa-backfill-hive]] |
| 2020 | 3. Quy mô lớn | Kafka đa region: consumer active/active và active/passive, dịch offset qua uReplicator. | [[uber-2020-kafka-da-region]] |
| 2020 | 3. Quy mô lớn | Data Quality Monitor: một điểm bất thường cho mỗi bảng. | [[uber-2020-data-quality-monitor]] |
| 2021 | 3. Quy mô lớn | CI monorepo Go: chặn big change giờ cao điểm → shard theo root target → Buildkite + snapshot Git, container sống lâu → remote cache Buildfarm; land thay đổi toàn repo dưới 15 phút. | [[uber-2022-giam-nua-ci-go-monorepo]] |
| 2021 | 4. Điều chỉnh | API gateway hơn 1.500 endpoint nghẽn ở sinh code và merge conflict: chỉ land config, sinh code tăng dần, tách pipeline. | [[uber-2021-scale-api-gateway]] |
| 2021 | 3. Quy mô lớn | Flipr: hơn 350.000 property cho hơn 700 service, giao qua gateway và host agent ghi xuống đĩa. | [[uber-2021-flipr-dynamic-config]] |
| 2021 | 3. Quy mô lớn | Đếm event quảng cáo exactly-once bằng Flink, Kafka và Pinot. | [[uber-2021-exactly-once-quang-cao]] |
| 2021 | 3. Quy mô lớn | Edge Gateway: cấu hình trên UI, sinh thành code Go; bốn tầng xử lý mỗi request. | [[uber-2021-kien-truc-api-gateway]] |
| 2021 | 4. Điều chỉnh | LedgerStore đổi nền từ DynamoDB sang Docstore: 250 tỉ bản ghi, khoảng 300 TB. | [[uber-2021-dynamodb-sang-docstore]] |
| 2021 | 3. Quy mô lớn | Cadence xử lý task theo ưu tiên và queue ảo để cô lập từng khách. | [[uber-2021-cadence-multi-tenant]] |
| 2021 | 3. Quy mô lớn | Pinot nạp realtime không còn dừng khi HDFS chết. | [[uber-2021-pinot-real-time-ingestion]] |
| 2021 | 3. Quy mô lớn | Nền tảng data quality chung, 18.000 test, incident tự đóng. | [[uber-2021-data-quality-platform]] |
| 2022 | 3. Quy mô lớn | Data lake active-passive dồn nhân bản DR vào HiveSync (250 TB → 1 PB/ngày); sửa Distcp, năng lực ×5, chuyển 306 PB lên cloud (bài 1/2026). | [[uber-2026-nhan-ban-du-lieu-petabyte]] |
| 2022 | 4. Điều chỉnh | RAMEN chuyển từ SSE sang gRPC hai chiều để có ack ngay; latency kết nối p95 giảm ít nhất 45%. | [[uber-2022-push-platform-grpc]] |
| 2022 | 3. Quy mô lớn | Cỡ subset của proxy tự tính theo traffic. | [[uber-2022-dynamic-subsetting]] |
| 2022 | 3. Quy mô lớn | Cache Alluxio trên đĩa của worker Presto. | [[uber-2022-presto-alluxio-local-cache]] |
| 2023 | 4. Điều chỉnh | Bắt đầu đưa máy Arm (Ampere, OCI) vào đội x86: gỡ circular dependency của công cụ build, ảnh đa kiến trúc. | [[uber-2025-arm-bootstrapping]] |
| 2023 | 3. Quy mô lớn | Charter + authfx: policy tập trung, thực thi tại chỗ; ABAC với attribute store và CEL, 70 service. | [[uber-2023-abac-charter]] |
| 2023 | 3. Quy mô lớn | Tài khoản thanh toán nóng: gom batch 250 ms, một đọc một ghi mỗi lô, trên 30 cập nhật/giây/tài khoản (bài 3/2026). | [[uber-2026-xu-ly-tai-khoan-thanh-toan]] |
| 2023 | 4. Điều chỉnh | Failover lấy capacity từ tier thấp; CRD ServiceScale cho nhiều orchestrator scale cùng workload (bài 9/2026). | [[uber-2026-nhieu-horizontal-scaling-controller]] |
| 2023 | 3. Quy mô lớn | Cinnamon: load shedder không cấu hình, ưu tiên truyền từ edge, PID controller và priority queue. | [[uber-2023-cinnamon-load-shedder]] |
| 2023 | 3. Quy mô lớn | Auto-tuner của Cinnamon: inflight limit theo TCP Vegas, P90, covariance và chặn trên dưới. | [[uber-2023-cinnamon-auto-tuner]] |
| 2023 | 3. Quy mô lớn | Thay node Cassandra tự động đạt 99,99%; repair đưa vào trong database. | [[uber-2023-van-hanh-cassandra]] |
| 2023 | 3. Quy mô lớn | SSD cache trong DataNode để dùng đĩa từ 16 TB. | [[uber-2023-hdfs-datanode-cache]] |
| 2023 | 3. Quy mô lớn | ETL tăng dần bằng Hudi; bảng tài xế từ 220 xuống 39 phút mỗi lượt. | [[uber-2023-incremental-etl-hudi]] |
| 2023 | 3. Quy mô lớn | Copy-on-write trong file Parquet: chỉ viết lại page có dòng bị sửa (benchmark, chưa đưa vào Hudi). | [[uber-2023-parquet-copy-on-write]] |
| 2024 | 3. Quy mô lớn | SubmitQueue: ưu tiên build để thay đổi nhỏ vượt thay đổi lớn khi giao hoán (BLRD), dự đoán thời gian build; tài nguyên CI −53%, P95 chờ −37% (bài 2025). | [[uber-2025-giam-chi-phi-ci]] |
| 2024 | 3. Quy mô lớn | Kiểm thử hệ kế toán (khoảng 1,5 tỉ journal entry mỗi ngày): replay test, UAT, shadow so chênh lệch tiền, canary tối đa 2%, completeness check; 2023 không có accounting incident. | [[uber-2024-accounting-data-testing]] |
| 2024 | 3. Quy mô lớn | Nâng M3DB sau ba năm bằng benchmark và shadow traffic; production vẫn lộ latency ghi tăng và mất dữ liệu do cấu hình bootstrap. | [[uber-2024-nang-cap-m3db]] |
| 2024 | 3. Quy mô lớn | Xoá thật trong bảng upsert của Pinot: bỏ key khỏi RAM sau TTL, compaction khỏi đĩa; hơn 20 bảng giữ dữ liệu vô hạn. | [[uber-2024-pinot-xoa-upsert]] |
| 2024 | 3. Quy mô lớn | Đếm số chuyến theo thời điểm trên Pinot, 50 tỉ dòng; bloom filter theo segment, p99 khoảng 1 giây. | [[uber-2024-dem-chuyen-bang-pinot]] |
| 2024 | 3. Quy mô lớn | LedgerStore phục vụ hơn 2 nghìn tỉ index, chuyển từ DynamoDB sang Docstore. | [[uber-2024-ledgerstore-index]] |
| 2024 | 4. Điều chỉnh | Hơn một nghìn tỉ bản ghi sổ cái rời DynamoDB sau hai năm, không downtime. | [[uber-2024-dynamodb-sang-ledgerstore]] |
| 2024 | 3. Quy mô lớn | Prototype vector search 1,5 tỉ item trên OpenSearch: dựng index 12,5 → 2,5 giờ, P99 250 → dưới 120 ms. | [[uber-2025-opensearch-vector-ty-item]] |
| 2024 | 3. Quy mô lớn | Differential backup cho MyRocks bằng pool SSTable dùng chung; giảm 45% dung lượng. | [[uber-2024-myrocks-differential-backup]] |
| 2024 | 3. Quy mô lớn | HDFS Balancer chia nhóm theo percentile, nhanh hơn 5 lần. | [[uber-2024-can-bang-hdfs-datanode]] |
| 2024 | 4. Điều chỉnh | Load balancing theo tải backend tự báo và theo loại máy; CPU p99 giảm trung bình 12%. | [[uber-2024-can-tai-hardware-khac-nhau]] |
| 2024 | 3. Quy mô lớn | Tự phục vụ bảng Pinot dựng từ data lake, hơn 500 bảng. | [[uber-2024-pinot-low-latency]] |
| 2025 | 4. Điều chỉnh | Hội tụ về Kubernetes: chuyển phiên notebook DSW từ Peloton (Mesos) qua Federator; giữ package user bằng inotify + cài lại. | [[uber-2025-compute-len-kubernetes]] |
| 2025 | 4. Điều chỉnh | Hơn 2.800 service Go chạy trên Arm, gần 20% dung lượng OCI; chuyển theo tier, zone, tự động bằng goal-state. | [[uber-2025-arm-multi-architecture]] |
| 2025 | 3. Quy mô lớn | Nền tảng quản lý secret đa cloud: 150.000 secret, 25 → 6 kho, metadata, xoay vòng tự động 20.000/tháng, trao đổi secret với nhà cung cấp. | [[uber-2025-quan-ly-secret-multi-cloud]] |
| 2025 | 3. Quy mô lớn | Error ownership chặn retry storm: chỉ retry ở hop trên chủ lỗi; incident 18/11/2025 tránh khoảng 9,5 triệu request thừa (bài 9/2026). | [[uber-2026-chong-retry-storm]] |
| 2025 | 3. Quy mô lớn | Superuser Gateway: lệnh quyền cao qua PR, CI, người duyệt, backend giữ credential (từ cuối 2025, bài 2/2026). | [[uber-2026-superuser-gateway]] |
| 2025 | 3. Quy mô lớn | uReview: AI code review bốn bước (sinh, chấm confidence, lọc theo category, gộp trùng) trên Phabricator; phủ hơn 90% trong khoảng 65.000 diff mỗi tuần, hơn 75% comment được đánh giá hữu ích (bài 8/2025). | [[uber-2025-ureview-ai-code-review]] |
| 2025 | 3. Quy mô lớn | Backup và restore thử liên tục cho mọi loại database; RPO còn 4–24 giờ. | [[uber-2025-continuous-backup-restore]] |
| 2026 | 4. Điều chỉnh | M3DB: placement theo subcluster thu hẹp blast radius, bảo trì song song; thuật toán tham lam tránh skew. | [[uber-2026-m3db-subcluster]] |
| 2026 | 4. Điều chỉnh | Odin cấp CPU lai: core riêng + core chia sẻ cấp vượt, cpu.shares khi tranh chấp, scale tại chỗ. | [[uber-2026-hybrid-core-allocation]] |
| 2026 | 4. Điều chỉnh | Giám sát internal network: hệ thương mại → Telegraf + Prometheus/Thanos, cấu hình sinh từ inventory, tầng nhập alert gom trùng. | [[uber-2026-monitoring-sang-observability]] |
| 2026 | 3. Quy mô lớn | uForwarder: consumer proxy Kafka đẩy qua gRPC, gỡ head-of-line blocking chủ động, cô lập theo zone bằng header. | [[uber-2026-uforwarder-kafka-consumer-proxy]] |
| 2026 | 3. Quy mô lớn | Global Rate Limiter trong service mesh: drop theo tỉ lệ do control plane tính, khoảng 80 triệu request/giây; limit tự sinh từ traffic. | [[uber-2026-he-thong-rate-limiting]] |
| 2026 | 4. Điều chỉnh | Tách database Hive nguyên khối (16.000 dataset) theo domain bằng đổi con trỏ trong Metastore, sync metadata hai chiều. | [[uber-2026-database-federation-hive]] |
| 2026 | 4. Điều chỉnh | JUnit 4 → 5 bằng OpenRewrite trên Bazel: 75.000 class trong 4 tháng; thử AI cho migration không thành. | [[uber-2026-migrate-junit]] |
| 2026 | 3. Quy mô lớn | Semantic search Uber Eats: k mỗi shard, int7, Matryoshka; blue/green hai cột trong một index, kiểm model ID lúc phục vụ. | [[uber-2026-delivery-search-platform]] |
| 2026 | 3. Quy mô lớn | gRPC native trong OpenSearch (upstream): Bulk M3 p99 −60%, vector search p50 −53%. | [[uber-2026-grpc-opensearch]] |
| 2026 | 4. Điều chỉnh | Docstore/Schemaless: từ quota Redis ở query engine sang Cinnamon có ưu tiên + PID ở storage node; throughput dưới quá tải +80%. | [[uber-2026-quan-ly-tai-database]] |
| 2026 | 3. Quy mô lớn | Office network khoảng 5.000 thiết bị: Ansible ghi đè cấu hình về golden config mỗi đêm. | [[uber-2026-ansible-corporate-network]] |
| 2026 | 4. Điều chỉnh | Stack goroutine khởi đầu 32 KB qua patch runtime; một service CPU −16%. | [[uber-2026-stack-allocation-go]] |
| 2026 | 4. Điều chỉnh | Kho artifact tự host → SaaS + proxy xác thực có điều kiện, egress −99%. | [[uber-2026-artifact-storage]] |
| 2026 | 3. Quy mô lớn | Data Abstraction Layer cho báo cáo quảng cáo: bảng logic → bảng vật lý theo cửa sổ sẵn có; báo cáo mới dưới hai ngày. | [[uber-2026-data-abstraction-layer]] |
| 2026 | 3. Quy mô lớn | Verify with Wallet: phạm vi theo use case thực thi ở server, kiểm mật mã ISO 18013-5, xoay vòng chứng chỉ gốc. | [[uber-2026-verify-wallet-dinh-danh]] |
| 2026 | 3. Quy mô lớn | COUNT(DISTINCT) chính xác vượt giới hạn 2 GB của JVM bằng bitmap chia 65.536 khúc; backfill −65%. | [[uber-2026-count-distinct-chinh-xac]] |
| 2026 | 4. Điều chỉnh | Export (DSAR) quét toàn lịch sử giữ file hot; sắp xếp + thống kê cột Hudi để cắt file. | [[uber-2026-export-workload-tiet-kiem]] |
| 2026 | 4. Điều chỉnh | Software Factory: hơn 70% PR do agent, người dùng ×7 trong khi chi AI ổn định; chọn model theo benchmark, cắt token. | [[uber-2026-software-factory]] |
| 2026 | 4. Điều chỉnh | Latency search Uber Eats giảm một nửa: metric ATF, tách hydration, hedging, agent tối ưu latency. | [[uber-2026-uber-eats-search-pipeline]] |
| 2026 | 3. Quy mô lớn | Phân tích phụ thuộc fail-close bằng middleware yarpc đếm mọi lỗi thay cho trace lấy mẫu. | [[uber-2026-phan-tich-phu-thuoc-service-mesh]] |
| 2026 | 3. Quy mô lớn | Feature logging thay feature offline: lệch từ trên 10% xuống 0% ở 8 triệu QPS. | [[uber-2026-feature-consistency-ml]] |
| 2026 | 3. Quy mô lớn | MCP Gateway: hơn 800 server, 5.000 tool sinh từ IDL, tắt mặc định, phân quyền theo loại caller gồm agent. | [[uber-2026-mcp-gateway]] |

## Concept liên quan
- [[api-gateway-va-bff]]
- [[audit-log-va-compliance]]
- [[backup-va-restore]]
- [[bao-mat-ha-tang-va-secret]]
- [[batching-va-round-trip]]
- [[cache-va-invalidation]]
- [[cdc-va-lakehouse]]
- [[cdn-va-edge]]
- [[cell-based-va-blast-radius]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[ci-va-build-quy-mo-lon]]
- [[coding-agent-trong-engineering]]
- [[compression]]
- [[connection-pooling-va-database-proxy]]
- [[counter-va-aggregation-gan-dung]]
- [[data-quality-va-catalog]]
- [[data-retention-va-xoa-du-lieu]]
- [[deploy-va-release-an-toan]]
- [[deprecation-va-technical-debt]]
- [[do-tin-cay-va-multi-region]]
- [[doi-ngon-ngu-va-runtime]]
- [[event-driven-va-message-queue]]
- [[event-sourcing-va-cqrs]]
- [[failover-va-replica]]
- [[feature-flag-va-dynamic-config]]
- [[geospatial]]
- [[giao-dich-phan-tan]]
- [[ha-tang-tim-kiem]]
- [[he-thong-do-tre-thap]]
- [[hot-partition-va-thundering-herd]]
- [[idempotency-va-dedup]]
- [[job-queue-va-workflow]]
- [[key-value-store]]
- [[kiem-thu-do-tin-cay]]
- [[ledger-va-doi-soat-tien]]
- [[load-shedding-va-backpressure]]
- [[load-test-va-capacity]]
- [[migration-khong-downtime]]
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
- [[service-mesh-va-load-balancing]]
- [[sharding-va-tach-database]]
- [[sinh-id-phan-tan]]
- [[storage-engine]]
- [[stream-processing]]
- [[su-co-va-postmortem]]
- [[tach-compute-va-storage]]
- [[time-series-storage]]
- [[timeout-va-tail-latency]]
- [[tracing-phan-tan]]
- [[transport-protocol]]
- [[tu-dong-hoa-van-hanh]]
- [[vector-search-va-index-ann]]
- [[xac-thuc-va-phan-quyen]]
