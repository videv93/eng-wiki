---
type: "company"
name: "GitLab"
years: "2019–2019"
sources: 2
---
# GitLab

## Mạch tiến hoá
GitLab.com (~3 triệu user, 2019) dùng một replica Postgres trễ 8 giờ để khôi phục sau một lần xoá nhầm trong 90 phút [[gitlab-2019-delayed-replication]]. Cùng năm, team Delivery bỏ release tháng có feature freeze và làm continuous delivery ngay trên hạ tầng cũ, trước khi lên Kubernetes: số deploy tăng từ khoảng 7 lên 35 mỗi tháng [[gitlab-2019-hanh-trinh-cicd-kubernetes]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 3. Quy mô lớn | Delayed replica 8 giờ (archive recovery) + PITR; khôi phục label bị xoá trong 90 phút. | [[gitlab-2019-delayed-replication]] |
| 2019 | 3. Quy mô lớn | Bỏ feature freeze, CD trên hạ tầng cũ (90% release tự động), rồi mới chuyển dần sang Kubernetes. | [[gitlab-2019-hanh-trinh-cicd-kubernetes]] |

## Concept liên quan
- [[deploy-va-release-an-toan]]
- [[failover-va-replica]]
- [[su-co-va-postmortem]]
