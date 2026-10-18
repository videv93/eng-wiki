---
type: "company"
name: "Yahoo"
years: "2015–2015"
sources: 2
---
# Yahoo

## Mạch tiến hoá
Yahoo tạo BookKeeper năm 2009 làm WAL cho HDFS: một kho log tuần tự nhân bản theo quorum trên phần cứng phổ thông, metadata trong ZooKeeper. Đến 2015 nó là lớp lưu bền cho Cloud Messaging Service đa tenant (hơn 60 ứng dụng, khoảng 10 tỷ message/ngày, hơn 10 data center) [[yahoo-2015-bookkeeper]]. Cũng năm 2015, team Storm của Yahoo (khoảng 2.300 node) tự viết benchmark gần tải thật để so Storm với Flink và Spark Streaming [[yahoo-2015-streaming-benchmark]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2009 | 2. Tăng trưởng | BookKeeper: log nhân bản theo quorum, ban đầu làm WAL cho HDFS. | [[yahoo-2015-bookkeeper]] |
| 2015 | 3. Quy mô lớn | Cloud Messaging Service trên BookKeeper: 10 tỷ message/ngày, 250+ server, 25.000 queue. | [[yahoo-2015-bookkeeper]] |
| 2015 | 3. Quy mô lớn | Khoảng 2.300 node Storm; tự viết benchmark streaming (Kafka → Redis, cửa sổ 10 giây): Storm, Flink latency dưới giây, Spark micro-batch bậc thang. | [[yahoo-2015-streaming-benchmark]] |

## Concept liên quan
- [[batching-va-round-trip]]
- [[event-driven-va-message-queue]]
- [[load-shedding-va-backpressure]]
- [[nen-tang-noi-bo-cho-service]]
- [[pipeline-du-lieu-va-analytics]]
