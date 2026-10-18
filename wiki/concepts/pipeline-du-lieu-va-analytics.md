---
type: concept
name: Pipeline dữ liệu và analytics
sources: [pinterest-2014-analytics-pipeline, zillow-2016-streaming-data, walmart-2018-item-availability-analytics, linkedin-2019-data-pipeline-monitoring, twitter-2022-exabyte-len-gcp, shopify-2022-airflow, instacart-2023-item-availability-ml, instacart-2023-item-availability-kien-truc, allegro-2024-db-sang-data-warehouse, trivago-2024-image-migration-gcp, grab-2026-data-lake-iceberg, grab-2026-data-mesh-dpi, meta-2026-migrate-data-ingestion, notion-2026-spark-kubernetes-chi-phi, zalando-2026-chuyen-sang-flink, medium-2016-dynamodb-spark, slack-2026-emr-ssh-sang-rest, grab-2025-data-mesh-signals-marketplace, clickhouse-2025-cdc-timescale, grab-2026-data-mesh-certification, render-2026-workflows-data-pipeline, alibaba-2026-kafka-sang-iceberg, yahoo-2015-streaming-benchmark, spotify-2026-honk-migrate-dataset, duckdb-2026-ducklake-data-inlining, snowflake-2026-adaptive-warehouses, stripe-2019-canonical-log-lines]
---
# Pipeline dữ liệu và analytics

## Bài toán
Lúc đầu, báo cáo chạy thẳng trên DB production. Đến một lúc truy vấn phân tích làm chậm giao dịch, dữ liệu cần gộp từ nhiều nguồn, và có thêm người dùng mới (analyst, ML, khách hàng xem dashboard). Khi đó cần một **mặt phẳng dữ liệu thứ hai**, nằm ngoài đường request:
- **Đưa dữ liệu ra khỏi hệ online:** dump định kỳ, CDC, hay để service phát event? Không được làm hại DB nguồn, không được mất dòng.
- **Batch hay stream:** độ tươi đổi lấy độ phức tạp (trùng, trễ, state, checkpoint).
- **Điều phối:** hàng trăm tới hàng chục nghìn job phụ thuộc nhau, chia tài nguyên chung.
- **Đúng và kịp:** job "thành công" chưa chắc dữ liệu đủ và đúng giờ; lỗi ở một bảng lan sang mọi bảng hạ nguồn.
- **Chi phí:** compute batch và lưu trữ lake lớn dần theo dữ liệu chứ không theo người dùng.

Trang này nói về pipeline dữ liệu cho analytics, data warehouse/lake và chấm điểm offline. Messaging giữa các service (queue, outbox, consumer) ở [[event-driven-va-message-queue]]; pipeline log/metric cho vận hành ở [[observability-va-monitoring]]; index search là một dạng dữ liệu dẫn xuất riêng ở [[ha-tang-tim-kiem]].

