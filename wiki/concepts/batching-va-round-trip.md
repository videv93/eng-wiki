---
type: concept
name: Batching và khấu hao round-trip
sources: [booking-2015-slave-group-commit, yahoo-2015-streaming-benchmark, deno-2023-deno-kv-internals, tigerbeetle-2024-transaction-processing, warpstream-2025-robinhood-logging, warpstream-2026-delayed-sequencing, alibaba-2026-kafka-sang-iceberg, scylladb-2026-storage-io-pitfalls, cloudflare-2026-scaling-security-scans, memsql-2012-kien-truc, duckdb-2026-ducklake-data-inlining, ebay-2019-cal-logging-tap-trung, clickhouse-2025-kubenetmon, warpstream-2024-billing-theo-usage, asos-2021-aks-hieu-nang-phan-2, memgraph-2026-telemetry-stack, upstash-2026-redis-search, cloudflare-2026-workflows-v2, meta-2020-facebook-com-tech-stack, uber-2026-nhan-ban-du-lieu-petabyte, uber-2026-xu-ly-tai-khoan-thanh-toan, uber-2026-grpc-opensearch, uber-2026-uber-eats-search-pipeline, microsoft-2021-text-similarity, grammarly-2022-editor-suggestions]
---
# Batching và khấu hao round-trip

## Bài toán
Nhiều nút thắt không nằm ở việc mỗi thao tác tốn bao nhiêu công, mà ở **chi phí cố định trả cho mỗi thao tác**: một round-trip mạng, một lần fsync, một PUT lên object storage, một syscall, một transaction. Khi chi phí cố định lớn hơn phần việc thật, thêm máy hay thêm luồng không giúp mấy; cách hiệu quả là **gom nhiều việc vào một lần trả**.

Ba dạng hay gặp trong wiki:
- **Round-trip trong lúc giữ tài nguyên:** giao dịch tương tác giữ khoá dòng qua nhiều lượt mạng, nên trần của một dòng nóng là `1 / thời gian giữ khoá` ([[tigerbeetle-2024-transaction-processing]]).
- **Vòng lặp từng phần tử:** ghi từng dòng, dời từng key, mỗi cái một round-trip ([[cloudflare-2026-scaling-security-scans]], [[redis-2026-atomic-slot-migration]]).
- **Lớp bền đắt mỗi lần gọi:** fsync qua đĩa mạng, PUT object storage, I/O nhỏ trên NVMe ([[booking-2015-slave-group-commit]], [[warpstream-2026-delayed-sequencing]], [[scylladb-2026-storage-io-pitfalls]]).

Cái giá của gom lô luôn là **latency** (chờ cho đủ lô), **lượng việc phải làm lại khi lỗi** giữa lô, và độ phức tạp khi lô gặp phụ thuộc. Trang này nói về đánh đổi đó. Backpressure như cơ chế điều tiết nằm ở [[load-shedding-va-backpressure]]; micro-batch như kiến trúc pipeline nằm ở [[pipeline-du-lieu-va-analytics]].

