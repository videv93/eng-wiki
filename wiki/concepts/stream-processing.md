---
type: concept
name: Stream processing
sources: [linkedin-2014-questioning-lambda, linkedin-2015-real-time-distributed-tracing, yahoo-2015-streaming-benchmark, zillow-2016-streaming-data, walmart-2018-item-availability-analytics, dream11-2019-realtime-analytics-alerting, pinterest-2021-ads-streaming-ha, netflix-2022-data-mesh-platform, onehouse-2024-ha-tang-du-lieu-uber, grab-2024-migrate-streaming, stripe-2025-realtime-analytics-billing, doximity-2026-batch-sang-near-real-time, zalando-2026-chuyen-sang-flink, uber-2026-feature-consistency-ml, alibaba-2026-kafka-sang-iceberg, linkedin-2013-the-log, linkedin-2017-venice-helix, linkedin-2018-concourse-notifications, linkedin-2018-samza-aeon, linkedin-2022-near-realtime-features, zillow-2025-user-memory]
---
# Stream processing

## Bài toán
Khi batch hằng ngày hay hằng giờ không còn đủ tươi (chi tiêu quảng cáo phải dừng đúng lúc chạm ngân sách, dashboard MRR không được trễ 24 giờ, alert phải bắn khi contest sắp đầy), hệ phải **tính liên tục trên luồng sự kiện** thay vì quét lại dữ liệu đã nằm yên. Đổi lại, những thứ batch có sẵn nay phải tự lo:
- **State:** cửa sổ, join, tổng tích luỹ phải nằm đâu đó giữa các event; mất state khi deploy hay rescale là mất dữ liệu.
- **Thời gian và thứ tự:** event đến trễ, đến sai thứ tự, hai stream cần ghép không cùng nhịp.
- **Trùng và mất:** at-least-once ở nguồn, retry, failover đều sinh trùng; exactly-once thật thì đắt hoặc không có.
- **Xử lý lại:** code đổi, định nghĩa metric đổi, bug được sửa; output đã phát ra phải tính lại mà người dùng không thấy hệ "nhảy số".
- **Vận hành:** job chạy mãi không dừng, nên HA, autoscale và migration đều phải làm khi đang chạy.

Trang này nói về **tầng tính toán** (Storm, Samza, Flink, Spark Streaming, Kafka Streams, KSQL). Tầng vận chuyển (broker, consumer, thứ tự, DLQ) ở [[event-driven-va-message-queue]]; chọn batch hay stream trong bức tranh pipeline dữ liệu chung, CDC, lake và điều phối ở [[pipeline-du-lieu-va-analytics]].

