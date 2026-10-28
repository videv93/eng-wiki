---
type: concept
name: Tách compute khỏi storage
sources: [etcd-2017-trien-khai-tren-aws, alibaba-2019-thap-ky-database-phan-2, alibaba-2018-polardb-tien-hoa, yelp-2020-cassandra-kubernetes-operator, warpstream-2025-grafana-labs-kien-truc, warpstream-2025-robinhood-logging, warpstream-2026-delayed-sequencing, alibaba-2026-rocketmq-ha, github-2026-git-cho-agent, alibaba-2026-kafka-sang-iceberg, neon-2026-restore-theo-branch, anthropic-2026-managed-agents, flyio-2024-tigris-object-storage, duckdb-2026-ducklake-data-inlining, snowflake-2026-adaptive-warehouses, netflix-2014-presto-tren-aws, clickhouse-2024-data-warehouse-mot-nam-sau, duckdb-2026-ben-trong-bang-iceberg, duckdb-2026-ducklake-1-0, memgraph-2026-telemetry-stack, upstash-2026-redis-search, flyio-2025-litestream-revamped, warpstream-2024-byoc-secure-by-default, uber-2026-export-workload-tiet-kiem, zillow-2017-emr-autoscaling-spot, zillow-2018-clickstream-pipeline, hrt-2025-distributed-filesystem-research, janestreet-2026-fuse-storage-backend, discord-2022-super-disk, vercel-2026-fluid-compute-moi-hinh-dang]
---
# Tách compute khỏi storage

## Bài toán
Hệ có trạng thái kiểu cổ điển (database, broker Kafka, fileserver Git) đặt **dữ liệu bền trên đĩa của chính máy xử lý**. Máy đó vừa là compute vừa là storage, nên:
- **Dời compute là dời dữ liệu:** thêm node, thay node chết, scale theo giờ cao điểm đều phải chép dữ liệu, mất hàng giờ và tốn network.
- **Độ bền và năng lực phục vụ dính nhau:** muốn thêm năng lực đọc thì thêm một bản sao bền, mà bản sao nào cũng tham gia mọi lần ghi.
- **Cấp phát theo đỉnh:** đĩa và máy phải đủ cho lúc bận nhất, kể cả khi đêm và cuối tuần gần như rảnh.
- **Chi phí network giữa AZ:** replicate giữa các availability zone tốn tiền theo từng byte.

Tách ra nghĩa là durable layer (block storage qua network, storage dùng chung, object storage như S3, hay một log bền) giữ dữ liệu và độ bền, còn lớp compute **gần như không trạng thái**, có thể thêm, bớt, thay mà không chép dữ liệu. Đổi lại là latency (mỗi lần ghi phải qua network), phụ thuộc vào storage layer, và thường phải viết lại storage engine.

Trang này nói về **ranh giới giữa nơi xử lý và nơi giữ dữ liệu**. Cơ chế promote/failover trong một cluster ở [[failover-va-replica]]; kiến trúc nhiều vùng ở [[do-tin-cay-va-multi-region]]; chọn loại DB ở [[chon-database-theo-workload]].

