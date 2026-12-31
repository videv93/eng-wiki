---
type: "company"
name: "Segment"
years: "2017–2018"
sources: 6
---
# Segment

## Mạch tiến hoá
Nguồn chính kể đủ một vòng: một queue chung bị head-of-line blocking → mỗi destination một service + queue + repo → thư viện lệch phiên bản, chi phí vận hành tăng tuyến tính → gom 140+ service về một [[segment-2018-goodbye-microservices]]. Cùng thời kỳ, AWS chiếm 2/3 giá vốn; ba tháng tối ưu giảm >1 triệu USD/năm, trong đó có một hot shard DynamoDB do khách hàng dùng sai [[segment-2017-dynamodb-trieu-do]]. Thêm KSUID, cách sinh ID sắp được theo thời gian mà không cần phối hợp [[segment-2017-ksuid]]. Cùng năm, Centrifuge thay các queue theo đích bằng queue ảo theo cặp (khách, đích) lưu trong MySQL, giữ fault isolation phía đích sau khi gộp service [[segment-2018-centrifuge]]. Cũng năm 2018, số tài khoản AWS tăng lên vài chục để cô lập bảo mật và rate limit; quyền vào được gom qua Okta và một tài khoản hub, không nhân viên nào còn AWS key [[segment-2018-iam-100-tai-khoan-aws]]. Năm 2017, việc bỏ event trùng rời Memcached sang RocksDB trên từng worker Kafka [[segment-2017-dedup-kafka-rocksdb]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| trước 2018 (năm không nêu) | 2. Tăng trưởng | Một queue chung → head-of-line blocking; tách mỗi destination một service + queue, rồi mỗi cái một repo. | [[segment-2018-goodbye-microservices]] |
| 2016 | 2. Tăng trưởng | AWS = 2/3 giá vốn; 3 tháng giảm >1 triệu USD/năm (hot shard DynamoDB, bin packing, auto-scaling, Terraform module). | [[segment-2017-dynamodb-trieu-do]] |
| trước 2018 (năm không nêu) | 3. Quy mô lớn | 140+ service, thư viện chung lệch phiên bản; 3 kỹ sư chủ yếu giữ hệ thống sống. | [[segment-2018-goodbye-microservices]] |
| ~2017 (theo wiki) | 2. Tăng trưởng | KSUID: 32 bit thời gian + 128 bit ngẫu nhiên (năm theo wiki, bài không ghi ngày). | [[segment-2017-ksuid]] |
| 2017 | 3. Quy mô lớn | Dedup event bằng Kafka và RocksDB, cửa sổ bốn tuần, thay Memcached. | [[segment-2017-dedup-kafka-rocksdb]] |
| 2018 | 4. Điều chỉnh | Gom về một service + monorepo (một phiên bản mỗi dependency), Centrifuge thay các queue, Traffic Recorder cho test. | [[segment-2018-goodbye-microservices]] |
| 2018 | 3. Quy mô lớn | Centrifuge: queue ảo theo (khách, đích) trên MySQL, một Director ghi mỗi DB, xoay vòng DB 30 phút; 400K request/giây ra ngoài, giữ 85 triệu event khi một đối tác sập. | [[segment-2018-centrifuge]] |
| 2018 | 3. Quy mô lớn | Từ vài tài khoản AWS lên vài chục: hub-and-spoke qua Okta, role theo team, bỏ hẳn AWS key của nhân viên, công cụ aws-okta. | [[segment-2018-iam-100-tai-khoan-aws]] |

## Concept liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[chi-phi-ha-tang]]
- [[data-retention-va-xoa-du-lieu]]
- [[event-driven-va-message-queue]]
- [[hot-partition-va-thundering-herd]]
- [[idempotency-va-dedup]]
- [[monolith-va-microservices]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-noi-bo-cho-service]]
- [[sinh-id-phan-tan]]
- [[webhook-va-event-delivery]]
- [[xac-thuc-va-phan-quyen]]