## Diễn tiến theo thời gian
- **2013 · LinkedIn (Jay Kreps):** job batch hằng ngày chỉ là tính toán liên tục với cửa sổ một ngày; khi dữ liệu có sẵn dạng log nhiều subscriber, stream (Samza, Storm) trở nên tự nhiên. State là bảng dẫn xuất từ changelog; log compaction giữ bản mới nhất mỗi key. [[linkedin-2013-the-log]]
- **2014 · LinkedIn (Jay Kreps, O'Reilly):** lambda (Hadoop + Storm, logic viết hai lần) theo Kreps là gánh nặng không sửa được; LinkedIn từng thử một API chạy "trong suốt" trên cả hai và thấy đó là trừu tượng rò rỉ nhất. Đề xuất **kappa**: một hệ stream (Samza), giữ log đủ lâu trong Kafka (LinkedIn giữ hơn 1 PB online), xử lý lại bằng cách chạy bản thứ hai của job từ đầu log ra **bảng output mới** rồi chuyển đọc. [[linkedin-2014-questioning-lambda]]
- **2015 · LinkedIn:** Samza gom các trace cùng một request gốc thành một event trên Kafka; inCapacity dựng call graph theo thời gian thực từ đó, gộp mỗi 15 phút, tự lần nguyên nhân gốc theo self-latency. Stream processing làm nền cho tracing và capacity, không chỉ analytics. [[linkedin-2015-real-time-distributed-tracing]]
- **2015 · Yahoo:** khoảng 2.300 node Storm. Benchmark gần tải thật (Kafka → lọc → join Redis → đếm cửa sổ 10 giây, SLA 1 giây, có event trễ): Storm và Flink latency dưới giây; Spark Streaming (micro-batch) latency bậc thang, độ dài batch là nút chỉnh trực tiếp latency/thông lượng. Backpressure của Spark 1.5 và acking của Storm có lúc làm latency **xấu hơn**. Benchmark do chính team Storm làm. [[yahoo-2015-streaming-benchmark]]
- **2016 · Zillow:** đổi cách nghĩ từ bảng SQL Server sang **event stream**: producer tự viết lấy delta mỗi giây theo checkpoint, Kinesis Firehose đổ vào S3. Producer có thể sinh trùng nên **khử trùng ở downstream**. [[zillow-2016-streaming-data]]
- **2017 · LinkedIn (Venice):** kho phục vụ dữ liệu dẫn xuất nhận cả đầu ra Hadoop lẫn Samza qua Kafka, hỗ trợ kiểu lambda, chỉ batch hoặc chỉ stream (kappa), để tín hiệu gần realtime như impression discounting không phải ghép ở ứng dụng. [[linkedin-2017-venice-helix]]
- **2018 · Walmart:** lambda gọn trên một engine: Kafka → **Spark Streaming** upsert vào Cassandra (tới khoảng 100 MB/giây) → Spark batch mỗi 6 giờ gộp ra Parquet cho Tableau. Bài không nói hai nhánh lệch nhau thì xử lý thế nào. [[walmart-2018-item-availability-analytics]]
- **2018 · LinkedIn (Concourse):** thông báo nội dung từ workflow Hadoop (trễ 6–10 giờ) sang Samza: partition theo actor để gắn feature người tạo, fanout, rồi đổi khoá theo người nhận; feature người nhận vài TB nằm trong RocksDB local (co-partition bằng một job đổi khoá); chấm điểm khoảng 500K QPS. [[linkedin-2018-concourse-notifications]]
- **2018 · LinkedIn (Aeon):** latency luồng bất đồng bộ một chiều = stream-stream join theo khoá chung (`pushId`) giữa tracking event bắt đầu và kết thúc: job Partitioner đổi khoá, Joiner giữ cache có TTL. [[linkedin-2018-samza-aeon]]
- **2019 · Dream11:** CDC (Debezium) → Kafka → **KSQL** để join, lọc, tổng hợp → Elasticsearch → ElastAlert; khoảng 40.000 event/giây, trễ đầu-cuối dưới 50 giây. Theo Dream11, KSQL khi đó còn non: có lần mất dữ liệu, chế độ CLI sinh bản ghi trùng. [[dream11-2019-realtime-analytics-alerting]]
- **2021 · Pinterest:** chuỗi quảng cáo realtime: Flink gộp chi tiêu → ba service **Kafka Streams** (Budget Enforcer, Pacer, Bidder). Không cố failover bên trong pipeline mà chạy **hai pipeline hot-hot** trên hai cụm Kafka, deploy so le, Health Monitor đo QPS vào và độ trễ event, phía đọc chọn pipeline khoẻ, có grace period chống lật. Một bug ghi kết quả vào chính state store đầu vào tạo vòng lặp, chỉ lộ ra qua độ trễ. [[pinterest-2021-ads-streaming-ha]]
- **2022 · Netflix:** Data Mesh: mỗi processor là một **job Flink** tái sử dụng được, Kafka giữa các bước, schema Avro bắt buộc để kiểm tương thích và tự nâng cấp pipeline phía sau; control plane tách khỏi data plane. Hướng tiếp: gộp nhiều processor đơn giản vào một job Flink vì mỗi processor một job tốn tài nguyên. [[netflix-2022-data-mesh-platform]]
- **2022 · LinkedIn:** feature gần realtime: Samza SQL (chỉ lọc, join stream-table với Venice, projection) ghi hành động theo schema chuẩn vào Pinot giữ 96 giờ, recommender tính feature lúc cần (dưới 50 ms, hơn 20.000 QPS) bổ sung cho pipeline batch. [[linkedin-2022-near-realtime-features]]
- **2023 · Uber (qua lời kể của Onehouse 2024):** lambda phục vụ bốn mức độ tươi; nhánh nhanh Kafka → **Flink** → Pinot, nhánh lake Spark → Hudi/HDFS; người dùng chọn Presto SQL, Flink SQL/Spark SQL hay API lập trình theo độ phức tạp. [[onehouse-2024-ha-tang-du-lieu-uber]]
- **2024 · Grab:** chuyển phần xử lý 16 Kafka stream (khoảng 20.000 lượt đọc/giây) sang service mới mà không mất, không trùng: feature flag cập nhật lệch giữa hai service nên bị loại; thay bằng **mốc thời gian chuyển trong code dùng chung**, sink tạm để kiểm chứng trên production trước. [[grab-2024-migrate-streaming]]
- **2025 · Stripe:** analytics Billing từ batch tính lại toàn lịch sử (trễ 24 giờ) sang **Flink giữ state subscription tăng dần**; khởi tạo state cho khách lâu năm (phát lại hàng tỉ event) là bài toán riêng. Đổi định nghĩa metric: batch tính lại lịch sử, đệm event mới trong Flink, vá state, phát lại phần đệm, rồi chuyển một lần. [[stripe-2025-realtime-analytics-billing]]
- **2025 · Zillow:** profile dài hạn tính batch hằng ngày, trạng thái ngắn hạn cập nhật trong vài giây bằng đường gần realtime; hai đường dùng cùng logic mô hình với tham số khác và được tiêu thụ cùng nhau. [[zillow-2025-user-memory]]
- **2026 · Doximity:** CDC (Debezium → Kafka → Snowflake) chạy **bên cạnh** snapshot batch: snapshot + vị trí GTID là mốc khởi tạo, dựng lại và đối chiếu. Một bảng CDC tươi hơn không có nghĩa hai bảng liên quan cùng thời điểm (outer join, watermark bị ảnh hưởng). [[doximity-2026-batch-sang-near-real-time]]
- **2026 · Zalando:** join stream quảng cáo tự viết **không có checkpoint** (mất tới 15 phút event mỗi lần deploy, nên phải cấp dư pod) chuyển sang Flink + RocksDB, checkpoint tăng dần mỗi 3 phút. Interval join có sẵn tốn 15–30% CPU chỉ để seek RocksDB nên tự viết join bằng `KeyedCoProcessFunction`; OOM do native memory của RocksDB; Karpenter evict pod giữa lúc Flink tự rescale. Shadow 4 tuần, A/B một tuần; pod trung bình từ 20 xuống khoảng 5. [[zalando-2026-chuyen-sang-flink]]
- **2026 · Uber:** stream join dự đoán với impression trên Flink (parallelism 768, lớn nhất ở Uber) để chỉ log feature của ứng viên thành impression. Checkpoint RocksDB mặc định phình hơn 12 TB/giờ tới mức ghi lên cloud hỏng; tự quản state (chỉ giữ metadata, xoá ngay sau join, dedupe đầu vào). Feature dạng mảng làm khó watermark theo từng cửa hàng nên trải phẳng trước khi gửi. [[uber-2026-feature-consistency-ml]]
- **2026 · Alibaba:** chiều ngược lại: bỏ các job Flink/Spark **chỉ dùng để chép** Kafka sang Iceberg, đưa giải mã, tiến hoá schema, upsert CDC, commit snapshot vào sát broker. Theo Alibaba, cửa sổ, join nhiều stream, tra bảng chiều, state lớn thì **vẫn cần** Flink/Spark. [[alibaba-2026-kafka-sang-iceberg]]

## Các lựa chọn và đánh đổi

| Trục | Lựa chọn | Ví dụ | Đánh đổi |
|---|---|---|---|
| Kiến trúc | Lambda (batch + stream song song) | Walmart 2018, Uber 2023 | Mỗi nhánh làm điều nó giỏi; hai đường code phải ra cùng kết quả |
| | Kappa (chỉ stream, xử lý lại bằng phát lại log) | LinkedIn 2014 | Một framework; cần log giữ lâu, output có phiên bản, DB chịu ghi khối lớn khi tính lại |
| | Stream + batch làm mốc/tính lại | Stripe 2025, Doximity 2026 | Batch đổi vai thành công cụ khởi tạo và đối chiếu; phải ghép hai bên không lộ ra cho người dùng |
| Mô hình thực thi | Từng event (Storm, Flink) | Yahoo 2015 | Latency dưới giây; tốn hơn khi thông lượng rất cao |
| | Micro-batch (Spark Streaming) | Yahoo 2015, Walmart 2018 | Thông lượng cao, chung engine với batch; latency bậc thang, phải dò độ dài batch |
| Mức trừu tượng | SQL trên stream (KSQL, Flink SQL) | Dream11 2019, Uber 2023 | Nhanh để bắt đầu; engine non có thể mất/trùng dữ liệu |
| | Toán tử có sẵn của framework | Zalando 2026 (interval join) | Ít code; có thể sai thuật toán cho workload cụ thể |
| | API cấp thấp, tự quản state | Zalando 2026, Uber 2026 | Kiểm soát được CPU và kích thước state; tự gánh đúng đắn |
| State | Cache trong bộ nhớ, không checkpoint | Zalando trước 2026 | Đơn giản; mất state khi deploy/rescale nên không dám autoscale |
| | State backend + checkpoint (RocksDB) | Zalando 2026, Stripe 2025 | Phục hồi và autoscale được; phải tuning native memory, compaction, kích thước checkpoint |
| Độ sẵn sàng | Failover bên trong một pipeline | (mặc định của framework) | Ít tài nguyên; hồi phục của framework có thể chập chờn |
| | Hai pipeline hot-hot, chọn ở phía đọc | Pinterest 2021 | Chịu được bug và sự cố cụm; gấp đôi chi phí, cần health theo tín hiệu nghiệp vụ |
| Có cần engine không | Engine stream riêng | Netflix 2022, Stripe 2025 | Làm được cửa sổ, join, state lớn; thêm một hệ để vận hành |
| | Đẩy việc chép đơn giản vào broker/sink | Alibaba 2026 | Bớt một tầng; chỉ hợp với biến đổi không state |

## Quy tắc rút ra
1. **Không cần latency thấp thì đừng stream; cần thì tránh giữ hai đường code** cho cùng một kết quả. Theo Kreps, lambda chỉ là trạng thái tạm do giới hạn công cụ. [[linkedin-2014-questioning-lambda]]
2. **Xử lý lại là yêu cầu từ ngày đầu:** giữ log đủ lâu, output có phiên bản, chuyển đọc giữa phiên bản như blue/green; khi đổi logic có state thì tính lại bằng batch, đệm event mới, vá state, phát lại, chuyển một lần. [[linkedin-2014-questioning-lambda]] [[stripe-2025-realtime-analytics-billing]]
3. **Checkpoint là điều kiện để autoscale:** khi rescale làm mất state thì không ai dám rescale, và chi phí đi vào cấp dư. [[zalando-2026-chuyen-sang-flink]]
4. **State phải được thiết kế, không để mặc định phình:** xoá ngay sau khi dùng, chỉ giữ metadata cần thiết, dedupe đầu vào; đo kích thước checkpoint như một chỉ số. [[uber-2026-feature-consistency-ml]] [[zalando-2026-chuyen-sang-flink]]
5. **Profile từng operator:** tăng parallelism không tự giải nghẽn, và toán tử cấp cao có thể sai thuật toán cho workload (seek thay vì point lookup). [[uber-2026-feature-consistency-ml]] [[zalando-2026-chuyen-sang-flink]]
6. **Chấp nhận at-least-once rồi khử trùng ở phía sau** thường đơn giản hơn đòi exactly-once ở nguồn; đo tỷ lệ trùng như một chỉ số migration. [[zillow-2016-streaming-data]] [[zalando-2026-chuyen-sang-flink]]
7. **Độ tươi không phải độ nhất quán:** hai stream (hay hai bảng CDC) có thể lệch thời điểm; giữ một mốc batch nhất quán để khởi tạo và đối chiếu. [[doximity-2026-batch-sang-near-real-time]]
8. **Health của pipeline đo bằng tín hiệu nghiệp vụ** (QPS vào, độ trễ event), và chuyển tự động phải có hysteresis. Với hệ tiền bạc, hai pipeline song song chọn ở phía đọc đáng giá hơn failover bên trong. [[pinterest-2021-ads-streaming-ha]]
9. **Migrate job stream bằng shadow + tiêu chí định lượng + mốc chuyển tất định:** sink/bảng tạm để kiểm trên production, so tỷ lệ ghép/trùng/latency, chuyển theo mốc thời gian trong code chung thay vì flag cập nhật lệch. [[zalando-2026-chuyen-sang-flink]] [[grab-2024-migrate-streaming]]
10. **Benchmark streaming phải gần tải thật** (join kho ngoài, cửa sổ, event trễ) và đo latency đầu-cuối ở phân vị cao; backpressure không thêm năng lực, chỉ dời chỗ tồn đọng. [[yahoo-2015-streaming-benchmark]]
11. **Đừng dùng engine stream chỉ để chép dữ liệu:** biến đổi không state đặt sát broker/sink; giữ engine cho cửa sổ, join, state lớn. [[alibaba-2026-kafka-sang-iceberg]]
12. **Ép schema ở đầu pipeline** để kiểm tương thích và tự nâng cấp processor phía sau. [[netflix-2022-data-mesh-platform]]

## Câu hỏi mở
- Lambda hay kappa: Kreps 2014 cho rằng chi phí tài nguyên gần ngang nhau và kappa thắng nhờ một framework ([[linkedin-2014-questioning-lambda]]), nhưng Uber 2023 vẫn chạy lambda có chủ đích cho bốn mức độ tươi ([[onehouse-2024-ha-tang-du-lieu-uber]]), còn Stripe 2025 và Doximity 2026 dùng batch như công cụ tính lại/đối chiếu bên cạnh stream. Ranh giới giữa "lambda" và "stream + batch làm mốc" chưa nguồn nào bàn trực tiếp.
- Exactly-once: chưa có nguồn nào trong wiki mô tả chi tiết exactly-once đầu-cuối (transactional sink, idempotent write) ở production; các nguồn hiện có đều chọn at-least-once + dedupe hoặc đo tỷ lệ trùng.
- Watermark và event trễ: Yahoo 2015 đo có event trễ, Zalando bỏ event sau 15 phút, Uber gặp khó với watermark theo từng cửa hàng; chưa có nguồn nào so sánh chiến lược watermark (cố định, theo phân vị, theo key).
- Chi phí hai pipeline hot-hot (Pinterest 2021) so với một pipeline có checkpoint tốt (Zalando 2026): hai nguồn giải hai bài khác nhau (bug và sự cố cụm so với deploy/rescale), không có số liệu để so.
- Engine SQL trên stream: Dream11 2019 gặp mất/trùng với KSQL thời đầu; Uber 2023 cho hàng trăm người dùng Flink SQL. Mức trưởng thành hiện tại chưa có nguồn mới đánh giá.
- Liên hệ: [[pipeline-du-lieu-va-analytics]] (batch hay stream, CDC, lake, điều phối), [[event-driven-va-message-queue]] (broker, consumer, thứ tự, DLQ), [[load-shedding-va-backpressure]] (backpressure trong engine), [[batching-va-round-trip]] (micro-batch, file nhỏ khi ghi vào lake), [[migration-khong-downtime]] (shadow pipeline, mốc chuyển), [[nen-tang-ml]] (feature logging bằng stream join).