## Diễn tiến theo thời gian
- **2014 · Netflix:** data warehouse đặt trên S3 nên nhiều cluster (dài hạn hay tạm) cùng đọc một dữ liệu; thêm Presto chỉ là dựng một cluster compute cách ly hoàn toàn khỏi Hadoop, không dùng đĩa, đọc cùng S3. Muốn co cluster ngoài giờ nhưng Presto chưa rút node êm được. [[netflix-2014-presto-tren-aws]]
- **2017 · etcd:** hướng dẫn chạy etcd trên EC2 nêu đánh đổi cơ bản ở mức đĩa: **EBS** (đĩa qua network) có vòng đời tách khỏi máy, tách ra và snapshot được, nên một etcd một node trên EBS đã khá bền; **instance store** (gắn thẳng vào host) nhanh và ổn định hơn nhưng mất theo máy. EBS dao động có thể làm cluster etcd mất ổn định. [[etcd-2017-trien-khai-tren-aws]]
- **2017→2018 · Alibaba:** tranh luận nội bộ kéo dài về tách compute khỏi storage ở DB layer; lý do quyết định: compute gắn với storage thì dời compute là phải dời dữ liệu, không co giãn tối đa được. Double 11 năm 2018 dùng tách compute/storage trên diện rộng, cho phép online mượn tài nguyên của offline. [[alibaba-2019-thap-ky-database-phan-2]]
- **2017 · Zillow:** S3 làm HDFS cho mọi cluster ETL/analytics/ML; scale down từng giết node đang giữ shuffle Spark trên đĩa cục bộ, phải đổi sang terminate khi task xong. [[zillow-2017-emr-autoscaling-spot]]
- **2018 · Alibaba:** **PolarDB** (cùng hướng Amazon Aurora 2014): một node ghi, nhiều node đọc chung **một bản dữ liệu** trên storage dùng chung; replication vật lý bằng redo log, thêm read node không cần chép dữ liệu, trễ mức mili giây, failover dưới 30 giây. Điều kiện: network RDMA, chunk server nhiều bản sao bằng Parallel-Raft. [[alibaba-2018-polardb-tien-hoa]]
- **2018 · Zillow:** clickstream chuyển từ bảng Redshift sang bảng Hive trên Parquet/S3 với Hive Metastore trên RDS dùng chung, để dựng và tắt cluster Spark theo job. [[zillow-2018-clickstream-pipeline]]
- **2020 · Yelp:** Cassandra lên Kubernetes bằng operator, dữ liệu trên EBS gắn lại được, nên thay node đơn giản hơn nhiều. Nhưng vẫn **"compute theo dữ liệu"**: volume rải qua AZ trước, pod tạo cùng AZ với volume, vì stream dữ liệu rất đắt. [[yelp-2020-cassandra-kubernetes-operator]]
- **2020→2025 · Fly.io (Litestream):** DB nhúng (SQLite) nhưng dữ liệu bền nằm ở object storage; kế hoạch đọc trang thẳng từ S3 qua VFS làm read replica. [[flyio-2025-litestream-revamped]]
- **2022 · Discord:** Persistent Disk của GCP (network disk, 1–2 ms) làm queue đọc của ScyllaDB dồn khi tải cao; Local SSD nhanh nhưng mất dữ liệu khi host hỏng, không snapshot. Ghép bằng `md`: RAID0 các Local SSD, RAID1 với Persistent Disk đánh dấu `write-mostly`, nên đọc từ local, ghi vào cả hai. Cache kernel (`dm-cache`, `bcache`) bị loại vì bad sector trên đĩa cache làm hỏng thao tác đọc. [[discord-2022-super-disk]]
- **2024 · Fly.io (Tigris):** object storage tương thích S3 dựng trên hạ tầng Fly.io: FoundationDB mỗi region giữ metadata, NVMe volume làm cache byte, queue kiểu QuiCK phân phối object tới region có nhu cầu và tới S3; object dưới khoảng 128 KB toàn cầu ngay. Fly.io không tự làm mà hợp tác vì, theo họ, không làm tốt hơn S3 được. [[flyio-2024-tigris-object-storage]]
- **2024 · ClickHouse:** DWH nội bộ chạy 24/7 vì job nạp mỗi giờ; định dùng compute-compute separation (nhiều service compute chung một kho): service chỉ đọc cho BI, service đọc-ghi 24/7 cho ETL quan trọng, service khác cho ETL mỗi ngày, tắt được khi rảnh. [[clickhouse-2024-data-warehouse-mot-nam-sau]]
- **2024 · WarpStream (nhà cung cấp):** hệ quả bảo mật của tách compute/storage và dữ liệu/metadata: BYOC mà nhà cung cấp không cần quyền vào hạ tầng khách, vì agent không trạng thái chỉ cần một bucket và kết nối outbound. [[warpstream-2024-byoc-secure-by-default]]
- **2025 · Grafana Labs (qua WarpStream):** ingester của Mimir vừa nhận ghi vừa phục vụ đọc, giữ WAL cục bộ trên volume; query nặng làm nhiễu ghi. Thiết kế lại đặt **Kafka giữa write path và read path** để chúng hỏng độc lập; riêng Grafana Cloud chọn WarpStream (Kafka trên object storage) vì phí network giữa AZ làm chạy đa AZ diện rộng quá đắt. Load test 1,5 GiB/s ghi, 7,5 GiB/s đọc (fan-out 4). [[warpstream-2025-grafana-labs-kien-truc]]
- **2025 · Robinhood (qua WarpStream):** log tải theo giờ giao dịch chứng khoán; Kafka trên EBS không co giãn. Chuyển sang Kafka trên S3, Agent stateless với HPA theo từng AZ, batch lớn (latency 0,2 → 0,45 giây): **rẻ hơn 45%** (hết phí giữa AZ, compute −36%, storage −13%), hết under-replicated partition. [[warpstream-2025-robinhood-logging]]
- **2025 · HRT:** Lustre/NFS/appliance không theo kịp hàng trăm PB; tự xây filesystem Blobby (theo Tectonic): client C++ nói thẳng với chunk server, erasure coding 6+3, copyset, metadata trên FoundationDB sau proxy, dịch vụ nền shepherd/repair/prober; cluster NVMe và HDD. [[hrt-2025-distributed-filesystem-research]]
- **2026 · WarpStream:** cái giá của dữ liệu chỉ nằm trên object storage là latency (p99 produce mặc định khoảng 400 ms). Ack ngay khi file đã bền, làm sequencing bất đồng bộ (Lightning Topics): median 33 ms với S3 Express One Zone; cùng cơ chế cho Agent nhận produce khi Control Plane sập. [[warpstream-2026-delayed-sequencing]]
- **2026 · Alibaba (RocketMQ):** chọn **không** làm node stateless (phải viết lại storage engine, WAL chung, object storage) và không thêm replica ở application layer. Giữ một replica trên cloud disk, cho node dự bị Multi-Attach đĩa từ trước và rào quyền ghi bằng NVMe Persistent Reservation: phục hồi từ vài phút xuống vài giây mà không đổi lõi Broker. [[alibaba-2026-rocketmq-ha]]
- **2026 · GitHub:** Spokes giữ mỗi repo đầy đủ trên đĩa của năm fileserver, mỗi bản đều là source of truth và đều phục vụ đọc, nên thêm replica để đỡ đọc làm push chậm đi. Thiết kế mới đặt bản có thẩm quyền trên **Azure Blob Storage**, đọc qua worker nhẹ có cache: mất một worker chỉ như một lần cache miss, throughput ghi cao tới 35 lần (benchmark nội bộ). [[github-2026-git-cho-agent]]
- **2026 · Alibaba (Kafka → Iceberg):** đưa việc đổ dữ liệu vào lake vào sát broker; vì lưu trữ bền nằm ở object storage, tầng compute bỏ được giao thức ISR nặng, replica follower chỉ là hot standby cho compute, node mới nhận việc nhanh. [[alibaba-2026-kafka-sang-iceberg]]
- **2026 · Neon:** compute Postgres không giữ bản bền; safekeeper (quorum nhận WAL), pageserver (dựng page tại mọi LSN), object storage (lịch sử bất biến). Restore thành **tạo branch tại một thời điểm**, thao tác metadata không phụ thuộc kích thước, thay cho dựng instance + nạp snapshot + replay WAL hàng giờ (theo Neon). [[neon-2026-restore-theo-branch]]
- **2026 · Anthropic:** Managed Agents ban đầu đặt session, harness và sandbox trong một container: container là **pet**, chết thì mất phiên, treo thì không gỡ được (chứa dữ liệu user). Tách **session log** ra ngoài, harness gọi sandbox như một tool (`execute`): container và harness đều thành cattle, harness chết thì `wake(sessionId)` đọc lại log và chạy tiếp; container chỉ cấp khi cần nên TTFT p50 giảm khoảng 60%, p95 hơn 90%. [[anthropic-2026-managed-agents]]
- **2026 · DuckDB Labs:** object storage đắt cho thao tác nhỏ, nên DuckLake giữ ghi nhỏ trong database catalog (Postgres, SQLite) và chỉ đổ ra Parquet trên S3 khi đủ lớn: mỗi cỡ ghi vào đúng storage layer. [[duckdb-2026-ducklake-data-inlining]]
- **2026 · Snowflake:** micro-partition bất biến trên storage từ xa làm mọi sửa nhỏ thành viết lại cả file; lớp delta đưa chi phí ghi về tỉ lệ với thay đổi. Giảm CPU xong thì chờ I/O lộ ra, phải chồng tải nền với xử lý (chờ I/O từ 1 phút 17 giây còn 14 giây trong một MERGE). [[snowflake-2026-adaptive-warehouses]]
- **2026 · DuckDB Labs:** (nhà cung cấp) hai cách giữ metadata của lake trên object storage: Iceberg để mọi thứ thành file bất biến, chỉ một con trỏ ở catalog thay đổi (nhiều engine độc lập cùng ghi, đổi lại cây metadata phình theo commit); DuckLake 1.0 để metadata trong database SQL (commit là giao dịch, ghi nhỏ inline được, đổi lại phụ thuộc và round-trip tới một DB trung tâm). [[duckdb-2026-ben-trong-bang-iceberg]] [[duckdb-2026-ducklake-1-0]]
- **2026 · Memgraph:** ClickHouse chỉ là bản dựng lại được từ S3: dữ liệu thô và Parquet đã gom nằm ở S3, nên dựng lại kho ở môi trường khác, đổi bảng, thêm bảng dẫn xuất không cần phát lại lưu lượng nạp. [[memgraph-2026-telemetry-stack]]
- **2026 · Upstash:** segment Tantivy không nằm trên đĩa cục bộ mà là key trên kho KV được nhân bản, nên index ở một region query được từ region khác. [[upstash-2026-redis-search]]
- **2026 · Uber:** với lakehouse trên object storage có phân lớp tự động, chi phí phụ thuộc cách dữ liệu bị đụng tới: một mẫu query hẹp chạy lặp trên toàn lịch sử quyết định storage layer của cả bảng. [[uber-2026-export-workload-tiet-kiem]]
- **2026 · Jane Street:** Isilon/VAST chạm trần scale; tự viết object store Depot cho nghiên cứu và FUSE server chỉ đọc bằng OCaml để công cụ POSIX cũ dùng được; ánh xạ tên dài và bundle nhiều đường dẫn sang POSIX, bỏ copy buffer: 30 MiB/s → 1,3 GiB/s. [[janestreet-2026-fuse-storage-backend]]
- **2026 · Vercel:** Fluid: lưu trữ bền (Drives) đi theo workload thay vì kẹt trên đĩa một máy, để đổi máy bên dưới mà vẫn tiếp tục ở phiên sau; Fluid images dùng snapshot VHS để resume thay vì boot (theo Vercel, máy tuỳ biến sẵn sàng trong mili giây). [[vercel-2026-fluid-compute-moi-hinh-dang]]