## Diễn tiến theo thời gian
- **2014 · Pinterest:** analytics cho doanh nghiệp là pipeline **Hadoop MapReduce hằng ngày** (khoảng 100 job, Hive + Cascading, điều phối bằng Pinball) từ event Kafka trên S3 và object từ DB, ghi vào **HBase đã gộp sẵn** theo ngày/tuần/tháng. Pipeline mất tới 19 giờ; tăng tốc bằng checkpoint trung gian, giảm cỡ dữ liệu, tránh sort, cắt bản ghi ở khoá lệch. Row key đặt khoá phân tán đầu, ngày cuối. [[pinterest-2014-analytics-pipeline]]
- **2015 · Yahoo:** khoảng 2.300 node Storm; team Storm tự viết benchmark gần tải thật (Kafka → lọc → join Redis → đếm theo cửa sổ 10 giây, SLA 1 giây). Storm và Flink latency dưới giây, gần tuyến tính; Spark Streaming (micro-batch) latency bậc thang, đổi lấy thông lượng, và chọn độ dài batch tốn nhiều lượt đo. Theo Yahoo, không có bên thắng rõ. [[yahoo-2015-streaming-benchmark]]
- **2016 · Zillow:** đổi cách nghĩ từ bảng SQL Server sang **event stream**: producer tự viết lấy phần thay đổi mỗi giây từ checkpoint, Kinesis Firehose đổ vào **data lake S3**; producer có thể sinh trùng nên khử trùng ở hạ nguồn. [[zillow-2016-streaming-data]]
- **2016 · Medium:** đưa dữ liệu từ DynamoDB sang warehouse bằng Spark: **scan song song** theo partition (nhanh hơn khoảng 75%) kèm **giới hạn tốc độ** để không ăn hết read capacity của bảng production; backup ra S3 dạng JSON rồi nạp vào Redshift, Databricks. [[medium-2016-dynamodb-spark]]
- **2017→2024 · Slack:** Airflow chạy job trên EMR bằng **SSH vào master node** từ khoảng 2017; tới 2024 có hơn 700 job như vậy (zombie khi pod restart, tranh tài nguyên master, chặn Spark on Kubernetes). Chuyển hết sang nộp job qua REST (gateway Quarry → YARN; lệnh shell tuỳ ý chạy bằng YARN Distributed Shell) trên 8 region trong 3 quý, không downtime. [[slack-2026-emr-ssh-sang-rest]]
- **2018 · Walmart:** dashboard còn hàng theo dạng **lambda**: Kafka → Spark Streaming upsert vào Cassandra (tới khoảng 100 MB/giây) → Spark batch mỗi 6 giờ gộp ra Parquet cho Tableau. [[walmart-2018-item-availability-analytics]]
- **2018→2024 · trivago:** pipeline ảnh dời từ data center sang AWS (2018) rồi một phần sang GCP mà để DB chung, file ảnh và bảng ánh xạ ID ở chỗ cũ, thành ba môi trường. Lần cuối (2022→2024) **thiết kế lại** với Apache Beam/Dataflow, ID sinh trong DB; đổi ảnh chính từ khoảng một ngày xuống vài giây. Theo trivago, Kinesis → Lambda là mẫu "đang thịnh" không hợp, làm chậm và đắt. [[trivago-2024-image-migration-gcp]]
- **2019 · LinkedIn:** sau một migration, ingest Kafka bootstrap lại bốn ngày dữ liệu mà job vẫn báo thành công; 1,5 ngày sau người dùng mới phát hiện, gần hai tuần mới đuổi kịp. Đổi sang **chỉ số theo dataset** (ingestion lag, mất dữ liệu theo mapper, data availability) và auto-remediation. [[linkedin-2019-data-pipeline-monitoring]]
- **2019→2022 · Twitter:** mỗi team tự đưa dữ liệu HDFS vào BigQuery mất khoảng 2 tuần mỗi dataset; chuyển sang **framework ingest tập trung theo cấu hình** (Dataflow, Airflow) cho hơn 1.000 dataset, còn khoảng 1 giờ mỗi dataset (5/2022). [[twitter-2022-exabyte-len-gcp]]
- **2019 · Stripe:** canonical log line gửi bất đồng bộ theo schema protobuf vào Kafka → S3 → Presto/Redshift: dữ liệu vận hành thành dữ liệu analytics (ví dụ tỉ lệ phiên bản client) và nuôi dashboard cho khách. [[stripe-2019-canonical-log-lines]]
- **2022 · Shopify:** Airflow dùng chung hơn 10.000 DAG, 150.000 lượt chạy/ngày: parse DAG trên GCS nghẽn (chuyển sang NFS), metadata phình (xoá quá 28 ngày), cần manifest chủ sở hữu, DAG policy, **lịch ngẫu nhiên tất định** để khỏi dồn đầu giờ, pool và queue riêng. [[shopify-2022-airflow]]
- **2023 · Instacart:** job batch chấm điểm còn hàng cho **mọi** item mỗi 2–4 giờ từ Snowflake quá đắt và trễ; chuyển sang **lịch phân tầng theo độ nóng** (khoảng 1% item chấm hằng giờ và real-time, còn lại hằng ngày), chi phí tính toán giảm khoảng 80%. Điểm được nạp vào DB phục vụ bằng full sync vài lần mỗi ngày cộng **lazy refresh khi item hiện trong search**, giảm 2/3 tải ingest. [[instacart-2023-item-availability-ml]] [[instacart-2023-item-availability-kien-truc]]
- **2024 · Allegro:** copy Postgres → BigQuery khi GCP không nối thẳng được tới DB: loại outbox + Debezium vì khó đảm bảo không mất/trùng; chọn **batch theo khoảng thời gian**, load vào bảng tạm rồi chèn idempotent, **so số dòng** sau mỗi lần. [[allegro-2024-db-sang-data-warehouse]]
- **2024→2025 · Grab:** data mesh (Signals Marketplace) từ 2024: chủ sở hữu theo domain, hợp đồng dữ liệu, **chứng nhận** bảng; chỉ số north star là tỉ lệ query vào bảng đã chứng nhận (75% năm 2025), số bảng P80 giảm hơn 58%, số bảng khai tử tăng 400%. [[grab-2025-data-mesh-signals-marketplace]]
- **2025 · ClickHouse:** (nhà cung cấp) CDC từ Postgres/TimescaleDB sang ClickHouse bằng logical replication: snapshot song song theo `ctid`, tra bảng cha cho chunk của hypertable, theo dõi kích thước replication slot; dùng cho migrate từng bước (dời đọc trước, ghi sau) hoặc cho hai kho cùng tồn tại. [[clickhouse-2025-cdc-timescale]]
- **2025 · Spotify:** khai tử hai dataset người dùng có khoảng 1.800 pipeline phụ thuộc trực tiếp trên ba framework, hạn 6 tháng. Lineage trong Backstage cho biết consumer, Fleetshift điều phối, coding agent mở 240 PR theo bảng ánh xạ trường tường minh; bỏ Scio vì mỗi team viết một kiểu, và repo không có test nên team chủ phải kiểm tay. [[spotify-2026-honk-migrate-dataset]]
- **2026 · Grab:** data lake hàng petabyte rời Hive sang **Iceberg** dần theo bảng giá trị cao, kèm catalog chuyển hướng để truy vấn hạ nguồn không vỡ khi bảng đổi định dạng. [[grab-2026-data-lake-iceberg]]
- **2026 · Meta:** thay hệ ingest MySQL → warehouse (vài PB/ngày, CDC) do từng team khách sở hữu bằng **một dịch vụ do warehouse quản**; shadow → reverse shadow → dọn, so số dòng và checksum, đánh dấu partition lỗi để chặn lan truyền. [[meta-2026-migrate-data-ingestion]]
- **2026 · Notion:** gom job Spark về EMR on EKS, bin packing, rồi **Spot Balancer** giữ tỉ lệ spot/on-demand theo từng job để một lần thu hồi không giết nhiều executor; compute Spark giảm 60–90%. [[notion-2026-spark-kubernetes-chi-phi]]
- **2026 · Zalando:** join stream quảng cáo tự viết không có checkpoint (mất tới 15 phút event mỗi lần deploy, phải cấp dư pod) chuyển sang **Flink** có checkpoint; shadow 4 tuần, A/B một tuần; pod trung bình từ 20 xuống khoảng 5. [[zalando-2026-chuyen-sang-flink]]
- **2026 · Grab:** data mesh với **hợp đồng dữ liệu**; vi phạm hợp đồng mới thành sự cố (DPI), phân loại lỗi thô (upstream, platform, job, data) để tự giao chủ, tự sửa lỗi đã biết; 86,9% DPI tự giải quyết. [[grab-2026-data-mesh-dpi]]
- **2026 · Grab:** công cụ cho chứng nhận: catalog Hubble (DataHub, lineage tới mức cột) với **chứng nhận được tính từ event metadata** (có CertifiedPlus đòi cả upstream đạt); test chất lượng Genchi chạy **khi pipeline xong** (nghe event của Lighthouse) thay vì cron đoán giờ; registry hợp đồng chỉ giữ tham chiếu + health URL. [[grab-2026-data-mesh-certification]]
- **2026 · Render:** team dữ liệu 2 người bỏ việc chạy dbt hai, ba lần mỗi ngày "cho chắc" vì một dataset đến muộn: chia model theo phụ thuộc, chờ **sentinel** từ job nguồn bằng cơ chế retry của bộ điều phối, ghi event mỗi task để dự đoán giờ dữ liệu sẵn sàng; theo Render tiết kiệm khoảng 100 nghìn USD/năm (dbt + cache dashboard). [[render-2026-workflows-data-pipeline]]
- **2026 · Alibaba:** bỏ job Flink/Spark chỉ dùng để chép Kafka vào bảng Iceberg: chuyển việc giải mã, tự tiến hoá schema tương thích, upsert từ CDC, commit snapshot và kiểm soát file nhỏ (micro-batch 32 MB, file 64 MB, compaction nền) vào sát broker; tiến độ lưu trong metadata của leader Kafka. Theo Alibaba, job tính toán thật (cửa sổ, join nhiều stream) vẫn cần Flink. Bài nhà cung cấp, beta. [[alibaba-2026-kafka-sang-iceberg]]
- **2026 · DuckDB Labs:** streaming vào data lake vướng file nhỏ (mỗi lô một Parquet + metadata), compaction chỉ chữa sau; DuckLake để ghi nhỏ nằm trong database catalog rồi flush khi checkpoint (theo benchmark của họ, nhanh hơn Iceberg + Polaris hai bậc). [[duckdb-2026-ducklake-data-inlining]]
- **2026 · Snowflake:** MERGE/UPDATE thưa của pipeline CDC/ELT trên file bất biến bị write amplification (chép cả dòng không đổi). Ghi delta + bitmap, dùng lại thống kê cột, prefetch và cache metadata: một MERGE từ 6 phút 28 giây còn 28 giây, byte ghi giảm 545 lần (theo Snowflake, có phần do phần cứng mới). [[snowflake-2026-adaptive-warehouses]]

