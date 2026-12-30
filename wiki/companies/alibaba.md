---
type: "company"
name: "Alibaba"
years: "2018–2026"
sources: 13
---
# Alibaba

## Mạch tiến hoá
Database của Alibaba đi qua ba giai đoạn, đều do đỉnh tải Double 11 dẫn dắt: thương mại (IBM/Oracle/EMC, 2005–2009) → "De-IOE" sang open source với middleware TDDL và AliSQL (2010–2015) → tự phát triển X-DB (từ 2016). Incident bán vượt tồn kho năm 2012 dẫn tới vá hot row trong kernel và stress test toàn hệ thống bằng shadow table năm 2013 [[alibaba-2019-thap-ky-tien-hoa-database]]. Phần 2 kể hot key ở cache Tair, làm ấm hệ thống trước đỉnh tải và tách compute khỏi storage năm 2017–2018 [[alibaba-2019-thap-ky-database-phan-2]]. Bài năm 2026 của Alibaba Cloud mô tả HA của PolarDB-X theo mức rủi ro và RPO/RTO [[alibaba-2026-polardb-x-ha]]. Bài 2021 của Alibaba Cloud mô tả hệ multi-active DR dựa trên kinh nghiệm nội bộ [[alibaba-2021-multi-active-dr]]. Bài 2025 về PolarDB (bản storage chia sẻ) mô tả failover bằng lease và I/O fence trên storage, giữ cả giao dịch đang chạy qua proxy [[alibaba-2025-polardb-smooth-switchover]]. Cùng hướng đó ở tầng messaging, năm 2026 team RocketMQ giữ một replica trên cloud disk và chỉ thiết kế lại đường failover bằng rào ghi ở storage layer, theo Alibaba từ vài phút xuống vài giây [[alibaba-2026-rocketmq-ha]]. Gốc của PolarDB được kể năm 2018: từ các bản RDS MySQL (cơ bản, HA qua binlog, tài chính với Raft) sang kiến trúc storage dùng chung theo hướng Aurora, để thêm read node không phải copy dữ liệu [[alibaba-2018-polardb-tien-hoa]]. Cùng năm 2026, team Messaging quảng bá việc đổ dữ liệu Kafka thẳng vào bảng Iceberg trên object storage, bỏ job ETL trung gian cho trường hợp chỉ cần chép [[alibaba-2026-kafka-sang-iceberg]]. Ở tầng microservice, framework RPC nội bộ HSF và hệ của Ele.me hội tụ về Dubbo3 open source năm 2021–2022 [[alibaba-2023-dubbo3-thay-hsf2]]. Kế hoạch của cuộc chuyển đó (10/2021) giải thích vì sao: đăng ký theo interface làm mỗi lần release sinh hàng nghìn thay đổi trên registry, nên Dubbo 3.0 chuyển sang theo ứng dụng, với metadata layer để client cũ và mới cùng chạy [[alibaba-2021-tien-hoa-dubbo-3]]. Order lịch sử của Taobao đi qua bốn thế hệ database, từ một Oracle tới X-Engine, và vẫn giữ kiến trúc tách đôi vì code cũ dựa vào nó [[alibaba-2020-taobao-nghin-ty-order]]. Double 11 năm 2017 chạy sau SLB thế hệ mới trên DPDK, đổi máy mà không đứt kết nối dài [[alibaba-2018-slb-dpdk]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2003→2018 | 4. Điều chỉnh | Order lịch sử của Taobao: Oracle, Oracle tách riêng, HBase, rồi X-Engine từ 2018 vì cần secondary index nhất quán. | [[alibaba-2020-taobao-nghin-ty-order]] |
| 2005 | 2. Tăng trưởng | Thời database thương mại (IBM minicomputer, Oracle, EMC); một máy, không chịu thảm hoạ. | [[alibaba-2019-thap-ky-tien-hoa-database]] |
| 2010 | 3. Quy mô lớn | De-IOE: TDDL + AliSQL trên x86/SSD; scale out; active-active xuyên thành phố. | [[alibaba-2019-thap-ky-tien-hoa-database]] |
| 2012 | 3. Quy mô lớn | Double 11: DB tồn kho quá tải, NIC đầy, bán vượt tồn kho hàng loạt. | [[alibaba-2019-thap-ky-tien-hoa-database]] |
| 2013 | 3. Quy mô lớn | Vá hot row tồn kho (xếp hàng/kiểm soát đồng thời); full-link stress test bằng shadow table. | [[alibaba-2019-thap-ky-tien-hoa-database]] |
| 2016 | 4. Điều chỉnh | Tự phát triển X-DB; dùng ECS public cloud và chạy lẫn online/offline cho đỉnh tải. | [[alibaba-2019-thap-ky-tien-hoa-database]] |
| 2016 | 3. Quy mô lớn | Hot key ở cache Tair → băm hot key ra cả cluster; giám sát theo giây, thu toàn bộ SQL. | [[alibaba-2019-thap-ky-database-phan-2]] |
| 2017 | 4. Điều chỉnh | Làm ấm DB/cache/ứng dụng trước 00:00; tách compute khỏi storage (Ceph, Pangu 2.0), RDMA năm 2018. | [[alibaba-2019-thap-ky-database-phan-2]] |
| 2018 | 3. Quy mô lớn | PolarDB (bài giới thiệu của nhà cung cấp): tách compute khỏi storage dùng chung, một writer nhiều reader, replication vật lý bằng redo log, failover dưới 30 giây (theo Alibaba). | [[alibaba-2018-polardb-tien-hoa]] |
| 2018 | 3. Quy mô lớn | Benchmark flash sale trên PostgreSQL: advisory lock từ chối ngay request thua, 391.000 request/giây so với 86.000 của NOWAIT. | [[alibaba-2018-flash-sale-advisory-lock]] |
| 2018 | 3. Quy mô lớn | L4 load balancer SLB chạy trên DPDK, sync session qua multicast. | [[alibaba-2018-slb-dpdk]] |
| 2021 | 3. Quy mô lớn | Bài nhà cung cấp: DR từ cold backup tới multi-active, unitization, chặn ghi khi chuyển. | [[alibaba-2021-multi-active-dr]] |
| 2021 | 4. Điều chỉnh | Kế hoạch Dubbo 3.0 hợp nhất HSF: khám phá service theo ứng dụng (metadata center để client cũ/mới cùng chạy), Triple trên HTTP/2, Thin SDK và Proxyless Mesh (bài 10/2021). | [[alibaba-2021-tien-hoa-dubbo-3]] |
| 2022 | 4. Điều chỉnh | (Blog Apache Dubbo) Thay HSF bằng Dubbo3: hơn 2.000 ứng dụng, 400.000 node trước Double 11 2022; Ele.me thay hệ tự xây; service discovery theo ứng dụng. | [[alibaba-2023-dubbo3-thay-hsf2]] |
| 2025 | 4. Điều chỉnh | Bài nhà cung cấp: PolarDB failover qua lease trên storage chia sẻ, giao dịch chạy tiếp qua proxy. | [[alibaba-2025-polardb-smooth-switchover]] |
| 2026 | 3. Quy mô lớn | Bài nhà cung cấp: HA của PolarDB-X (Paxos, 2 replica + logger), topology theo mức rủi ro. | [[alibaba-2026-polardb-x-ha]] |
| 2026 | 4. Điều chỉnh | Bài giới thiệu paper FSE 2026: RocketMQ failover không thêm bản sao, rào ghi bằng NVMe PR trên đĩa Multi-Attach, lease trên đĩa chung. | [[alibaba-2026-rocketmq-ha]] |
| 2026 | 3. Quy mô lớn | (Nhà cung cấp) Kafka × OSS Tables: bỏ job Flink chỉ để chép vào Iceberg, đưa schema, CDC upsert, file nhỏ, commit vào sát broker. | [[alibaba-2026-kafka-sang-iceberg]] |

## Concept liên quan
- [[batching-va-round-trip]]
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[do-tin-cay-va-multi-region]]
- [[failover-va-replica]]
- [[he-thong-do-tre-thap]]
- [[hot-partition-va-thundering-herd]]
- [[migration-khong-downtime]]
- [[nen-tang-noi-bo-cho-service]]
- [[order-inventory-va-reservation]]
- [[pipeline-du-lieu-va-analytics]]
- [[scale-doc-truoc]]
- [[service-mesh-va-load-balancing]]
- [[stream-processing]]
- [[su-co-va-postmortem]]
- [[tach-compute-va-storage]]