## Các lựa chọn và đánh đổi
| Câu hỏi | Lựa chọn | Ví dụ | Đánh đổi |
|---|---|---|---|
| Dữ liệu bền nằm ở đâu | Đĩa gắn liền máy (instance store, shared-nothing) | etcd 2017 (khi ưu tiên hiệu năng), Spokes trước 2026 | Nhanh, ổn định; dời/thay node phải chép dữ liệu, thêm bản sao để đọc làm chậm ghi |
| | Block storage qua network (EBS, cloud disk) | etcd 2017, Yelp 2020, RocketMQ 2026 | Đĩa sống lâu hơn máy, thay node dễ; latency cao và dao động hơn; vẫn gắn với AZ |
| | Storage dùng chung chuyên dụng (redo log, page) | PolarDB 2018, Neon 2026 | Thêm reader không chép dữ liệu, failover nhanh; phải viết lại storage engine, cần network rất nhanh |
| | Object storage | WarpStream 2025–2026, GitHub 2026, Alibaba Kafka→Iceberg 2026 | Rẻ, bền, không phí giữa AZ, compute stateless; latency trăm ms, phải gom batch, cần metadata layer/sequencing riêng |
| Làm gì với latency của durable layer | Chấp nhận (workload không nhạy latency) | Robinhood 2025 (log) | Đơn giản nhất; không dùng cho hot path |
| | Gom batch lớn hơn | Robinhood 2025 | Rẻ hơn (ít request S3), latency tăng |
| | Ack khi đã bền, sắp thứ tự sau | WarpStream 2026 | Latency thấp; mất idempotent producer, transaction, thứ tự ngoài |
| | Storage class nhanh hơn (S3 Express One Zone) | WarpStream 2026 | Nhanh hơn; chỉ một AZ, đắt hơn |
| Có đáng tách không | Tách hẳn (viết lại engine) | PolarDB, Neon, WarpStream | Lợi ích lớn và lâu dài; công sức lớn, lệch khỏi bản cộng đồng |
| | Không tách, chỉ làm lại đường failover trên đĩa chung | RocketMQ 2026 | Giữ lõi đã chín, nâng phiên bản rẻ; vẫn một replica, vẫn gắn đĩa |
| Read path và write path | Chung một thành phần | Mimir trước 2025, Spokes | Ít thành phần; đọc nặng làm hỏng ghi |
| | Tách bằng log bền ở giữa | Mimir 2025 | Hỏng độc lập, scale độc lập; thêm một hệ phải vận hành |

