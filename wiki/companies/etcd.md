---
type: "company"
name: "etcd"
years: "2017–2025"
sources: 3
---
# etcd

## Mạch tiến hoá
Hai nguồn của etcd trong wiki. Hướng dẫn triển khai trên AWS EC2 (đăng 2017): theo etcd, kho đồng thuận mạnh thêm node là thêm độ bền nhưng ghi chậm đi, nên scale dọc chứ không scale ngang; ASG dùng để giữ số node chứ không để co giãn; EBS bền hơn nhưng chậm hơn instance store [[etcd-2017-trien-khai-tren-aws]]. Năm 2025, nâng cấp v3.5 → v3.6 hỏng vì membership ghi ở hai kho và một bug từ 2021 chỉ ghi promote learner vào kho cũ; lỗi ngủ yên tới khi kho mới thành source of truth, và bản sửa đầu sót trường hợp learner nhận snapshot sai từ máy cũ [[etcd-2025-loi-nang-cap-3-5-len-3-6]]. Năm 2023, maintainer etcd hướng dẫn xử lý DB vượt quota: compaction rồi defrag offline từng member vì bản online của 3.5 có thể mất nhất quán khi crash, và tách Kubernetes event ra cluster etcd riêng [[etcd-2023-debug-db-qua-lon]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2017 | 3. Quy mô lớn | Hướng dẫn chạy etcd trên EC2: scale dọc, ASG để tự chữa lành, 3 thành viên/2 AZ, snapshot lên S3, EBS vs instance store. | [[etcd-2017-trien-khai-tren-aws]] |
| 2021 | 4. Điều chỉnh | Bug từ v3.5.1: promote learner chỉ ghi v2store; lộ ra khi nâng v3.6 (v3store là source of truth); sửa v3.5.20, rồi v3.5.24 cho ca snapshot từ máy cũ (2025). | [[etcd-2025-loi-nang-cap-3-5-len-3-6]] |
| 2023 | 4. Điều chỉnh | Hướng dẫn debug DB quá lớn: quota 2–8 GB, compaction + defrag offline từng member (defrag online 3.5 có thể mất nhất quán), tách Kubernetes event ra cluster riêng. | [[etcd-2023-debug-db-qua-lon]] |

## Concept liên quan
- [[consensus-va-consistency]]
- [[do-tin-cay-va-multi-region]]
- [[failover-va-replica]]
- [[migration-khong-downtime]]
- [[sharding-va-tach-database]]
- [[tach-compute-va-storage]]
- [[tu-dong-hoa-van-hanh]]
