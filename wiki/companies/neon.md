---
type: "company"
name: "Neon"
years: "2022–2026"
sources: 9
---
# Neon

## Mạch tiến hoá
Postgres serverless tách storage và compute, mỗi compute một pod Kubernetes. Incident 5/2025 ở us-east-1: compute rảnh không được tắt, subnet (cỡ nhỏ vì là region đời đầu) hết IP do hành vi giữ dư IP của AWS CNI; đổi cấu hình CNI giữa incident và revert sau đó tạo thêm lỗi [[neon-2025-aws-cni-outage]]. Năm 2026, sau hai incident control plane trong một tuần, Neon áp chuẩn postmortem của Databricks và gắn điểm rủi ro cho mọi thay đổi [[neon-2026-cai-thien-do-tin-cay]]. Một bài khái niệm năm 2024 bàn database-per-user với môi trường cô lập cho từng khách [[neon-2024-database-per-user]]. Cùng năm, Neon giải thích vì sao kiến trúc tách compute khỏi storage biến restore từ việc chép dữ liệu hàng giờ thành thao tác metadata [[neon-2026-restore-theo-branch]]. Một bài hướng dẫn năm 2025 dùng event trigger, outbox và LISTEN/NOTIFY để biến thay đổi schema thành sự kiện ngay trong Postgres [[neon-2025-postgres-as-platform]]. Cho client serverless không pool được, năm 2023 Neon giảm bước kết nối từ chín xuống bốn round-trip [[neon-2023-giam-round-trip-ket-noi]]. Năm 2024, một pageserver chết cho thấy control plane kiểu queue không hợp với máy có thể hỏng, và Neon đẩy nhanh việc chuyển sang storage controller [[neon-2024-su-co-pageserver]]. Năm 2022, Neon giải thích vì sao compute không có đĩa thì hợp với Paxos hơn Raft [[neon-2022-paxos-thay-raft]]. Cuối 2025, Neon đưa cache DNS về từng node Kubernetes [[neon-2025-nodelocaldns]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2022 | 2. Tăng trưởng | Replicate WAL sang safekeeper theo Paxos, bầu cử theo Raft. | [[neon-2022-paxos-thay-raft]] |
| 2023 | 2. Tăng trưởng | Driver serverless: bước kết nối Postgres từ chín xuống bốn round-trip. | [[neon-2023-giam-round-trip-ket-noi]] |
| 2024 | 3. Quy mô lớn | Bài khái niệm: database-per-user với môi trường cô lập cho từng khách. | [[neon-2024-database-per-user]] |
| 2024 | 3. Quy mô lớn | Một pageserver chết, 17.037 project phải chuyển bằng script; storage controller tự chuyển trong vài giây. | [[neon-2024-su-co-pageserver]] |
| 2025 | 3. Quy mô lớn | Incident IP: 500 pod mới/phút, 12.000 IP; WARM_ENI_TARGET giữ dư, WARM_IP_TARGET=1 chặn tạo pod 30 giây sau mỗi lần xoá. | [[neon-2025-aws-cni-outage]] |
| 2025 | 2. Tăng trưởng | (Nhà cung cấp, ví dụ giả định) Event trigger cho DDL + bảng outbox + LISTEN/NOTIFY: thay đổi schema thành sự kiện at-least-once trong Postgres. | [[neon-2025-postgres-as-platform]] |
| 2025 | 3. Quy mô lớn | Cache DNS trên từng node, CoreDNS bớt 97% query. | [[neon-2025-nodelocaldns]] |
| 2026 | 4. Điều chỉnh | Sau hai incident control plane: chuẩn postmortem Databricks, hơn 30 bản sửa, điểm rủi ro cho mỗi thay đổi. | [[neon-2026-cai-thien-do-tin-cay]] |
| 2026 | 3. Quy mô lớn | (Nhà cung cấp) Restore = tạo branch tại một LSN trên storage bất biến (safekeeper, pageserver, object storage), tính bằng giây. | [[neon-2026-restore-theo-branch]] |

## Concept liên quan
- [[backup-va-restore]]
- [[batching-va-round-trip]]
- [[cache-va-invalidation]]
- [[connection-pooling-va-database-proxy]]
- [[consensus-va-consistency]]
- [[deploy-va-release-an-toan]]
- [[dns-va-network]]
- [[event-driven-va-message-queue]]
- [[failover-va-replica]]
- [[migration-khong-downtime]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[query-planner-va-hieu-nang-truy-van]]
- [[sharding-va-tach-database]]
- [[su-co-va-postmortem]]
- [[tach-compute-va-storage]]
- [[transport-protocol]]
- [[tu-dong-hoa-van-hanh]]