## Diễn tiến theo thời gian
- **2012 · MemSQL:** DB trong RAM bỏ buffer pool, đĩa chỉ còn dùng để ghi log và snapshot tuần tự; giao dịch commit vào buffer trong RAM, một thread flush log vài mili giây một lần bằng **group commit** (buffer bằng 0 thì đồng bộ hoàn toàn). Theo MemSQL qua lời kể của HighScalability, group commit là thứ làm ghi nhanh khi có nhiều người ghi đồng thời. [[memsql-2012-kien-truc]]
- **2015 · Booking.com:** intermediate master ở DC xa nằm trên đĩa dùng chung nên phải bật `sync_binlog = 1`; slave đơn luồng mỗi transaction hai lần sync khoảng 1 ms, trần khoảng 500–1000 transaction/giây. **Slave group commit** của MariaDB 10.0 (chờ tối đa 40 ms, nhóm tối đa 15) chia chi phí sync cho cả nhóm: tắt write cache mà vẫn theo kịp master, tắt group commit thì tụt lại. Gặp phụ thuộc giữa transaction thì pipeline đứng tới hết thời gian chờ (sửa ở 10.0.18 bằng cách thả sớm). [[booking-2015-slave-group-commit]]
- **2015 · Yahoo:** benchmark Storm, Flink, Spark Streaming: micro-batch của Spark cho latency bậc thang, độ dài batch là nút chỉnh trực tiếp giữa latency và thông lượng, tìm giá trị tốt tốn nhiều lượt đo 30 phút; Storm và Flink xử lý từng event, latency gần tuyến tính. [[yahoo-2015-streaming-benchmark]]
- **2019 · eBay:** CAL Ingress gom các gói đọc nhỏ tới 160 KB rồi mới nén (số lần nén còn 1/10), ghi xuống Filer chậm theo lô qua ring buffer. [[ebay-2019-cal-logging-tap-trung]]
- **2020 · Facebook (Meta):** frontend mới cắt round-trip nối tiếp: server bắt đầu chuẩn bị dữ liệu ngay khi nhận request (Relay biết tĩnh trang cần gì), `@stream` gửi từng bài feed trong một query, `@defer` cho phần chậm, prefetch code và dữ liệu trước khi bấm link, tải code và dữ liệu song song. [[meta-2020-facebook-com-tech-stack]]
- **2021 · ASOS:** trên AKS, mỗi kết nối ra ngoài trả DNS (10 lần resolve vì `ndots: 5`), NAT và handshake; bật **keep-alive** để dùng lại kết nối giảm latency một nửa và bớt cổng SNAT. [[asos-2021-aks-hieu-nang-phan-2]]
- **2021 · Microsoft:** job chấm độ giống TF-IDF giữa bài báo mới và các review: từ 16 giây mỗi bài (khoảng hai tuần cho cả tập) giảm 99,96% bằng cách tiền xử lý một lần và gom mọi bài của mọi review vào **một ma trận thưa toàn cục**, mỗi bài mới chỉ một phép nhân vector × ma trận; cài đặt thua ở ma trận nhỏ lại thắng hẳn ở ma trận lớn. Cộng Spark: 500.000 bài dưới hai giờ. [[microsoft-2021-text-similarity]]
- **2022 · Uber:** khoảng 52% job Distcp chỉ cần một mapper (dưới 512 MB), thời gian chủ yếu là cấp container YARN và khởi động JVM; chạy mapper ngay trong JVM của Application Master bỏ khoảng 268.000 lần khởi động container mỗi ngày (bài 1/2026). [[uber-2026-nhan-ban-du-lieu-petabyte]]
- **2022 · Grammarly:** áp nhiều gợi ý trong editor: thay vì cập nhật Delta văn bản một lần mỗi gợi ý (UI đứng vài giây), compose các Delta thành một rồi áp một lần; mỗi Delta phải được rebase lên phần đã gộp để giữ ngữ nghĩa thứ tự. [[grammarly-2022-editor-suggestions]]
- **2023 · Deno:** Deno KV dùng **giao dịch không tương tác**: điều kiện, lệnh ghi và mutation gói thành một "túi", xong trong 1–2 round-trip thay vì nhiều lượt; evaluator xử lý theo lô và writer ghi FoundationDB theo lô. Theo Deno, giao dịch tương tác qua khoảng cách địa lý làm latency cộng dồn. [[deno-2023-deno-kv-internals]]
- **2023 · Uber:** tài khoản thanh toán nóng cần trên 30 cập nhật/giây trong khi mỗi thao tác tuần tự mất 130–370 ms qua bốn round-trip; gom thao tác trên cùng tài khoản trong cửa sổ 250 ms (theo ngân sách giữ tiền thẻ dưới 1 giây), một lần đọc và một lần ghi mỗi lô với optimistic locking, audit log ghi bất đồng bộ; latency hiệu dụng 8–20 ms mỗi thao tác, việc từng mất 21–24 giờ còn vài phút (bài 3/2026). [[uber-2026-xu-ly-tai-khoan-thanh-toan]]
- **2024 · TigerBeetle:** theo TigerBeetle, payments switch trên database đa dụng tốn 10–20 câu SQL mỗi giao dịch trong lúc giữ row lock, và vài tài khoản nội bộ nóng tuần tự hoá cả hệ; thêm phần cứng không tăng thông lượng. Thiết kế lại: debit/credit 128 byte là primitive, một request 1 MiB chở tới 8000 giao dịch, một round-trip, không row lock. [[tigerbeetle-2024-transaction-processing]]
- **2024 · WarpStream:** đo usage ở Proxy: một event mỗi message (hàng triệu/giây) hay mỗi kết nối (client tạo hàng trăm nghìn kết nối) đều quá nhiều; gom hai tầng trong bộ nhớ (kết nối → aggregator theo tenant trên cùng node, xả theo thời gian hoặc số lượng) cho O(tenant × node) event. Cái giá: phần đang gom không bền, mất node thì tính thiếu. Idempotency key cho phép gửi lại thoải mái. [[warpstream-2024-billing-theo-usage]]
- **2025 · WarpStream (Robinhood):** log từ Kafka trên EBS sang Kafka trên S3: tăng kích thước batch để giảm số request S3, latency 0,2 → 0,45 giây, chấp nhận được với log. [[warpstream-2025-robinhood-logging]]
- **2025 · ClickHouse:** kubenetmon gom quan sát kết nối thành lô trong bộ nhớ, flush khi quá cũ hoặc quá lớn, cộng async insert của ClickHouse (vẫn chờ xác nhận). Lỗi đã gặp: chỉ kiểm tuổi lô khi có dữ liệu mới đến, nên ở môi trường ít tải lô nằm im quá hạn. Token chống trùng ngẫu nhiên để hai lô giống hệt không bị bỏ. [[clickhouse-2025-kubenetmon]]
- **2026 · WarpStream:** một produce là gom record (mặc định 250 ms hoặc 4 MB) → ghi file lên object storage → commit metadata → ack. Hạ batch xuống 25–50 ms và dùng S3 Express One Zone thì phần commit metadata trở thành phần lớn latency; tách ack khỏi sắp thứ tự để còn median 33 ms. [[warpstream-2026-delayed-sequencing]]
- **2026 · Alibaba Cloud:** đổ Kafka thẳng vào Iceberg: gộp trong bộ đệm, micro-batch 32 MB, file đích 64 MB, compaction nền. Theo Alibaba, file nhỏ phải được kiểm soát ngay lúc ghi bằng gom lô, không chỉ trông vào compaction. [[alibaba-2026-kafka-sang-iceberg]]
- **2026 · ScyllaDB:** băng thông ≈ IOPS × kích thước request; 4K ở 350 nghìn IOPS chỉ khoảng 1,3 GB/s trên máy làm được 3,5 GB/s, vì request nhỏ chạm trần IOPS và chi phí cố định mỗi I/O trước. Mặc định 128K cho ghi tuần tự, đủ song song theo Little's Law (14,5 GB/s, 1 ms cần khoảng 113 request đang bay), và IO Scheduler giữ mục tiêu latency. [[scylladb-2026-storage-io-pitfalls]]
- **2026 · Redis:** dời slot theo **cả slot** (snapshot + delta + một lần chuyển quyền) thay vì `MIGRATE` từng key nhanh tới 30 lần; phần lớn chênh lệch là chi phí round-trip mỗi key. [[redis-2026-atomic-slot-migration]]
- **2026 · Cloudflare:** endpoint ghi kết quả quét lặp `INSERT ... ON CONFLICT` từng dòng, có lần 500.000 round-trip trong một lời gọi API. Đổi sang `UNNEST` dưới ngưỡng và `COPY` trên ngưỡng (`COPY` qua bảng tạm làm phình bảng hệ thống nên không dùng cho mọi kích thước). Consumer Kafka cũng đọc theo lô, xử lý mỗi message một goroutine; đổi lại crash giữa lô thì làm lại nhiều hơn. [[cloudflare-2026-scaling-security-scans]]
- **2026 · DuckDB Labs:** "small files problem" của data lake khi streaming: mỗi lần chèn nhỏ vào Iceberg là một file Parquet cộng vài file metadata trên object storage. DuckLake **inline** thay đổi dưới 10 dòng vào database catalog rồi flush thành một file Parquet khi checkpoint; theo benchmark của họ, chèn nhanh hơn 5,2 lần, aggregation 926 lần vì không phải mở 30.000 file. Gom lô ở phía server giữ được ACID, khác với đệm ở client. [[duckdb-2026-ducklake-data-inlining]]
- **2026 · Memgraph:** hàng trăm nghìn request telemetry nhỏ mỗi ngày gom thành file Parquet theo ngày trước khi nạp vào ClickHouse, để bỏ vấn đề file nhỏ. [[memgraph-2026-telemetry-stack]]
- **2026 · Upstash:** mỗi index giữ một segment mở, append tài liệu tới khi đủ kích thước, commit theo thời gian hoặc theo yêu cầu; queue trên đĩa chỉ được cắt tới sequence đã commit. [[upstash-2026-redis-search]]
- **2026 · Cloudflare:** mỗi SousChef chỉ nói chuyện với Account **mỗi giây một lần**, gom mọi yêu cầu slot vào một lời gọi RPC, nên tốc độ tạo instance không đè được thành phần trung tâm. [[cloudflare-2026-workflows-v2]]
- **2026 · Uber:** chi phí serialize tỉ lệ với payload: vector trong JSON rất kém so với repeated float của Protobuf, nên vector search hưởng lợi nhiều nhất khi chuyển sang gRPC, chiều càng lớn càng lợi; job Spark nạp index theo lô qua gRPC Bulk nhanh hơn 20–35%. [[uber-2026-grpc-opensearch]]
- **2026 · Uber:** giới hạn ẩn của service mesh: mỗi đích một kết nối với trần request đang bay cố định, service throughput cao âm thầm xếp hàng; mở nhiều kết nối song song giảm latency tới 53%; encode kết quả lớn theo khúc song song (hơn −50 ms). [[uber-2026-uber-eats-search-pipeline]]