## Các lựa chọn và đánh đổi
| Câu hỏi | Lựa chọn | Ví dụ | Đánh đổi |
|---|---|---|---|
| Lấy dữ liệu từ hệ online | Dump/snapshot định kỳ | Pinterest 2014 (object từ DB), Instagram 2015 (base build, xem [[instagram-2015-search-unicorn]]) | Đơn giản, đúng; trễ tới một chu kỳ, tải nặng lên nguồn theo đợt |
| | Copy theo khoảng thời gian cho dữ liệu chỉ thêm | Allegro 2024 | Nguyên tử, kiểm được; cần cột thời gian tin cậy, trễ hàng giờ |
| | CDC (WAL/binlog, full dump + delta) | Meta 2026, trivago 2018 (Debezium) | Tươi, ít tải nguồn; thêm hạ tầng, phải xử lý lỗi lan truyền và schema |
| | Service phát event | Zillow 2016, Walmart 2018 | Tách khỏi schema DB; có thể trùng/mất, cần khử trùng hạ nguồn |
| Batch hay stream | Batch hằng ngày/vài giờ | Pinterest 2014, Instacart trước 2023 | Dễ chạy lại, dễ đối chiếu; trễ, đỉnh tài nguyên theo lịch |
| | Stream + batch (lambda) | Walmart 2018 | Có cả tươi lẫn gộp; hai đường code, hai chỗ lệch |
| | Stream có state, checkpoint | Zalando 2026 (Flink) | Tươi, autoscale được; state lớn, tuning RocksDB, bộ nhớ native |
| | Phân tầng theo độ nóng | Instacart 2023 | Rẻ hơn nhiều; phải định nghĩa đầu/thân/đuôi và lo phần không được làm mới |
| Ai sở hữu pipeline ingest | Mỗi team tự làm | Twitter trước 2022, Meta (hệ cũ) | Nhanh lúc đầu; không ai thấy toàn cảnh, mất ổn định khi SLA chặt |
| | Một nền tảng/dịch vụ trung tâm theo cấu hình | Twitter 2022, Meta 2026 | Dataset mới tính bằng giờ; nền tảng thành phụ thuộc chung |
| | Data mesh: team sở hữu data product, nền tảng giữ hợp đồng và công cụ | Grab 2026 | Mở rộng theo số domain; cần chứng nhận, hợp đồng, quy trình sự cố chung |
| Giám sát | Pass/fail của job | LinkedIn trước 2019 | Rẻ; mù với dữ liệu thiếu hay trễ |
| | Chỉ số theo dataset (lag, mất, sẵn sàng) | LinkedIn 2019 | Bắt được lỗi thật; cần instrument từng bước |
| | Hợp đồng dữ liệu + vòng đời sự cố tự động | Grab 2026 | Ít nhiễu, đo được data downtime; cần hệ sinh thái metadata |
| Đổi nền tảng pipeline | Dời nguyên (lift-and-shift) từng phần | trivago 2018–2021 | Không vỡ consumer; tích tụ lớp đồng bộ qua nhiều môi trường |
| | Shadow/reverse shadow theo job, tự thăng giai đoạn | Meta 2026, Zalando 2026 | An toàn, rollback ngay; tốn gấp đôi compute trong lúc chạy song song |
| | Thiết kế lại theo yêu cầu hiện tại | trivago 2022–2024 | Gỡ được nợ cũ; hơn một năm không có kết quả end-to-end |

