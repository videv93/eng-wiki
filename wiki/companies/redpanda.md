---
type: "company"
name: "Redpanda"
years: "2022–2026"
sources: 7
---
# Redpanda

## Mạch tiến hoá
Streaming tương thích Kafka, Redpanda Cloud chạy BYOC trên ba cloud. Trong incident GCP 12/6/2025, theo Redpanda, hàng trăm cluster không bị ảnh hưởng vì không có metadata hay dịch vụ quan trọng nằm ngoài cluster (cell-based); chỉ alerting thuê ngoài mất thông báo [[redpanda-2025-su-co-gcp]]. Năm 2026 Redpanda giới thiệu hai cách chịu mất region: shadow link asynchronous replication giữ nguyên offset [[redpanda-2026-shadow-linking]] và stretch cluster một cluster Raft trải nhiều region, kèm probe để rolling restart theo trạng thái replica thật [[redpanda-2026-stretch-cluster]]. Trước đó, một bài khách năm 2023 kể dự án FinTech đổi từ Kafka managed sang Redpanda tự host vì latency, giữ nguyên client Kafka [[redpanda-2023-equal-experts-kafka-sang-redpanda]]. Giữa năm 2026, Redpanda công bố cách tái hiện lỗi lệch replica do compaction của Kafka và cách họ tránh nó [[redpanda-2026-kafka-compaction-lech-replica]]. Năm 2023, Redpanda giải thích vì sao họ vẫn `fsync` dù đã có Raft [[redpanda-2023-vi-sao-can-fsync]]. Năm 2022, Redpanda sửa cách đổi thành viên Raft để partition không mất khả năng chịu lỗi giữa chừng [[redpanda-2022-raft-reconfiguration]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2022 | 3. Quy mô lớn | Đổi thành viên Raft theo thứ tự thêm trước, bớt sau. | [[redpanda-2022-raft-reconfiguration]] |
| 2023 | 2. Tăng trưởng | (Bài khách, Equal Experts) Hệ cảnh báo thị trường đổi Kafka managed sang Redpanda tự host trên Graviton để đạt latency vài chục ms. | [[redpanda-2023-equal-experts-kafka-sang-redpanda]] |
| 2023 | 3. Quy mô lớn | Chứng minh và tái hiện việc một node mất dữ liệu chưa fsync làm cả cluster mất dữ liệu. | [[redpanda-2023-vi-sao-can-fsync]] |
| 2025 | 3. Quy mô lớn | Incident GCP: cell-based, NVMe cục bộ, RF ≥ 3; một cluster staging mất node; observability tự host. | [[redpanda-2025-su-co-gcp]] |
| 2026 | 3. Quy mô lớn | Shadow link: asynchronous replication giữ offset cho DR, active-passive (bài nhà cung cấp). | [[redpanda-2026-shadow-linking]] |
| 2026 | 3. Quy mô lớn | Stretch cluster: một cluster Raft trải nhiều region (RPO = 0); probe trước/sau restart broker (bài nhà cung cấp). | [[redpanda-2026-stretch-cluster]] |
| 2026 | 4. Điều chỉnh | (Nhà cung cấp) Compaction của Kafka xoá tombstone theo giờ gây lệch replica; Redpanda phối hợp giữa các replica. | [[redpanda-2026-kafka-compaction-lech-replica]] |

## Concept liên quan
- [[cell-based-va-blast-radius]]
- [[consensus-va-consistency]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[failover-va-replica]]
- [[hardware-failure-va-data-corruption]]
- [[storage-engine]]
- [[su-co-va-postmortem]]
