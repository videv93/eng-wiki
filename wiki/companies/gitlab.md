---
type: "company"
name: "GitLab"
years: "2017–2021"
sources: 13
---
# GitLab

## Mạch tiến hoá
GitLab.com (~3 triệu user, 2019) dùng một replica Postgres trễ 8 giờ để khôi phục sau một lần xoá nhầm trong 90 phút [[gitlab-2019-delayed-replication]]. Cùng năm, team Delivery bỏ release tháng có feature freeze và làm continuous delivery ngay trên hạ tầng cũ, trước khi lên Kubernetes: số deploy tăng từ khoảng 7 lên 35 mỗi tháng [[gitlab-2019-hanh-trinh-cicd-kubernetes]]. Cùng năm, một lỗi SSH chập chờn hoá ra là "tyranny of the clock": job định kỳ của người dùng cùng chạy đầu phút làm sshd từ chối kết nối [[gitlab-2019-tyranny-of-the-clock]]. Cùng năm 2019, GitLab kể hai bước đưa Elasticsearch lên GitLab.com: index quá lớn (khoảng 66% dung lượng repo) nên chuyển sang index chọn lọc theo group và tự dogfood [[gitlab-2019-elasticsearch-phan-1]] [[gitlab-2019-elasticsearch-phan-2]]. Năm 2020 họ công bố khung 5 giai đoạn kiểm soát chi phí cloud, từ gán chi phí theo service tới cảnh báo chi tiêu bất thường [[gitlab-2020-toi-uu-chi-phi-ha-tang]]. Trước đó, ngày 31/1/2017, GitLab.com mất khoảng 6 giờ dữ liệu DB: kỹ sư dựng lại replica bằng tay đã xoá nhầm primary, và mọi backup đều hỏng âm thầm (pg_dump sai phiên bản, email cảnh báo bị chặn, không ai sở hữu việc kiểm tra) [[gitlab-2017-postmortem-mat-du-lieu-db]]. Năm 2020, cơ chế push mirror sang fork bảo mật được sửa để commit vá lỗi không còn nằm trong repo công khai, theo các bước chạy song song, feature flag rồi xoá đường cũ [[gitlab-2021-chan-ro-security-fix]]. Năm 2020, trang trạng thái incident được sinh tự động từ issue incident và đặt ở cloud khác để sống được khi GitLab.com sập [[gitlab-2020-status-page]]. Cũng năm 2019, một cert Consul hết hạn buộc đội hạ tầng restart gần cả fleet trong cùng một giây, bằng một mẹo sysadmin cũ thay cho công cụ rollout dần [[gitlab-2019-consul-outage]]. Queue nền Sidekiq được sắp lại sau các incident giữa 2019: developer khai báo urgency và loại tài nguyên của job để định tuyến tự động, SLA chờ và SLA chạy chia cho hai đội khác nhau [[gitlab-2020-scale-sidekiq]]. Năm 2021 một thay đổi port trong HAProxy không có tác dụng vì file state ghi đè config [[gitlab-2021-haproxy-state-file]]. Cuối 2019, GitLab lần một lỗi mất log CI tới keepalive của TCP [[gitlab-2019-tcp-keepalive]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2017 | 2. Tăng trưởng | Mất dữ liệu: xoá nhầm thư mục DB primary khi dựng lại replica; năm cơ chế dự phòng đều hỏng; khôi phục 18 giờ từ snapshot staging, mất khoảng 6 giờ dữ liệu. | [[gitlab-2017-postmortem-mat-du-lieu-db]] |
| 2019 | 3. Quy mô lớn | Delayed replica 8 giờ (archive recovery) + PITR; khôi phục label bị xoá trong 90 phút. | [[gitlab-2019-delayed-replication]] |
| 2019 | 3. Quy mô lớn | Bỏ feature freeze, CD trên hạ tầng cũ (90% release tự động), rồi mới chuyển dần sang Kubernetes. | [[gitlab-2019-hanh-trinh-cicd-kubernetes]] |
| 2019 | 2. Tăng trưởng | Lỗi SSH chập chờn do cron đầu phút vượt MaxStartups; tăng ngưỡng, rate limit HAProxy, đổi sang leastconn. | [[gitlab-2019-tyranny-of-the-clock]] |
| 2019 | 3. Quy mô lớn | Bật Elasticsearch trên GitLab.com: index tốn khoảng 66% dung lượng repo, ngõ cụt forcemerge/NGram, chuyển sang cải thiện quản trị. | [[gitlab-2019-elasticsearch-phan-1]] |
| 2019 | 3. Quy mô lớn | Index chọn lọc theo group; bật cho gitlab-org (24/6/2019) sau production readiness review; tự động backfill. | [[gitlab-2019-elasticsearch-phan-2]] |
| 2019 | 2. Tăng trưởng | Cert TLS của Consul (từ proof-of-concept, mất CA key) hết hạn: restart đồng loạt 255 server bằng lệnh at đã đẩy trước, không có lỗi cho khách. | [[gitlab-2019-consul-outage]] |
| 2019→2020 | 3. Quy mô lớn | Sidekiq: mỗi job một role, mọi thread chạy mọi job, phân loại urgency/resource trong code + queue selector; fleet 49 → 26 node (bài 6/2020). | [[gitlab-2020-scale-sidekiq]] |
| 2019 | 3. Quy mô lớn | Log CI mất vì kết nối TLS tới Docker không có keepalive. | [[gitlab-2019-tcp-keepalive]] |
| 2020 | 4. Điều chỉnh | Khung 5 giai đoạn tối ưu chi phí GCP: billing export, label theo service, lifecycle backup (−900 TB), runner tải thẳng từ GCS. | [[gitlab-2020-toi-uu-chi-phi-ha-tang]] |
| 2020 | 3. Quy mô lớn | Push mirror dùng fetch làm lộ commit vá bảo mật trong repo công khai; đổi sang ls-remote qua thí nghiệm song song và feature flag (bài 2021). | [[gitlab-2021-chan-ro-security-fix]] |
| 2020 | 3. Quy mô lớn | Status Page: issue incident → JSON tĩnh trên S3 (ngoài Google Cloud nơi GitLab.com chạy), chọn bình luận công khai. | [[gitlab-2020-status-page]] |
| 2021 | 2. Tăng trưởng | Đổi port HAProxy ở staging mà traffic vẫn đi port cũ: file state ghi đè config; tìm ra bằng opensnoop. | [[gitlab-2021-haproxy-state-file]] |

## Concept liên quan
- [[backup-va-restore]]
- [[bao-mat-ha-tang-va-secret]]
- [[chi-phi-ha-tang]]
- [[ci-va-build-quy-mo-lon]]
- [[deploy-va-release-an-toan]]
- [[dong-ho-va-thoi-gian]]
- [[event-driven-va-message-queue]]
- [[failover-va-replica]]
- [[feature-flag-va-dynamic-config]]
- [[ha-tang-tim-kiem]]
- [[hot-partition-va-thundering-herd]]
- [[job-queue-va-workflow]]
- [[load-shedding-va-backpressure]]
- [[su-co-va-postmortem]]
- [[transport-protocol]]
- [[xu-ly-su-co-va-on-call]]