## Quy tắc rút ra
1. **Tách tải phân tích khỏi DB giao dịch** sớm, kể cả bằng một batch copy đơn giản. [[allegro-2024-db-sang-data-warehouse]] [[pinterest-2014-analytics-pipeline]]
2. Chọn batch hay stream theo **yêu cầu độ tươi và độ đầy đủ** thật sự; nếu cho phép trễ hàng giờ mà không được mất dòng, batch idempotent có đối chiếu thường đơn giản hơn. [[allegro-2024-db-sang-data-warehouse]] [[walmart-2018-item-availability-analytics]]
3. Mọi bước load phải **chạy lại được** (idempotent, theo khoảng hoặc partition) và có **đối chiếu** (số dòng, checksum); đó là cách duy nhất chứng minh không mất dữ liệu. [[allegro-2024-db-sang-data-warehouse]] [[meta-2026-migrate-data-ingestion]] [[linkedin-2019-data-pipeline-monitoring]]
4. **"Job thành công" không phải SLO.** Đo theo dataset (độ tươi, đầy đủ) hoặc theo hợp đồng với consumer. [[linkedin-2019-data-pipeline-monitoring]] [[grab-2026-data-mesh-dpi]]
5. Lỗi dữ liệu **lan theo lineage**: đánh dấu partition hỏng, gắn sự cố hạ nguồn vào nguyên nhân upstream thay vì đổ cho chủ bảng hạ nguồn. [[meta-2026-migrate-data-ingestion]] [[grab-2026-data-mesh-dpi]]
6. Tính lại **theo mức thay đổi**, không đồng loạt; và luôn có một lượt quét toàn bộ để phủ phần không bao giờ được đọc. [[instacart-2023-item-availability-ml]] [[instacart-2023-item-availability-kien-truc]]
7. Khi số pipeline lớn, chuyển từ "mỗi team tự viết" sang **nền tảng ingest theo cấu hình** có chủ sở hữu rõ. [[twitter-2022-exabyte-len-gcp]] [[meta-2026-migrate-data-ingestion]] [[shopify-2022-airflow]]
8. Scheduler dùng chung cần chủ sở hữu, policy, giới hạn đồng thời và **rải lịch** để khỏi tự tạo tải đầu giờ. [[shopify-2022-airflow]]
9. Gộp sẵn ở batch và thiết kế khoá lưu trữ theo mẫu đọc, để phía phục vụ không phải gộp lúc đọc. [[pinterest-2014-analytics-pipeline]]
10. Đổi nền tảng pipeline bằng shadow có tiêu chí định lượng; nhưng nếu lớp cũ đã chồng qua nhiều môi trường, cân nhắc thiết kế lại thay vì dời tiếp. [[meta-2026-migrate-data-ingestion]] [[zalando-2026-chuyen-sang-flink]] [[trivago-2024-image-migration-gcp]]
11. Compute batch là chỗ dễ tiết kiệm lớn (spot, bin packing, định dạng bảng), miễn là tôn trọng tính chịu lỗi của từng job. [[notion-2026-spark-kubernetes-chi-phi]] [[grab-2026-data-lake-iceberg]]
12. Nối các bước bằng **tín hiệu thật** (sentinel, event "pipeline xong"), không bằng khoảng thời gian hay cron đoán giờ; test chất lượng cũng chạy theo lần chạy thật. [[render-2026-workflows-data-pipeline]] [[grab-2026-data-mesh-certification]]
13. Lấy dữ liệu ra khỏi kho online cần cả song song lẫn giới hạn tốc độ; job chạy trên cụm nên được nộp qua API có trạng thái phía server, không qua kết nối giữ từ bộ điều phối. [[medium-2016-dynamodb-spark]] [[slack-2026-emr-ssh-sang-rest]]
14. Tin cậy dữ liệu là bài toán tổ chức trước: chủ sở hữu rõ, hợp đồng, chứng nhận và một chỉ số mà cả bên sản xuất lẫn bên dùng cùng kéo; pipeline trùng lặp là triệu chứng của thiếu tin cậy. [[grab-2025-data-mesh-signals-marketplace]] [[grab-2026-data-mesh-certification]]

