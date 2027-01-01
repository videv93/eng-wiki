---
type: "company"
name: "Yelp"
years: "2016–2026"
sources: 16
---
# Yelp

## Mạch tiến hoá
Kafka của Yelp (hàng chục tỷ message/ngày) chuyển từ EC2 + Puppet lên PaaS nội bộ PaaSTA trên Kubernetes với operator tự viết và Cruise Control (2021) [[yelp-2021-kafka-on-paasta-phan-1]]; migration không downtime bằng cách gấp đôi broker rồi dời partition qua Cruise Control, darklaunch trước (2022) [[yelp-2022-kafka-on-paasta-phan-2]]. Trước Kafka, Cassandra đã lên Kubernetes bằng operator (2020) [[yelp-2020-cassandra-kubernetes-operator]]; failover giữa hai region dựa trên năng lực dư nằm sẵn trong mọi container và tài nguyên tự chỉnh (2021) [[yelp-2021-failover-strategy]]. Về front-end, monorepo JavaScript chuyển từ Flow sang TypeScript từng package trong hơn ba năm mà không lúc nào mất type checking [[yelp-2026-flow-sang-typescript]], và đổi bundler sang Rspack bằng cấu hình adapter [[yelp-2026-webpack-sang-rspack]]. Cũng trong monorepo đó, công cụ sinh kiểu GraphQL đã bị khai tử được thay bằng GraphQL Codegen theo cách trong suốt với developer, phần sửa công cụ được đẩy lên upstream [[yelp-2026-graphql-codegen]]. Tháng 4/2026, server-driven UI được nối với design system qua thư viện sinh từ một định nghĩa, có cơ chế version để app cũ vẫn hiển thị được [[yelp-2026-server-driven-ui-nhat-quan]]. Tháng 7/2026, việc train model được chuẩn hoá bằng một orchestrator khai báo thay cho script Spark riêng của từng team [[yelp-2026-training-orchestrator]]. Năm 2019, hệ dự đoán thời gian chờ nhà hàng đưa model qua dark launch trước khi rollout, vì dự đoán làm đổi chính hành vi khách [[yelp-2019-du-doan-thoi-gian-cho]]. Năm 2018 Yelp tách đọc order khỏi MySQL sang document trên Elasticsearch, có topic ghép sẵn để dựng lại và auditor kiểm thiếu hụt [[yelp-2018-fast-order-search]]. Năm 2018, pipeline từ MySQL sang Redshift được kiểm bằng cách đo độ giống của hai đầu [[yelp-2018-black-box-auditing]]. Năm 2020, việc đổi primary MySQL được tự động hoá bằng Orchestrator và ProxySQL [[yelp-2020-mysql-failover]]. Năm 2019 Kafka được tách sang ZooKeeper riêng mà không ngừng cluster [[yelp-2019-zookeeper-migration]]. Năm 2016, team quảng cáo dời số liệu từ MySQL sang Cassandra và phải học lại cách viết query [[yelp-2016-quang-cao-cassandra]]. Năm 2026, Yelp đo ai đọc partition nào trong lake và giảm được 33% tiền S3 [[yelp-2026-partition-access-s3]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2016 | 2. Tăng trưởng | Số liệu quảng cáo rời MySQL dùng chung sang Cassandra. | [[yelp-2016-quang-cao-cassandra]] |
| 2018 | 3. Quy mô lớn | Order search: document denormalize trên Elasticsearch dựng từ binlog MySQL qua Kafka và Flink, trễ 10–20 giây, auditor binary search hằng đêm. | [[yelp-2018-fast-order-search]] |
| 2018 | 3. Quy mô lớn | Kiểm dữ liệu MySQL và Redshift bằng MinHash theo partition, báo cáo hằng ngày. | [[yelp-2018-black-box-auditing]] |
| 2019 | 2. Tăng trưởng | Dự đoán thời gian chờ: Spark train, Python + model server Java phục vụ, feature blueprint, dark launch rồi rollout chậm. | [[yelp-2019-du-doan-thoi-gian-cho]] |
| 2019 | 4. Điều chỉnh | Dời Kafka sang ZooKeeper riêng bằng cách ghép node đích vào rồi tách ensemble. | [[yelp-2019-zookeeper-migration]] |
| 2020 | 3. Quy mô lớn | Operator Cassandra trên Kubernetes: reconcile, scale từng pod, etcd lock giữa region. | [[yelp-2020-cassandra-kubernetes-operator]] |
| 2020 | 3. Quy mô lớn | Đổi primary MySQL trong vài giây bằng Orchestrator và ProxySQL. | [[yelp-2020-mysql-failover]] |
| 2021 | 3. Quy mô lớn | Kafka on PaaSTA: broker thành pod với EBS gắn lại được, operator + Cruise Control; dựng cluster nhanh gấp đôi. | [[yelp-2021-kafka-on-paasta-phan-1]] |
| 2021 | 3. Quy mô lớn | Failover hai region: mỗi service luôn đủ container cho 2x traffic, autotuned defaults. | [[yelp-2021-failover-strategy]] |
| 2022 | 3. Quy mô lớn | Migrate từ EC2: hai đường vào, gấp đôi broker, remove_broker từng cái, rollback bằng git revert Terraform. | [[yelp-2022-kafka-on-paasta-phan-2]] |
| 2022 | 4. Điều chỉnh | Flow → TypeScript từng package (570 package, 1,4 triệu dòng) từ 2022 tới 2/2026; flowgen làm cầu nối, hạn EoL theo quý (bài 2026). | [[yelp-2026-flow-sang-typescript]] |
| 2023 | 4. Điều chỉnh | apollo-tooling bị khai tử → GraphQL Codegen sinh output giống hệt; fork plugin rồi đẩy lên upstream (v6); chuyển từng lô package, developer không đổi dòng nào (bài 2026). | [[yelp-2026-graphql-codegen]] |
| 2026 | 3. Quy mô lớn | Webpack → Rspack: cấu hình adapter, bật dần theo trang, cache di chuyển được; build tích hợp −52%. | [[yelp-2026-webpack-sang-rspack]] |
| 2026 | 3. Quy mô lớn | Konbini: định nghĩa component JSON sinh thư viện cho 4 nền tảng; spec + version của client, hàm migrate backport khi breaking change (bài 4/2026). | [[yelp-2026-server-driven-ui-nhat-quan]] |
| 2026 | 4. Điều chỉnh | Training Orchestrator: cấu hình Pydantic khai báo step và phụ thuộc, kiểm schema giữa step, chạy local, ghi cấu hình vào MLflow để tái lập. | [[yelp-2026-training-orchestrator]] |
| 2026 | 4. Điều chỉnh | Đo ai đọc partition nào; giảm 33% chi phí S3. | [[yelp-2026-partition-access-s3]] |

## Concept liên quan
- [[cdc-va-lakehouse]]
- [[chi-phi-ha-tang]]
- [[ci-va-build-quy-mo-lon]]
- [[connection-pooling-va-database-proxy]]
- [[consensus-va-consistency]]
- [[data-retention-va-xoa-du-lieu]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[doi-ngon-ngu-va-runtime]]
- [[event-driven-va-message-queue]]
- [[failover-va-replica]]
- [[ha-tang-tim-kiem]]
- [[hardware-failure-va-data-corruption]]
- [[key-value-store]]
- [[kien-truc-frontend]]
- [[migration-khong-downtime]]
- [[mo-hinh-hoa-du-lieu]]
- [[nen-tang-ml]]
- [[nen-tang-noi-bo-cho-service]]
- [[order-inventory-va-reservation]]
- [[pipeline-du-lieu-va-analytics]]
- [[quan-ly-fleet-va-migrate-code]]
- [[storage-engine]]
- [[stream-processing]]
- [[tach-compute-va-storage]]
- [[tu-dong-hoa-van-hanh]]
