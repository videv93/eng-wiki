---
type: concept
name: Chọn database theo workload
sources: [instagram-2011-sharding-ids, uber-2016-postgres-sang-mysql, dropbox-2016-magic-pocket, discord-2017-billions-messages, grab-2017-aws, grab-2022-orders-oltp-olap, discord-2023-trillions-messages, figma-2024-horizontal-sharding, instagram-2013-postgres-5-meo, slack-2018-workspace-preferences-eav, twitter-2023-scale-doc-users-db, shopify-2026-redis-sang-mysql, quora-2021-hbase-sang-myrocks, wix-2021-3-cach-migrate-db, airbnb-2025-du-lieu-da-san-pham, wix-2015-mysql-thay-nosql, alibaba-2019-thap-ky-tien-hoa-database, zomato-2016-feed-redis-sang-cassandra, expedia-2018-cassandra-sang-dynamodb, inngest-2026-migrate-foundationdb, planetscale-2026-lich-su-shard-postgres, alibaba-2019-thap-ky-database-phan-2, inngest-2026-foundationdb-phan-1, capitalone-2020-active-active-shared-nothing, triggerdev-2024-xmin-horizon-vacuum, triggerdev-2026-nang-cap-db-56tb, riotgames-2015-chat-phan-3-persistence, walmart-2017-scale-cassandra, cloudflare-2025-workers-kv-thiet-ke-lai, planetscale-2025-postgres-ha-cdc, twilio-2011-ha-cloud, capitalone-2021-dynamodb-resiliency, zerodha-2021-working-with-postgresql, gojek-2022-geo-search-10x, deno-2023-deno-kv-internals, tigerbeetle-2026-trillion-transactions, soundcloud-2014-roshi, soundcloud-2018-keeping-counts-in-sync, walmart-2019-member-transaction-history, stackoverflow-2009-architecture, cockroach-2026-pebble-value-separation, expedia-2016-aws-data-pipeline, github-2026-git-cho-agent, alibaba-2018-polardb-tien-hoa, walmart-2018-item-availability-analytics, tigerbeetle-2024-transaction-processing, memsql-2012-kien-truc, scylladb-2026-rust-driver-dynamodb, pinterest-2013-tu-0-den-hang-chuc-ty-pageview, netflix-2014-presto-tren-aws, netflix-2018-bai-hoc-cong-cu-observability, memgraph-2026-single-store-vector-index, bumble-2020-error-tracking-client]
---
# Chọn database theo workload

## Bài toán
Không có database tốt nhất, chỉ có database hợp với mẫu đọc/ghi ở một quy mô cụ thể. Mẫu đó thay đổi khi sản phẩm lớn lên. Ngoài ra, chuyên môn vận hành của đội cũng là một phần của "workload".