## Quy tắc rút ra
1. Dấu hiệu nên tách: **thêm bản sao để phục vụ đọc làm ghi chậm đi**, hoặc thay một node chết mất hàng giờ vì phải chép dữ liệu. Khi đó độ bền và năng lực phục vụ đang bị ghép vào một cơ chế. [[github-2026-git-cho-agent]] [[alibaba-2019-thap-ky-database-phan-2]]
2. Tách xong, node compute chết chỉ là **một lần cache miss**; phục hồi và scale tính bằng giây thay vì giờ. [[github-2026-git-cho-agent]] [[neon-2026-restore-theo-branch]]
3. Durable layer ở xa thì mỗi ghi chậm hơn: hợp nhất với workload **chịu được latency** (log, analytics, lake), hoặc phải đổi ngữ nghĩa (ack khi bền, sắp thứ tự sau) để lấy lại latency. [[warpstream-2025-robinhood-logging]] [[warpstream-2026-delayed-sequencing]]
4. **Phí network giữa AZ** thường là lý do kinh tế mạnh nhất: ghi qua object storage xoá khoản replicate giữa AZ mà Kafka truyền thống phải trả. [[warpstream-2025-robinhood-logging]] [[warpstream-2025-grafana-labs-kien-truc]]
5. Compute stateless co giãn theo tải thật; với tải chu kỳ, **scale lên nhanh, scale xuống chậm**, và scale từng AZ riêng. [[warpstream-2025-robinhood-logging]]
6. Tách được read path khỏi write path là lợi ích riêng, nhiều khi quan trọng hơn chi phí: query nặng không còn làm hỏng ghi. [[warpstream-2025-grafana-labs-kien-truc]]
7. Khi lịch sử đã nằm bất biến ở durable layer, các thao tác đắt (restore, clone, thêm replica đọc) thành **thao tác metadata**. [[neon-2026-restore-theo-branch]] [[alibaba-2018-polardb-tien-hoa]]
8. Tách compute không xoá hẳn vị trí: block storage vẫn gắn với một AZ, nên lập lịch compute phải theo dữ liệu. [[yelp-2020-cassandra-kubernetes-operator]] [[etcd-2017-trien-khai-tren-aws]]
9. Không tách cũng là một lựa chọn hợp lý: nếu vấn đề chỉ là phục hồi chậm, làm lại **đường chuyển quyền ghi** trên đĩa chung (fencing ở storage layer) có thể đủ, mà giữ được lõi đã chín. [[alibaba-2026-rocketmq-ha]]

