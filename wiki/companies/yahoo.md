---
type: "company"
name: "Yahoo"
years: "2015–2017"
sources: 5
---
# Yahoo

## Mạch tiến hoá
Yahoo tạo BookKeeper năm 2009 làm WAL cho HDFS: một kho log tuần tự nhân bản theo quorum trên phần cứng phổ thông, metadata trong ZooKeeper. Đến 2015 nó là lớp lưu bền cho Cloud Messaging Service đa tenant (hơn 60 ứng dụng, khoảng 10 tỷ message/ngày, hơn 10 data center) [[yahoo-2015-bookkeeper]]. Cũng năm 2015, team Storm của Yahoo (khoảng 2.300 node) tự viết benchmark gần tải thật để so Storm với Flink và Spark Streaming [[yahoo-2015-streaming-benchmark]]. Năm 2017 Yahoo open source Screwdriver, hệ CD dùng chung toàn công ty đã lớn lên từ một lớp trên Jenkins [[yahoo-2017-screwdriver]]. Khoảng năm 2015, key-value store Sherpa tách thành hai tier và chuyển storage sang RocksDB [[yahoo-2015-sherpa-rocksdb]]. Cùng năm 2015, Yahoo dựng Cloud Object Store từ nhiều cluster Ceph nhỏ để chặn ảnh hưởng của việc phục hồi [[yahoo-2015-cloud-object-store]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2009 | 2. Tăng trưởng | BookKeeper: log nhân bản theo quorum, ban đầu làm WAL cho HDFS. | [[yahoo-2015-bookkeeper]] |
| 2015 | 3. Quy mô lớn | Cloud Messaging Service trên BookKeeper: 10 tỷ message/ngày, 250+ server, 25.000 queue. | [[yahoo-2015-bookkeeper]] |
| 2015 | 3. Quy mô lớn | Khoảng 2.300 node Storm; tự viết benchmark streaming (Kafka → Redis, cửa sổ 10 giây): Storm, Flink latency dưới giây, Spark micro-batch bậc thang. | [[yahoo-2015-streaming-benchmark]] |
| 2015 | 3. Quy mô lớn | Sherpa thêm tier low latency trên flash và RocksDB. | [[yahoo-2015-sherpa-rocksdb]] |
| 2015 | 3. Quy mô lớn | Cloud Object Store trên Ceph: nhiều cluster cỡ 3 petabyte, erasure coding 8/3. | [[yahoo-2015-cloud-object-store]] |
| 2017 | 3. Quy mô lớn | Screwdriver (open source): 25.000 build/ngày, pipeline trong repo, ephemeral environment cho PR, rollback bằng chạy lại trạng thái lưu; từ lớp trên Jenkins sang tự viết. | [[yahoo-2017-screwdriver]] |

## Concept liên quan
- [[batching-va-round-trip]]
- [[ci-va-build-quy-mo-lon]]
- [[deploy-va-release-an-toan]]
- [[event-driven-va-message-queue]]
- [[failover-va-replica]]
- [[key-value-store]]
- [[load-shedding-va-backpressure]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-noi-bo-cho-service]]
- [[object-storage-va-file-system]]
- [[pipeline-du-lieu-va-analytics]]
- [[storage-engine]]
- [[stream-processing]]