## Diễn tiến theo thời gian
- **2005→2016 · Alibaba:** thương mại (IBM/Oracle/EMC) → "De-IOE" sang MySQL tự sửa (AliSQL) + middleware TDDL để scale out và tự vá kernel (hot row, throttle SQL) → tự phát triển X-DB nhắm kiểu Spanner. Mỗi bước do đỉnh tải Double 11 và chi phí lưu trữ dẫn dắt. [[alibaba-2019-thap-ky-tien-hoa-database]]
- **2009 · Stack Overflow:** giữa lúc mọi người đổ sang NoSQL, giữ SQL Server. Theo HighScalability: NoSQL bắt lập trình viên tự viết aggregate, secondary index, giao dịch vượt một record, tự cập nhật mọi bản denormalize khi lỗi giữa chừng; chỉ đáng khi cần ghi khối lượng rất lớn. [[stackoverflow-2009-architecture]]
- **2011 · Instagram:** cân nhắc vài giải pháp NoSQL, cuối cùng giữ Postgres và tự shard. [[instagram-2011-sharding-ids]]
- **2011 · Twilio:** lưu trữ dữ liệu là bài toán khó nhất của SaaS cần scale; khuyên tách thành phần có/không trạng thái, tránh lưu khi được, archive mạnh tay, chọn SQL hay KV/S3 theo bài toán. [[twilio-2011-ha-cloud]]
- **2011 · Pinterest:** giai đoạn tăng gấp đôi mỗi 1,5 tháng chạy năm công nghệ DB với 3 kỹ sư, mỗi cái hỏng một kiểu; kiến trúc lại về MySQL, Redis, Memcache, Solr theo tiêu chí trưởng thành, đơn giản, ít kiểu hỏng. Ca tệ nhất của clustering: secondary mới tự nhận là primary ở 80%, mất 20% dữ liệu không biết phần nào. [[pinterest-2013-tu-0-den-hang-chuc-ty-pageview]]
- **2012→2017 · Grab:** RDS MySQL từ đầu; phân tích đi MySQL → Redshift → data lake S3 + EMR + Presto. Theo Grab, dưới 10 kỹ sư vận hành toàn bộ nhờ managed service. [[grab-2017-aws]]
- **2012 · MemSQL:** theo hai nhà sáng lập (cựu Facebook), Memcached đã giải đọc nhanh từ RAM còn ghi nhanh thì chưa; MemSQL giả định dữ liệu vừa RAM rồi chọn mọi thứ theo đó: lock-free, skip list thay B-tree, MVCC, SQL biên dịch sang C++. Cái giá lúc đầu: SQL hạn chế, chỉ READ COMMITTED, chưa có giao dịch xuyên shard. Benchmark của họ bị cộng đồng MySQL phản bác. [[memsql-2012-kien-truc]]
- **2013 · Instagram:** hơn 100 lần tải mà vẫn Postgres; dùng tính năng sẵn có (partial/functional index, pg_reorg, WAL-E) thay vì đổi DB. Instagram xử lý phân mảnh do MVCC bằng pg_reorg, cũng là vấn đề Uber nêu năm 2016. [[instagram-2013-postgres-5-meo]]
- **2014 · SoundCloud:** tự viết Roshi (khoảng 5.000 dòng Go) thay vì dùng Cassandra cho stream; theo SoundCloud, với bài toán hẹp và rõ, lời giải chuyên biệt rẻ hơn chi phí dịch bài toán sang hệ tổng quát và vận hành nó. [[soundcloud-2014-roshi]]
- **2014 · Netflix:** mỗi engine một vai trên cùng DW ở S3: Pig/Hive cho ETL production, Presto cho khám phá tương tác (cache không giúp vì truy vấn rời rạc trên 10 PB), Teradata cho báo cáo; Presto không làm được thì user quay về Hive/Pig. Chọn Presto sau benchmark bằng query thật của chính họ. [[netflix-2014-presto-tren-aws]]
- **2015→2017 · Discord:** MongoDB một replica set, chọn cố ý để ra sản phẩm trong 2 tháng nhưng luôn chừa đường thoát. 11/2015 đạt 100 triệu tin thì dữ liệu + index không còn vừa RAM. Discord **phân tích workload trước** (đọc ngẫu nhiên, đọc/ghi 50/50, ba kiểu server rất khác nhau) và **đặt yêu cầu** (scale tuyến tính, tự failover, ít bảo trì, p95 dưới 80ms, không cache tin trong Redis). Chỉ Cassandra thoả hết. [[discord-2017-billions-messages]]
- **2015 · Wix:** "MySQL là NoSQL tốt hơn" cho bài toán key/value (URL → site): blob cho mọi trường không index, không join, không transaction, mỗi query đọc một dòng. Khoảng 100 triệu bản ghi mỗi bảng, đọc 1–1,5 ms, active-active 3 DC. Theo Wix, nhiều người chọn NoSQL vì hype mà quên chi phí vận hành. [[wix-2015-mysql-thay-nosql]]
- **2015 · Riot Games:** chat LoL chọn MySQL lúc đầu vì quen; khi primary quá tải gặp đủ ba dấu hiệu: chỉ scale dọc được (FusionIO), SPOF, schema migration cần hàng giờ downtime. Xét MySQL shard, MySQL Cluster, Cassandra; chọn **Riak** (AP) và giải xung đột ghi bằng CRDT; slow query ở một shard từ hàng chục nghìn xuống dưới 50 mỗi ngày. [[riotgames-2015-chat-phan-3-persistence]]
- **2016 · Uber:** Postgres → MySQL (nền của Schemaless). *Theo Uber*, với Postgres 9.2:
  - khuếch đại ghi vì index trỏ vị trí vật lý;
  - replication vật lý tốn băng thông xuyên vùng;
  - một bug làm hỏng replica;
  - replica không có MVCC thật;
  - không nâng cấp được giữa các bản major.

  MySQL/InnoDB thắng nhờ index trỏ khoá chính, replication logic, buffer pool, thread-per-connection. Bài này gây tranh cãi và dựa trên bản cũ. [[uber-2016-postgres-sang-mysql]]