## Câu hỏi mở
- Phần lớn nguồn là nhà cung cấp (WarpStream, Neon, Alibaba Cloud) hoặc kể về thiết kế đang triển khai (GitHub 2026, Grafana 2025); chưa có nguồn kể **vận hành nhiều năm** sau khi tách, kể cả incident của chính storage layer (S3 chậm, region object storage sập). WarpStream 2025 về chịu incident region ([[warpstream-2025-chiu-su-co-region]]) trả lời một phần.
- Chi phí request object storage (PUT/GET, LIST) ở quy mô lớn so với khoản tiết kiệm phí giữa AZ: Robinhood 2025 chỉ nói tổng −45%, không tách khoản S3 API.
- Ngưỡng nào thì đáng viết lại storage engine (PolarDB, Neon) thay vì chỉ làm lại failover (RocketMQ 2026)? Hai nguồn Alibaba chọn hai hướng cho hai sản phẩm, không nguồn nào đối chiếu trực tiếp.
- Tail latency khi cache của worker nguội (sau deploy, sau scale lên) chưa có nguồn đo; liên hệ [[hot-partition-va-thundering-herd]] (tải do chính hệ thống tạo ra).
- Liên hệ: [[failover-va-replica]] (replica và độ bền), [[chi-phi-ha-tang]] (phí giữa AZ, cấp phát theo đỉnh), [[event-driven-va-message-queue]] (Kafka diskless), [[pipeline-du-lieu-va-analytics]] (lake trên object storage), [[scale-doc-truoc]] (thêm replica đọc), [[chon-database-theo-workload]].
- Liên hệ: [[batching-va-round-trip]] (durable layer đắt mỗi lần gọi buộc phải gom batch).
