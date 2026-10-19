---
type: "company"
name: "Instagram"
years: "2011–2019"
sources: 7
---
# Instagram

## Mạch tiến hoá
Bắt đầu bằng stack "nhàm chán" (Django + Postgres + Redis + Memcached trên EC2). Nguyên tắc: đơn giản, không phát minh lại, dùng đồ đã kiểm chứng. 3 kỹ sư vận hành được 14 triệu user [[instagram-2011-what-powers-instagram]]. Cùng năm họ giữ Postgres, chia hàng nghìn shard logic và sinh ID 64 bit ngay trong DB thay vì dựng service kiểu Snowflake [[instagram-2011-sharding-ids]].

Sau khi về Facebook và trải qua cơn bão 2012, họ lên 3 data center. Việc này buộc họ thiết kế lại cache (invalidate qua replication, memcache lease) [[instagram-2015-multi-datacenter]]. Ở quy mô hàng trăm triệu user họ vẫn giữ Python, tối ưu runtime (tắt GC) để lấy thêm ~10% capacity [[instagram-2017-tat-python-gc]]. Năm 2013, hơn 10.000 like/giây vẫn trên cùng Postgres nhờ tận dụng tính năng sẵn có của DB [[instagram-2013-postgres-5-meo]]. Năm 2015, Instagram chuyển toàn bộ search sang Unicorn của Facebook, dùng luồng sự kiện best-effort cộng dựng lại định kỳ từ snapshot DB [[instagram-2015-search-unicorn]]. Năm 2019, monolith Python vài triệu dòng gặp giới hạn của tính động (khởi động hơn 20 giây, side effect khi import) và Instagram thêm strict modules thay vì viết lại [[instagram-2019-python-strict-modules]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2011 | 1. Khởi đầu | Django + Postgres (12 máy shard + 12 replica) + Redis + Memcached + Gearman trên EC2; 3 kỹ sư, 14 triệu user. | [[instagram-2011-what-powers-instagram]] |
| 2011 | 1. Khởi đầu | Hàng nghìn shard logic (schema Postgres); ID 64 bit = 41 bit thời gian + 13 bit shard + 10 bit sequence, sinh bằng PL/pgSQL. | [[instagram-2011-sharding-ids]] |
| 2012 | 2. Tăng trưởng | Bão Virginia làm sập gần nửa số instance; 36 giờ dựng lại. | [[instagram-2015-multi-datacenter]] |
| 2013 | 3. Quy mô lớn | 200 triệu MAU; bắt đầu chuyển từ AWS sang hạ tầng Facebook. | [[instagram-2015-multi-datacenter]] |
| 2013 | 2. Tăng trưởng | >10.000 like/giây vẫn trên Postgres: partial/functional index, pg_reorg, WAL-E, autocommit. | [[instagram-2013-postgres-5-meo]] |
| 2015 | 3. Quy mô lớn | 3 data center; 400 triệu MAU, >1 triệu req/giây; cache invalidate qua PgQ, memcache lease, denormalize counter. | [[instagram-2015-multi-datacenter]] |
| 2015 | 3. Quy mô lớn | Đầu 2015 chuyển search từ Elasticsearch sang Unicorn của Facebook; Firehose best-effort + base build từ Hive; media search cho Explore. | [[instagram-2015-search-unicorn]] |
| 2016 | 3. Quy mô lớn | Tắt GC của CPython (`gc.set_threshold(0)` + `os._exit`): -8GB RAM/máy, ~10% capacity. | [[instagram-2017-tat-python-gc]] |
| 2019 | 3. Quy mô lớn | Python at scale: monolith khởi động hơn 20 giây, import có side effect, trạng thái toàn cục; strict modules (opt-in, kiểm thuần, bất biến, __slots__). | [[instagram-2019-python-strict-modules]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[chon-database-theo-workload]]
- [[do-tin-cay-va-multi-region]]
- [[doi-ngon-ngu-va-runtime]]
- [[event-driven-va-message-queue]]
- [[ha-tang-tim-kiem]]
- [[hot-partition-va-thundering-herd]]
- [[monolith-va-microservices]]
- [[realtime-va-fan-out]]
- [[scale-doc-truoc]]
- [[sharding-va-tach-database]]
- [[sinh-id-phan-tan]]
- [[su-co-va-postmortem]]