- **2016 · Dropbox:** build vs buy. Với ~500 PB và tăng 12 lần trong 4 năm, họ rời S3 cho nội dung file và tự xây Magic Pocket. *Theo Dropbox*, lý do là hiệu năng (tuỳ biến cả stack) và unit economics, đồng thời **vẫn giữ AWS** ở nơi hợp lý (ví dụ dữ liệu ở châu Âu). [[dropbox-2016-magic-pocket]]
- **2016 · Zomato:** feed từ Redis (khi đó thiếu HA phân tán) sang Cassandra; mẫu truy cập phải đổi thành **đọc một lần** vì latency kết nối Cassandra cao hơn khoảng 10–15 lần. Lần đầu thất bại vì EBS giới hạn IO. [[zomato-2016-feed-redis-sang-cassandra]]
- **2016 · Expedia:** DynamoDB với capacity đặt trước không hợp tải ảnh về theo đợt không đoán được độ lớn: vượt capacity gây lỗi (chỉ retry cứu dữ liệu), thời đó chỉ giảm capacity được bốn lần mỗi ngày, autoscaling cần 10 phút vượt ngưỡng. Team **chuyển sang Aurora** (hai năm sau một team khác của Expedia đi chiều ngược lại, Cassandra sang DynamoDB). [[expedia-2016-aws-data-pipeline]]
- **2017→2023 · Discord:** Cassandra 12 → 177 node, nhiều toil: hot partition, compaction tụt hậu, GC của JVM. Đến 2020 các DB khác đã sang ScyllaDB; cụm tin nhắn đi cuối cùng (5/2022), còn 72 node, p99 đọc 40–125ms → 15ms. [[discord-2023-trillions-messages]]
- **2017→2018 · Alibaba:** **tách compute khỏi storage** cho DB để mượn tài nguyên co giãn dịp đỉnh tải (dời compute không phải dời dữ liệu); điều kiện là mạng nhanh: 25 Gbit/s rồi RDMA. [[alibaba-2019-thap-ky-database-phan-2]]
- **2017 · Walmart:** theo Walmart, với Cassandra thì thiết kế schema có tác động lớn nhất; phải "quên" thói quen RDBMS: tránh đọc/ghi cả hàng, tránh đọc-sửa-ghi collection (tombstone), và tách Solr ra khỏi cụm Cassandra (cuối cùng thay bằng SolrCloud). [[walmart-2017-scale-cassandra]]
- **2018 · Slack:** JSON blob trong một bảng nóng (55 KB+) gây tải cho bảng dùng chung và làm cache bị invalidate cả khối; chuyển sang EAV (mỗi tuỳ chọn một hàng). [[slack-2018-workspace-preferences-eav]]
- **2018 · Expedia:** đánh giá Cassandra → DynamoDB: đổi khả năng tinh chỉnh (latency dưới 1 ms, batch nguyên tử) lấy vận hành managed và capacity planning tính được (khi đó 3.000 RCU / 1.000 WCU mỗi partition). Không nên chuyển nếu cần latency rất thấp, item lớn, hay soi được hot spot. [[expedia-2018-cassandra-sang-dynamodb]]
- **2018 · SoundCloud:** bộ đếm lượt nghe theo Lambda Architecture tăng dần trên Cassandra (SSTable cho batch, counter cho realtime); thử database cột, Fenwick tree, dịch vụ có trạng thái trên Kafka đều không đủ latency mili giây hoặc quá phức tạp, nên giữ thiết kế cũ. [[soundcloud-2018-keeping-counts-in-sync]]
- **2018 · Alibaba:** theo Alibaba, PolarDB (cùng hướng Aurora) chọn **một writer, nhiều reader** trên storage dùng chung thay vì database phân tán ghi đa điểm, vì đủ cho đa số OLTP mà né được độ phức tạp phân tán. [[alibaba-2018-polardb-tien-hoa]]
- **2018 · Walmart:** nhánh stream của dashboard còn hàng cần kho chịu **upsert dày** (tới khoảng 100 MB/giây) mà vẫn quét toàn bảng mỗi 6 giờ; chọn Cassandra, theo Walmart vì RDBMS không cho upsert và đọc đủ ổn định và team đã quen Cassandra. [[walmart-2018-item-availability-analytics]]
- **2018 · Netflix:** dữ liệu observability chọn kho theo cách đọc và tốc độ ghi; một tập dữ liệu để ở Elasticsearch cho dễ index nhiều trường, khi ghi tăng thì index chậm tới mức dữ liệu chưa có lúc query, chuyển sang Cassandra với ba khoá đọc định sẵn; dữ liệu cũ giữ ở Hive (rẻ nhưng phải quét). [[netflix-2018-bai-hoc-cong-cu-observability]]
- **2018 · Bumble:** kho lỗi client chọn Elasticsearch thay vì ClickHouse dù ClickHouse ghi nhanh và nén chuỗi tốt hơn: đầu 2018 ClickHouse chưa có xoá và cập nhật theo điều kiện (cần cho giữ sáu tháng và pipeline xử lý bất đồng bộ) và full-text search; đã có sẵn cụm Elasticsearch cho log. Cái giá: JVM và GC (gặp khi nâng 6.8 → 7.5), nén chuỗi kém. Sentry sau đó chuyển sang ClickHouse. [[bumble-2020-error-tracking-client]]
- **2019 · Walmart:** lớp đọc lịch sử đơn hàng chia truy vấn thành bốn hình dạng, mỗi hình dạng một kho trên Azure: tra khoá và lọc metadata → Cosmos DB, facet/group-by → Azure Search (latency cao), tổng hợp streaming → Databricks; Azure SQL bị loại vì không scale trong test. [[walmart-2019-member-transaction-history]]
- **2020 · CapitalOne:** phân loại kho trước khi chọn mô hình nhân bản: system of record, system of reference, read-only, nội dung tĩnh, cache, session state; mức hợp với active-active tăng dần theo thứ tự đó. [[capitalone-2020-active-active-shared-nothing]]
- **2021 · Quora:** HBase → MyRocks. Lý do dài hạn là **gom về một họ công nghệ** để dùng chung kiến thức và công cụ với MySQL; p99 một bảng giảm ~80ms → dưới 4ms. [[quora-2021-hbase-sang-myrocks]]
- **2021 · Wix:** Cassandra tự quản (partition theo chatroom bị hot spot, phải thêm secondary index và materialized view, ít người biết vận hành) → DynamoDB. Theo Wix: hiểu dữ liệu trước, gác công nghệ quen sang một bên. [[wix-2021-3-cach-migrate-db]]
- **2021 · CapitalOne:** đổi PostgreSQL sang DynamoDB chỉ vì một thuộc tính (active-active đa region); trả giá bằng thiết kế bảng theo access pattern, không có null và kiểu ngày, kém cho reporting. [[capitalone-2021-dynamodb-resiliency]]
- **2021 · Zerodha:** workload ghi theo đợt (99% ghi ban đêm) cho phép **tắt autovacuum** và tự vacuum theo cron, bỏ foreign key và ID tự tăng, denormalize để tránh JOIN trên bảng tỷ dòng; theo Zerodha, phần lớn vấn đề RDBMS là index và vacuum chứ không phải thiếu database phân tán. [[zerodha-2021-working-with-postgresql]]
- **2022 · Grab:** từ ghi đồng bộ vào DynamoDB + Aurora và giữ mãi, sang **tách OLTP/OLAP**:
  - DynamoDB cho đơn đang chạy (GSI dạng sparse, TTL 3 tháng, adaptive capacity cho hot key);
  - MySQL RDS cho lịch sử (partition theo tháng, giữ 6 tháng);
  - Kafka nối hai bên, xử lý trùng và sai thứ tự.

  [[grab-2022-orders-oltp-olap]]