## Các lựa chọn và đánh đổi
| Câu hỏi | Lựa chọn | Ví dụ | Đánh đổi |
|---|---|---|---|
| Gom ở đâu | Phía client/ứng dụng (lô request) | Cloudflare 2026 (`UNNEST`/`COPY`), TigerBeetle 2024 (8000 giao dịch/request) | Gỡ nút thắt mà không đổi hạ tầng; ứng dụng phải biết lô và xử lý lỗi một phần |
| | Trong engine (group commit) | Booking 2015, Deno KV 2023 | Trong suốt với ứng dụng; cần cơ chế chờ có giới hạn và thả sớm khi gặp phụ thuộc |
| | Ở tầng lưu trữ bền | WarpStream 2025–2026, Alibaba 2026 | Rẻ hơn mỗi byte, ít file nhỏ; latency trăm ms, cần lớp metadata riêng |
| Lô lớn bao nhiêu | Theo thời gian chờ tối đa | WarpStream 250 ms, Booking 40 ms | Latency có trần; lô nhỏ khi tải thấp |
| | Theo kích thước đích | WarpStream 4 MB, Alibaba 32/64 MB, ScyllaDB 128K | Hiệu quả ổn định; tải thấp thì chờ lâu, nên thường kết hợp với thời gian |
| | Chọn cơ chế theo kích thước | Cloudflare (`UNNEST` dưới ngưỡng, `COPY` trên ngưỡng) | Tốt cả hai đầu; thêm một nhánh code phải kiểm thử |
| Bỏ hẳn tính tương tác | Giao dịch không tương tác | Deno KV 2023, TigerBeetle 2024 | Ít round-trip, không giữ khoá qua mạng; logic phải diễn đạt được thành điều kiện + lệnh ghi |
| Xử lý từng event hay micro-batch | Từng event | Storm, Flink (Yahoo 2015) | Latency thấp, tuyến tính; overhead mỗi event cao hơn |
| | Micro-batch | Spark Streaming (Yahoo 2015) | Thông lượng cao; latency bậc thang, khó chọn độ dài batch |

