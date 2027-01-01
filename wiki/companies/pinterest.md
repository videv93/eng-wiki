---
type: "company"
name: "Pinterest"
years: "2013–2025"
sources: 15
---
# Pinterest

## Mạch tiến hoá
Năm 2015 Pinterest sinh sẵn nội dung cho mọi user và lưu trong HBase, cách đã đưa họ tới 100 triệu MAU nhưng tốn lưu trữ và khó thử nghiệm. Họ xây 9 hệ thống C++/RocksDB để sinh feed lúc đọc [[pinterest-2018-kien-truc-feed]]. Phía dưới là cache layer memcached + mcrouter sidecar, hơn 150 triệu req/s [[pinterest-2020-scale-cache]]. Mảng quảng cáo chạy hai pipeline Kafka Streams hot-hot cho ngân sách và pacing, tự chuyển theo health (2021) [[pinterest-2021-ads-streaming-ha]]. Mốc sớm nhất trong wiki là năm 2014: pipeline analytics batch hằng ngày trên Hadoop ghi vào HBase đã gộp sẵn [[pinterest-2014-analytics-pipeline]]. Trước đó, theo talk được HighScalability tóm tắt (2013), họ đi từ một MySQL (2010) qua giai đoạn năm công nghệ DB cùng hỏng tới MySQL shard thủ công với ID nhúng shard (2012) [[pinterest-2013-tu-0-den-hang-chuc-ty-pageview]]; năm 2017 họ dựng tracing phân tán Pintrace [[pinterest-2017-distributed-tracing]]. Năm 2020, CI của monorepo Java dùng đồ thị Bazel để chỉ chạy target bị ảnh hưởng, P50 nhanh gấp 2,7 lần [[pinterest-2021-ci-nhanh-hon-50]]. Đầu 2020, bật HTTP/2 cho vài endpoint làm lộ lỗi rò bộ nhớ ở app iOS, mất vài tháng truy và gần một năm mới bật lại [[pinterest-2021-su-co-oom-ios]]. Chi tiết storage layer được kể năm 2015: 4.096 shard ảo trên MySQL, ID 64 bit tự chỉ shard, object dạng JSON để không phải ALTER, và nguyên tắc không đọc slave trong production [[pinterest-2015-sharding-mysql]]. Cùng năm, một bài quan điểm của Marty Weiner giải thích lý do: Pinterest từng chạy cùng lúc bảy kho dữ liệu và, theo tác giả, chỉ MySQL chưa từng làm mất dữ liệu [[pinterest-2015-yeu-mysql]]. Năm 2018, metric rời OpenTSDB sang TSDB in-memory tự viết Goku [[pinterest-2018-goku]]. Cùng năm đó hệ quảng cáo có service đếm hành động riêng, giữ event gốc và đếm lúc đọc [[pinterest-2018-dem-hanh-dong-quang-cao]]. Năm 2022, model gợi ý chuyển từ CPU sang GPU để chạy được kiến trúc transformer lớn hơn nhiều [[pinterest-2022-ml-inference-gpu]]. Năm 2019, Pinterest kể cách giữ Presto đứng vững, từ schema 282 MB tới worker chậm kéo cả cluster [[pinterest-2019-presto]]. Năm 2025, lúc đưa search lên Kubernetes, Pinterest lần ra công cụ monitoring làm chậm một phần triệu request [[pinterest-2025-search-mot-phan-trieu]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2010 | 1. Khởi đầu | 1 MySQL nhỏ trên Rackspace (3/2010) → EC2, MySQL + slave, MongoDB cho counter (1/2011). | [[pinterest-2013-tu-0-den-hang-chuc-ty-pageview]] |
| 2011 | 2. Tăng trưởng | Gấp đôi mỗi 1,5 tháng: 5 công nghệ DB (Cassandra, Membase, Mongo...) hỏng đủ kiểu; kiến trúc lại về MySQL shard + Redis + Memcache + Solr (1/2012). | [[pinterest-2013-tu-0-den-hang-chuc-ty-pageview]] |
| 2011→2012 | 2. Tăng trưởng | Sharding MySQL: 4.096 shard ảo, ID 64 bit chứa shard/type/local, object JSON + bảng mapping, chỉ đọc/ghi master; chạy từ đầu 2012 (bài 8/2015). | [[pinterest-2015-sharding-mysql]] |
| 2012 | 3. Quy mô lớn | Preshard 8 máy × 512 DB, ID 64 bit nhúng shard ID; chuyển dữ liệu 4–5 tháng có feature freeze; 88 MySQL, 200 Memcache, 40 kỹ sư (10/2012). | [[pinterest-2013-tu-0-den-hang-chuc-ty-pageview]] |
| 2014 | 2. Tăng trưởng | Analytics cho doanh nghiệp: pipeline Hadoop MapReduce hằng ngày (khoảng 100 job, từng mất 19 giờ) ghi vào HBase gộp sẵn. | [[pinterest-2014-analytics-pipeline]] |
| 2015 | 3. Quy mô lớn | 100 triệu MAU; feed sinh sẵn (fan-out lúc ghi) lưu trong HBase. | [[pinterest-2018-kien-truc-feed]] |
| 2015 | 2. Tăng trưởng | Bài quan điểm: sau khi chạy bảy kho dữ liệu, quay về MySQL; độ trưởng thành là tiêu chí chính. | [[pinterest-2015-yeu-mysql]] |
| 2017 | 3. Quy mô lớn | Pintrace: tracing Python/Java qua framework chung, lấy mẫu 0,3%, collector Spark Streaming → Elasticsearch, open source vào OpenZipkin. | [[pinterest-2017-distributed-tracing]] |
| 2018 | 3. Quy mô lớn | Feed sinh lúc đọc: Apiary, Polaris, Aperture, Scorpion, Pixie; chuyển sang C++/RocksDB, Rocksplicator. | [[pinterest-2018-kien-truc-feed]] |
| 2018 | 3. Quy mô lớn | Goku, TSDB in-memory bằng C++, thay OpenTSDB trên HBase: nén Gorilla, inverted index, gộp tại node. | [[pinterest-2018-goku]] |
| 2018 | 3. Quy mô lớn | Aperture: giữ event theo bucket thời gian trên RocksDB, dedup và đếm lúc đọc cho quảng cáo. | [[pinterest-2018-dem-hanh-dong-quang-cao]] |
| 2019 | 3. Quy mô lớn | Presto trên 450 máy; controller tự tắt worker chậm. | [[pinterest-2019-presto]] |
| 2020 | 3. Quy mô lớn | Cache: hàng nghìn máy, hàng trăm TB, hơn 150M req/s; mcrouter sidecar, extstore, replicate xuyên AZ. | [[pinterest-2020-scale-cache]] |
| 2020 | 3. Quy mô lớn | CI monorepo Java Optimus: build-collector chọn target bằng Bazel rdeps, release rule riêng, chạy song song; P50 52 → 19 phút (bài 2021). | [[pinterest-2021-ci-nhanh-hon-50]] |
| 2020 | 3. Quy mô lớn | Incident OOM app iOS khi bật HTTP/2: HTTPBodyStream thiếu delegate gặp redirect; endpoint test qua thí nghiệm (bài 2021). | [[pinterest-2021-su-co-oom-ios]] |
| 2021 | 3. Quy mô lớn | Ads streaming: hai pipeline Kafka Streams hot-hot, Health Monitor, chuyển tự động có grace period. | [[pinterest-2021-ads-streaming-ha]] |
| 2022 | 3. Quy mô lớn | Model server từ CPU sang GPU: gộp op và copy, CUDA Graph, batch lớn; model gấp 77 lần, chi phí không đổi. | [[pinterest-2022-ml-inference-gpu]] |
| 2025 | 3. Quy mô lớn | Manas lên Kubernetes: cAdvisor làm chậm một phần triệu request. | [[pinterest-2025-search-mot-phan-trieu]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[ci-va-build-quy-mo-lon]]
- [[counter-va-aggregation-gan-dung]]
- [[do-tin-cay-va-multi-region]]
- [[doi-ngon-ngu-va-runtime]]
- [[event-driven-va-message-queue]]
- [[failover-va-replica]]
- [[ha-tang-llm-inference]]
- [[ha-tang-tim-kiem]]
- [[hot-partition-va-thundering-herd]]
- [[migration-khong-downtime]]
- [[nen-tang-ml]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[olap-va-query-engine]]
- [[pipeline-du-lieu-va-analytics]]
- [[realtime-va-fan-out]]
- [[sharding-va-tach-database]]
- [[sinh-id-phan-tan]]
- [[stream-processing]]
- [[su-co-va-postmortem]]
- [[time-series-storage]]
- [[timeout-va-tail-latency]]
- [[tracing-phan-tan]]
- [[transport-protocol]]
- [[tu-dong-hoa-van-hanh]]