- **2022 · Gojek:** dịch vụ tìm tài xế: Postgres không chịu được vị trí cập nhật vài giây một lần (re-index mỗi lần ghi) → Redis Cluster với lọc geo bằng Lua; chọn **PA/EL**, đổi tính đầy đủ lấy availability và latency. [[gojek-2022-geo-search-10x]]
- **2023 · Twitter:** bỏ framework tự xây Gizzard, chuyển sang MySQL + Vitess vì SLO và chi phí bảo trì. [[twitter-2023-scale-doc-users-db]]
- **2023 · Deno:** Deno KV xây trên **FoundationDB** (sharding, replication, serializable đã kiểm chứng) và tự thêm transaction layer cho cấu hình theo tenant, kiểu dữ liệu JS, giao dịch không tương tác. [[deno-2023-deno-kv-internals]]
- **2024 · Figma:** loại CockroachDB, TiDB, Spanner, Vitess và NoSQL. *Theo Figma*: mô hình quan hệ phức tạp, chuyên môn RDS Postgres tích luỹ nhiều năm, chỉ còn vài tháng đường băng. Họ hẹn đánh giá lại NewSQL khi có thời gian. [[figma-2024-horizontal-sharding]]
- **2024→2026 · Inngest (vì sao đổi):** viết tiêu chí trước (đúng trong điều kiện thật, scale ngang, cách ly noisy neighbor, vận hành rẻ, **quay lui được giữa rollout**) rồi mới so. Chọn FoundationDB vì ACID ghi xuống đĩa, đa luồng, đường đọc tách khỏi đường ghi, đã kiểm chứng ở Apple và Snowflake. [[inngest-2026-foundationdb-phan-1]]
- **2024 · Trigger.dev:** dùng Postgres làm job queue (Graphile Worker) được, tới khi vacuum không theo kịp bảng có tỷ lệ xoá cao. Năm 2026 họ rời Aurora sang Postgres trên NVMe cục bộ (PlanetScale Metal), vì trên ổ mạng vacuum tranh I/O với production và đổi tham số phải reboot cả cụm. [[triggerdev-2024-xmin-horizon-vacuum]] [[triggerdev-2026-nang-cap-db-56tb]]
- **2024 · TigerBeetle:** theo TigerBeetle, database đa dụng (Postgres, MySQL, SQLite) không scale được workload ghi sổ kép vì khoá dòng giữ qua round-trip tới ứng dụng; họ dựng database riêng với debit/credit là primitive, 8000 giao dịch mỗi request, chạy trong deterministic simulator. Đây là lập luận của nhà cung cấp, chưa có so sánh trên cùng workload. [[tigerbeetle-2024-transaction-processing]]
- **2025 · Shopify:** chiều ngược với "dùng kho chuyên dụng cho tốc độ": đưa reservation từ Redis về MySQL để có ACID với sổ tồn kho, nhờ `SKIP LOCKED` (trước đây không làm được). Theo Shopify, DB đang có có thể đủ cho loại khoá loại trừ lẫn nhau với throughput cao. [[shopify-2026-redis-sang-mysql]]
- **2025 · Airbnb:** data warehouse cho ba trụ sản phẩm: tách mô hình cho khái niệm đặc thù (listing, availability), gộp cho khái niệm xuyên suốt (thanh toán, tin nhắn); cấm mô hình lai. [[airbnb-2025-du-lieu-da-san-pham]]
- **2025 · Cloudflare:** Workers KV có hàng trăm tỷ giá trị, trung vị **288 byte**: với object dưới 1 KB, database hiệu quả hơn object storage, nên backend mới là distributed database (shard nhiều cụm, nhân 3), object lớn tới 25 MiB tự chuyển sang R2. [[cloudflare-2025-workers-kv-thiet-ke-lai]]
- **2025 · PlanetScale:** khi chọn giữa Postgres và MySQL, xét cả cách CDC tương tác với HA: slot của Postgres có thể ghim WAL và chặn switchover, GTID của MySQL thì không. Theo PlanetScale. [[planetscale-2025-postgres-ha-cdc]]
- **2025 · Cockroach Labs:** cùng một LSM, workload value lớn (hàng rộng, JSONB) trả giá compaction cao hơn hẳn; Pebble tách value lớn ra blob file (v25.4) và tách sớm phiên bản MVCC cũ, nhưng truy vấn `AS OF SYSTEM TIME` của optimizer ăn bớt phần lợi. [[cockroach-2026-pebble-value-separation]]
- **2026 · Inngest:** queue từ Valkey (RAM, thao tác đơn luồng) sang **FoundationDB** (transaction, trên đĩa): backlog lớn không còn là "khẩn cấp về bộ nhớ", nhiều executor lấy việc song song được. [[inngest-2026-migrate-foundationdb]]
- **2026 · PlanetScale (nhà cung cấp):** trục **shard tường minh hay tự động**: theo họ, Spanner, CockroachDB, Yugabyte giấu khoá shard nhưng khó đoán vị trí dữ liệu và latency, và không phải Postgres thật. [[planetscale-2026-lich-su-shard-postgres]]
- **2026 · TigerBeetle:** lập luận cho database **chỉ làm OLTP** (debit/credit, số nguyên thay vì chuỗi), working set nóng trong một replicated state machine scale dọc, dữ liệu lịch sử trên object storage ("diagonal scaling"). Bài của nhà cung cấp. [[tigerbeetle-2026-trillion-transactions]]
- **2026 · GitHub:** thay mô hình N bản repo trên đĩa cục bộ bằng **object storage (Azure Blob)** làm lớp bền, compute tối ưu cho thông lượng và latency; mất một worker chỉ như cache miss thay vì dựng lại bản sao. [[github-2026-git-cho-agent]]
- **2026 · ScyllaDB:** API tương thích DynamoDB không đủ: SDK của AWS giả định một endpoint managed nên dồn mọi request vào một node ScyllaDB. Driver Rust mới học topology và cân tải phía client, throughput cao hơn khoảng 58% (theo ScyllaDB, cụm 3 node). [[scylladb-2026-rust-driver-dynamodb]]
- **2026 · Memgraph (nhà cung cấp):** vector index nhúng trong graph DB thay cho vector store riêng: chung snapshot/WAL, khoá là con trỏ đỉnh, một bản vector; đánh đổi là giành RAM với đồ thị (bản 3.8.0 giảm 66–76% RAM so với bản trước). [[memgraph-2026-single-store-vector-index]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Ví dụ | Hợp khi | Cái giá |
|---|---|---|---|
| Giữ DB quan hệ, thêm tầng shard | Instagram, Figma, (Slack, GitHub ở [[sharding-va-tach-database]]) | Mô hình quan hệ phức tạp, có chuyên môn sẵn | Tự xây hoặc tự vá tầng proxy |
| NoSQL phân tán | Discord (Cassandra/Scylla), Grab (DynamoDB) | Truy cập theo khoá rõ ràng, ghi nhiều | Phải mô hình theo partition key; eventual consistency |
| Tách OLTP/OLAP | Grab 2022 | Hai mẫu truy vấn khác hẳn nhau | Pipeline đồng bộ, nhất quán sau |
| Đổi engine cùng họ | Postgres → MySQL (Uber), Cassandra → Scylla (Discord) | Engine cũ có hạn chế cụ thể, đo được | Migration lớn |
| Build vs buy hạ tầng | Dropbox | Quy mô cực lớn, workload đặc thù | Đội vận hành phần cứng |

## Quy tắc rút ra
1. **Phân tích mẫu truy vấn và traffic, viết yêu cầu, rồi mới chọn DB** (Discord 2017, Grab 2022).
2. Lựa chọn "để ra sản phẩm nhanh" là hợp lệ nếu biết mình đang vay nợ và có đường thoát (Discord với MongoDB).
3. Tách đường ghi nóng khỏi đường phân tích khi một DB không tối ưu được cả hai (Grab).
4. **Chuyên môn vận hành là tài sản.** Figma và Slack ở lại với engine quen thuộc vì lý do này.
5. Build vs buy phụ thuộc quy mô: dùng cloud khi còn nhỏ; tự xây chỉ khi quy mô và workload đặc thù đủ bù chi phí (Dropbox ~500 PB).
6. **Đổi DB không tự giải quyết vấn đề truy cập.** Discord nói hot partition vẫn có thể xảy ra trên Scylla nên thêm data service phía trên.
7. Lý do đổi DB của một công ty là đánh đổi trong bối cảnh của họ, không phải phán quyết về engine (Uber).
8. Retention là quyết định kiến trúc: giữ mọi thứ mãi mãi tốn tiền (Grab).
9. **Xem lại quyết định cũ khi engine tiến bộ.** Shopify đưa reservation từ Redis về MySQL nhờ `SKIP LOCKED`, điều không làm được 5 năm trước; Twitter thay Gizzard tự xây bằng Vitess.
10. **Kho chuyên dụng cho tốc độ có thể làm mất tính nguyên tử** với nguồn sự thật (Shopify: Redis và sổ tồn kho trên MySQL không cùng transaction).
11. **Giảm số loại kho dữ liệu là lý do chính đáng để migrate** (Quora HBase → MyRocks để dùng chung kiến thức và công cụ với MySQL; Shopify gom về MySQL).
12. **Database tính theo capacity đặt trước hợp tải đều; tải đột biến không đoán được độ lớn thì cân nhắc hệ khác** (Expedia 2016 rời DynamoDB sang Aurora). Giới hạn này thuộc về mô hình tính tiền thời đó, nên kiểm lại với phiên bản hiện tại. [[expedia-2016-aws-data-pipeline]]

## Câu hỏi mở
- Uber chọn MySQL, còn Instagram và Figma gắn bó với Postgres ở quy mô lớn. Từ toàn văn, các yếu tố Uber nêu (nhiều index + nhiều update, replication xuyên vùng, nâng cấp major) không được Figma nhắc tới; Figma thì dùng logical replication để nâng cấp major ([[figma-2023-db-growing-pains]]). Có thể là do khác workload và Postgres đã tiến bộ sau 9.2, nhưng **chưa có nguồn đối chiếu trực tiếp**. Cần ingest phản hồi của cộng đồng Postgres năm 2016.
- Liên hệ: [[vector-search-va-index-ann]] (vector index nhúng trong DB hay kho riêng), [[sharding-va-tach-database]], [[hot-partition-va-thundering-herd]], [[query-planner-va-hieu-nang-truy-van]] (plan sai vì thống kê trước khi kết luận phải đổi DB).