## Quy tắc rút ra
1. **Tìm chi phí cố định trước khi thêm máy:** đếm số round-trip, fsync, PUT, transaction trên mỗi đơn vị việc. Vòng lặp ghi từng dòng (Cloudflare 2026) hay dời từng key (Redis 2026) thường là nút thắt lớn nhất.
2. **Khoá giữ qua mạng là trần cứng:** với dòng nóng, thông lượng tối đa là nghịch đảo thời gian giữ khoá; đưa quyết định vào gần dữ liệu và gom nhiều giao dịch vào một request (TigerBeetle 2024, Deno 2023). Liên hệ [[hot-partition-va-thundering-herd]].
3. **Mọi lô cần một trần thời gian:** gom theo kích thước mà không có thời gian chờ tối đa thì latency vô hạn khi tải thấp (WarpStream, Booking).
4. **Cơ chế chờ phải thả sớm khi chờ vô ích:** gặp phụ thuộc mà vẫn chờ thì pipeline đứng (MariaDB 10.0.16, Booking 2015).
5. **Kích thước lô bị chặn bởi latency chấp nhận được của workload:** log chịu 0,45 giây (Robinhood 2025), Kafka cho giao dịch thì không (WarpStream 2026). Chọn theo workload, không theo mặc định.
6. **Gom lô dời chi phí sang chỗ khác:** lỗi giữa lô thì làm lại nhiều hơn (Cloudflare 2026); file nhỏ nếu không gom thì dồn sang compaction (Alibaba 2026); metadata commit thành phần lớn latency khi lô nhỏ (WarpStream 2026).
7. **Lô lớn cần đủ việc đang bay:** request lớn mà gửi một cái một lúc vẫn không bão hoà thiết bị; tính độ sâu hàng đợi theo Little's Law và chỉnh lại khi đổi phần cứng (ScyllaDB 2026).
8. **Đặt ghi nhỏ vào tầng rẻ cho ghi nhỏ, rồi đổ ra tầng rẻ cho file lớn:** database catalog trước, Parquet trên object storage sau (DuckLake 2026); gom ở phía server giữ được giao dịch, gom ở phía client thì không. [[duckdb-2026-ducklake-data-inlining]]
9. **Gom số đo ở đường nóng theo khoá ổn định (tenant) trước khi gửi**, để số event tỉ lệ với số khách chứ không với lưu lượng; chọn rõ hướng sai số cho phần đang gom trong bộ nhớ (WarpStream 2024: tính thiếu). [[warpstream-2024-billing-theo-usage]]
10. **Dùng lại kết nối là batching ở tầng mạng:** keep-alive trả DNS, NAT, handshake một lần cho nhiều request; trên Kubernetes nó còn giảm áp lực lên conntrack và cổng SNAT (ASOS 2021: latency giảm một nửa). [[asos-2021-aks-hieu-nang-phan-2]]

## Câu hỏi mở
- Chưa có nguồn đo **latency đuôi** của group commit hay batch theo thời gian ở production dưới tải dao động (khi tải thấp, lô chờ hết trần thời gian).
- Batch thích ứng (AIMD trên kích thước lô, như `adaptive_batch` ở [[atlassian-2026-opensearch-aosc]]) so với lô cố định: chưa có nguồn đối chiếu trực tiếp.
- TigerBeetle 2024 chỉ đưa con số "1000 lần" dạng lý thuyết; nguồn sau [[tigerbeetle-2026-trillion-transactions]] có số vận hành nhưng không so trên cùng workload với database đa dụng.
- Yahoo 2015 là benchmark do chính team Storm làm, cấu hình mặc định; chưa có nguồn so micro-batch và từng event trên workload production.
- Liên hệ: [[load-shedding-va-backpressure]] (điều tiết lượng việc đang bay), [[tach-compute-va-storage]] (object storage buộc phải gom lô), [[failover-va-replica]] (group commit và parallel replication), [[event-driven-va-message-queue]] (consumer theo lô), [[pipeline-du-lieu-va-analytics]] (micro-batch), [[query-planner-va-hieu-nang-truy-van]].