## Câu hỏi mở
- Chưa có nguồn so sánh trực tiếp chi phí và độ phức tạp vận hành của lambda (Walmart 2018) với kappa (chỉ stream, phát lại để tính lại).
- Allegro 2024 cho rằng CDC/streaming khó đảm bảo không mất/trùng, còn Meta 2026 chạy CDC ở quy mô PB/ngày với đối chiếu checksum; khác biệt có lẽ nằm ở có hay không một lớp đối chiếu, nhưng hai nguồn không bàn trực tiếp. Không tự chọn bên. ClickHouse 2025 (bài nhà cung cấp) thêm một góc: CDC dùng cho migrate từng bước (dời đọc trước) và rủi ro vận hành chính là replication slot phình, nhưng không nói cách đối chiếu đủ dòng. [[clickhouse-2025-cdc-timescale]]
- Data mesh mới có Grab (đủ ba phần: [[grab-2025-data-mesh-signals-marketplace]], [[grab-2026-data-mesh-certification]], [[grab-2026-data-mesh-dpi]]); chưa có kết quả ở công ty khác, và số liệu (75% query vào bảng chứng nhận, P80 giảm 58%) do Grab tự đo.
- Chi phí lưu trữ data lake theo thời gian (retention, tầng lạnh) chỉ được nhắc lướt (Pinterest giữ một tháng; Grab chi phí một lần khi migrate).
- Liên hệ: [[event-driven-va-message-queue]] (CDC, outbox, Kafka), [[migration-khong-downtime]] (shadow, reverse shadow cho pipeline), [[chi-phi-ha-tang]] (compute batch, spot), [[observability-va-monitoring]] (pipeline log/metric), [[tu-dong-hoa-van-hanh]] (auto-remediation cho pipeline).
- Liên hệ: [[batching-va-round-trip]] (micro-batch, gom file khi ghi lake).
