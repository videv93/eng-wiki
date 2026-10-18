---
type: "company"
name: "Yelp"
years: "2020–2022"
sources: 4
---
# Yelp

## Mạch tiến hoá
Kafka của Yelp (hàng chục tỷ message/ngày) chuyển từ EC2 + Puppet lên PaaS nội bộ PaaSTA trên Kubernetes với operator tự viết và Cruise Control (2021) [[yelp-2021-kafka-on-paasta-phan-1]]; migration không downtime bằng cách gấp đôi broker rồi dời partition qua Cruise Control, darklaunch trước (2022) [[yelp-2022-kafka-on-paasta-phan-2]]. Trước Kafka, Cassandra đã lên Kubernetes bằng operator (2020) [[yelp-2020-cassandra-kubernetes-operator]]; failover giữa hai region dựa trên năng lực dư nằm sẵn trong mọi container và tài nguyên tự chỉnh (2021) [[yelp-2021-failover-strategy]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020 | 3. Quy mô lớn | Operator Cassandra trên Kubernetes: reconcile, scale từng pod, khoá etcd giữa region. | [[yelp-2020-cassandra-kubernetes-operator]] |
| 2021 | 3. Quy mô lớn | Kafka on PaaSTA: broker thành pod với EBS gắn lại được, operator + Cruise Control; dựng cụm nhanh gấp đôi. | [[yelp-2021-kafka-on-paasta-phan-1]] |
| 2021 | 3. Quy mô lớn | Failover hai region: mỗi service luôn đủ container cho 2x traffic, autotuned defaults. | [[yelp-2021-failover-strategy]] |
| 2022 | 3. Quy mô lớn | Migrate từ EC2: hai đường vào, gấp đôi broker, remove_broker từng cái, rollback bằng git revert Terraform. | [[yelp-2022-kafka-on-paasta-phan-2]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[migration-khong-downtime]]
- [[nen-tang-noi-bo-cho-service]]
- [[tach-compute-va-storage]]
- [[tu-dong-hoa-van-hanh]]
