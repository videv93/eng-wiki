---
type: "company"
name: "Twitter"
years: "2010–2023"
sources: 12
---
# Twitter

## Mạch tiến hoá
Khi rời một MySQL duy nhất sang Cassandra và MySQL shard (Gizzard), thứ vỡ đầu tiên là sinh ID, dẫn tới Snowflake (64 bit, k-sorted, không phối hợp) [[twitter-2010-snowflake]]. Sau World Cup 2010, họ nhận ra monolith Rails (~200 kỹ sư) và storage shard theo thời gian đều là bottleneck. Họ chuyển sang JVM theo từng service (Tweet, timeline, user), xây Finagle, Zipkin, Decider, và hash tweet qua T-Bird. Năm 2013 số máy giảm 5–12 lần và họ chịu được đỉnh 143.199 TPS [[twitter-2013-tweets-per-second]]. Một thập kỷ sau, chính Gizzard được thay bằng MySQL + Vitess cho Users DB [[twitter-2023-scale-doc-users-db]], và dữ liệu phân tích (gần 1 exabyte) lên BigQuery trong khi serving vẫn on-prem [[twitter-2022-exabyte-len-gcp]]. Năm 2023 Twitter mô tả dịch vụ quản lý ràng buộc làm trọng tài cho mọi thao tác bảo trì trên cluster, sau nhiều lần Kafka thiếu replica do người và automation va nhau [[twitter-2023-constraint-management]]. Cũng năm 2023, SRE Data Platform thay các thao tác tay trên cluster Hadoop bằng một service điều khiển chạy qua workflow engine [[twitter-2023-cluster-operator-hadoop]]. Cũng năm 2023, vòng đời phần cứng của Blobstore được mô hình hoá thành trạng thái có automation và metric [[twitter-2023-blobstore-vong-doi-phan-cung]]. Năm 2022, Twitter thử chuyển edge mặc định sang cloud công cộng ở vài nước và đo tác động nghiệp vụ của latency khi không A/B được [[twitter-2022-do-tac-dong-latency-mang]]. Bản tóm tắt talk năm 2013 cho thấy timeline: 300K QPS đọc so với 6.000 ghi/giây nên fan-out lúc ghi vào Redis, trừ các tài khoản hàng chục triệu follower được trộn lúc đọc [[twitter-2013-timeline-fan-out]]. Về bảo mật nội bộ, năm 2021 security key thành kiểu 2FA duy nhất cho nhân viên sau incident năm 2020 [[twitter-2021-security-keys]]. Ở cache layer, theo talk của Yao Yue năm 2014 (qua HighScalability), Redis giữ timeline trên hơn 10.000 instance với kiểu dữ liệu tự thêm để latency ghi khi fan-out dự đoán được [[twitter-2014-redis-105tb]]. Cùng đợt lên GCP, pipeline nạp log chuyển từ batch sang streaming, latency từ vài giờ xuống vài phút [[twitter-2022-sparrow]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2010 | 2. Tăng trưởng | World Cup 2010: liên tục không truy cập được; bắt đầu kiến trúc lại. | [[twitter-2013-tweets-per-second]] |
| 2010 | 2. Tăng trưởng | Snowflake: ID 64 bit = timestamp + worker + sequence, không phối hợp; đã open source (alpha). | [[twitter-2010-snowflake]] |
| 2013 | 3. Quy mô lớn | Ruby → JVM theo service; Finagle, Viz/Zipkin, Decider; T-Bird (Gizzard + MySQL, hash). Đỉnh 143.199 TPS, số máy giảm 5–12 lần. | [[twitter-2013-tweets-per-second]] |
| 2013 | 3. Quy mô lớn | (Qua HighScalability) Home timeline fan-out lúc ghi vào Redis (3 bản, 800 phần tử); search ngược lại; tài khoản rất lớn chuyển sang trộn lúc đọc. | [[twitter-2013-timeline-fan-out]] |
| 2014 | 3. Quy mô lớn | (Qua HighScalability, talk Yao Yue) Redis 105 TB RAM, 39 triệu QPS: fork 2.4 thêm Hybrid List và BTree, cluster qua proxy, log tổng hợp tại máy. | [[twitter-2014-redis-105tb]] |
| 2019 | 4. Điều chỉnh | Bắt đầu đưa dữ liệu phân tích từ HDFS lên BigQuery; 2022: gần 1 exabyte, ingest một dataset 2 tuần → 1 giờ. | [[twitter-2022-exabyte-len-gcp]] |
| 2020→2022 | 3. Quy mô lớn | Sparrow: pipeline log batch (vài giờ) → streaming trên GCP (Beam/Dataflow → BigQuery), còn phút/giây (bài 6/2022). | [[twitter-2022-sparrow]] |
| 2021 | 3. Quy mô lớn | Security key (WebAuthn) bắt buộc cho hệ nội bộ: hơn 5.500 người, dưới 3 tháng, 90% tới hạn, 100% sau một tháng. | [[twitter-2021-security-keys]] |
| 2022 | 3. Quy mô lớn | Đổi edge mặc định sang edge cloud công cộng ở vài nước; đo tác động bằng phản thực (CausalImpact) vì không chia ngẫu nhiên được. | [[twitter-2022-do-tac-dong-latency-mang]] |
| 2023 | 4. Điều chỉnh | URS từ Gizzard sang MySQL + Vitess; VTGate scale đọc lên hàng triệu QPS. | [[twitter-2023-scale-doc-users-db]] |
| 2023 | 3. Quy mô lớn | Dịch vụ quản lý ràng buộc làm trọng tài cho thao tác bảo trì cluster; chặn under-replication Kafka. | [[twitter-2023-constraint-management]] |
| 2023 | 3. Quy mô lớn | Data Platform Cluster Operator: service tự động hoá thêm/gỡ host Hadoop qua workflow engine. | [[twitter-2023-cluster-operator-hadoop]] |
| 2023 | 3. Quy mô lớn | Blobstore: bốn trạng thái vòng đời máy, provisioner mỗi 24 giờ, tự gửi máy hỏng sang Site Ops có rate limiting, metric cho mọi công cụ. | [[twitter-2023-blobstore-vong-doi-phan-cung]] |

## Concept liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[doi-ngon-ngu-va-runtime]]
- [[failover-va-replica]]
- [[hot-partition-va-thundering-herd]]
- [[migration-khong-downtime]]
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
- [[object-storage-va-file-system]]
- [[observability-va-monitoring]]
- [[pipeline-du-lieu-va-analytics]]
- [[realtime-va-fan-out]]
- [[sharding-va-tach-database]]
- [[sinh-id-phan-tan]]
- [[stream-processing]]
- [[su-co-va-postmortem]]
- [[thu-nghiem-ab-va-experimentation]]
- [[tu-dong-hoa-van-hanh]]
- [[xac-thuc-va-phan-quyen]]
