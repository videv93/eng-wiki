---
type: "company"
name: "GitLab"
years: "2019–2019"
sources: 3
---
# GitLab

## Mạch tiến hoá
GitLab.com (~3 triệu user, 2019) dùng một replica Postgres trễ 8 giờ để khôi phục sau một lần xoá nhầm trong 90 phút [[gitlab-2019-delayed-replication]]. Cùng năm, team Delivery bỏ release tháng có feature freeze và làm continuous delivery ngay trên hạ tầng cũ, trước khi lên Kubernetes: số deploy tăng từ khoảng 7 lên 35 mỗi tháng [[gitlab-2019-hanh-trinh-cicd-kubernetes]]. Cùng năm, một lỗi SSH chập chờn hoá ra là "tyranny of the clock": job định kỳ của người dùng cùng chạy đầu phút làm sshd từ chối kết nối [[gitlab-2019-tyranny-of-the-clock]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 3. Quy mô lớn | Delayed replica 8 giờ (archive recovery) + PITR; khôi phục label bị xoá trong 90 phút. | [[gitlab-2019-delayed-replication]] |
| 2019 | 3. Quy mô lớn | Bỏ feature freeze, CD trên hạ tầng cũ (90% release tự động), rồi mới chuyển dần sang Kubernetes. | [[gitlab-2019-hanh-trinh-cicd-kubernetes]] |
| 2019 | 2. Tăng trưởng | Lỗi SSH chập chờn do cron đầu phút vượt MaxStartups; tăng ngưỡng, rate limit HAProxy, đổi sang leastconn. | [[gitlab-2019-tyranny-of-the-clock]] |

## Concept liên quan
- [[deploy-va-release-an-toan]]
- [[failover-va-replica]]
- [[hot-partition-va-thundering-herd]]
- [[load-shedding-va-backpressure]]
- [[su-co-va-postmortem]]
