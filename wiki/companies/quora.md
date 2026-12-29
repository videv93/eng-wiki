---
type: "company"
name: "Quora"
years: "2013–2021"
sources: 5
---
# Quora

## Mạch tiến hoá
Quora dùng MySQL (tự shard), HBase và Redis trên AWS. Năm 2016 họ diễn tập thảm hoạ (Game Day): dựng lại cả site ở region khác chỉ từ backup, mất chưa tới 5 giờ [[quora-2016-chiu-tham-hoa]]. Về sau họ chuyển HBase sang MyRocks để dùng chung kiến thức và công cụ với MySQL, p99 ổn định hơn hẳn [[quora-2021-hbase-sang-myrocks]]. Từ sớm (khoảng 2013), cron chạy trên một máy được thay bằng hệ cron phân tán dựa trên một bảng trung tâm [[quora-2013-distributed-cron]]. Về chi phí, năm 2018 Quora tự động hoá việc đổi Reserved Instance cho khớp mức dùng EC2 thật [[quora-2018-ec2-reserved-instances]]. Năm 2020, Quora kể việc tự làm sharding MySQL: từ chuyển cả bảng giữa các partition sang shard theo dải cho vài bảng lớn, migrate qua dark read/write và replay ngược để có đường lùi [[quora-2020-mysql-sharding]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2013 | 2. Tăng trưởng | Cron từ một máy sang worker phân tán giữ chỗ job trong bảng trung tâm, tự đặt lại job mồ côi. | [[quora-2013-distributed-cron]] |
| 2016 | 2. Tăng trưởng | Game Day: dựng lại Quora ở us-west-2 từ backup nhân bản trong chưa tới 5 giờ. | [[quora-2016-chiu-tham-hoa]] |
| 2018 | 3. Quy mô lớn | Tự động đổi convertible Reserved Instance hằng ngày; chênh dưới 0,6% so với lý tưởng, bớt 6 giờ/tuần việc tay. | [[quora-2018-ec2-reserved-instances]] |
| 2020 | 3. Quy mô lớn | Từ vertical sharding (chuyển bảng giữa partition) sang horizontal sharding theo bảng, range-based; migrate qua dark read/write, cutover bằng rename, replay ngược. | [[quora-2020-mysql-sharding]] |
| 2021 | 3. Quy mô lớn | HBase → MyRocks: hơn 85% QPS key-value đã chuyển; p99 ~80ms → dưới 4ms. | [[quora-2021-hbase-sang-myrocks]] |

## Concept liên quan
- [[backup-va-restore]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[cron-va-scheduling]]
- [[failover-va-replica]]
- [[migration-khong-downtime]]
- [[nen-tang-noi-bo-cho-service]]
- [[sharding-va-tach-database]]
- [[storage-engine]]
- [[su-co-va-postmortem]]
- [[tu-dong-hoa-van-hanh]]
