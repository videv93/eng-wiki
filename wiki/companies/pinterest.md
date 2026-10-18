---
type: "company"
name: "Pinterest"
years: "2014–2021"
sources: 4
---
# Pinterest

## Mạch tiến hoá
Năm 2015 Pinterest sinh sẵn nội dung cho mọi user và lưu trong HBase, cách đã đưa họ tới 100 triệu MAU nhưng tốn lưu trữ và khó thử nghiệm. Họ xây 9 hệ thống C++/RocksDB để sinh feed lúc đọc [[pinterest-2018-kien-truc-feed]]. Phía dưới là tầng cache memcached + mcrouter sidecar, hơn 150 triệu req/s [[pinterest-2020-scale-cache]]. Mảng quảng cáo chạy hai pipeline Kafka Streams hot-hot cho ngân sách và pacing, tự chuyển theo health (2021) [[pinterest-2021-ads-streaming-ha]]. Mốc sớm nhất trong wiki là năm 2014: pipeline analytics batch hằng ngày trên Hadoop ghi vào HBase đã gộp sẵn [[pinterest-2014-analytics-pipeline]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2014 | 2. Tăng trưởng | Analytics cho doanh nghiệp: pipeline Hadoop MapReduce hằng ngày (khoảng 100 job, từng mất 19 giờ) ghi vào HBase gộp sẵn. | [[pinterest-2014-analytics-pipeline]] |
| 2015 | 3. Quy mô lớn | 100 triệu MAU; feed sinh sẵn (fan-out lúc ghi) lưu trong HBase. | [[pinterest-2018-kien-truc-feed]] |
| 2018 | 3. Quy mô lớn | Feed sinh lúc đọc: Apiary, Polaris, Aperture, Scorpion, Pixie; chuyển sang C++/RocksDB, Rocksplicator. | [[pinterest-2018-kien-truc-feed]] |
| 2020 | 3. Quy mô lớn | Cache: hàng nghìn máy, hàng trăm TB, hơn 150M req/s; mcrouter sidecar, extstore, replicate xuyên AZ. | [[pinterest-2020-scale-cache]] |
| 2021 | 3. Quy mô lớn | Ads streaming: hai pipeline Kafka Streams hot-hot, Health Monitor, chuyển tự động có grace period. | [[pinterest-2021-ads-streaming-ha]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[do-tin-cay-va-multi-region]]
- [[doi-ngon-ngu-va-runtime]]
- [[event-driven-va-message-queue]]
- [[failover-va-replica]]
- [[hot-partition-va-thundering-herd]]
- [[nen-tang-noi-bo-cho-service]]
- [[pipeline-du-lieu-va-analytics]]
- [[realtime-va-fan-out]]
- [[tu-dong-hoa-van-hanh]]
