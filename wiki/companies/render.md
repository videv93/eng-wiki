---
type: "company"
name: "Render"
years: "2024–2026"
sources: 7
---
# Render

## Mạch tiến hoá
Nền tảng PaaS sống sót incident AWS us-east-1 (10/2025) nhờ các quyết định nhiều năm: chỉ dùng dịch vụ AWS nền tảng, tự chạy Kubernetes với control plane ngoài us-east-1, và né us-east-1 cho hạ tầng lõi [[render-2025-song-sot-su-co-aws]]. Năm 2024 Render thêm HA cho Postgres managed: standby bất đồng bộ trên phần cứng tách biệt, failover tự động dưới một phút [[render-2024-ha-postgresql]]. Hai bài về hệ nội bộ: gỡ một query chậm bằng thống kê mở rộng của Postgres (2024) [[render-2024-postgres-stats]], và pipeline dữ liệu chờ tín hiệu thật thay vì chạy lại theo giờ (2026) [[render-2026-workflows-data-pipeline]]. Phần đầu của câu chuyện đó (2024) kể cách tìm ra query: một query ad-hoc từ `psql` giữ lock làm migration của mọi lần deploy chồng lên nhau [[render-2024-postgres-query-don-gian]]. Tháng 7/2026, một bài khái niệm trình bày ứng dụng agent như hệ phân tán: tách run khỏi request, idempotency và saga, workflow engine deterministic [[render-2026-ha-tang-ung-dung-agent]]. Năm 2024, một thay đổi ở control plane restart mọi workload và kéo theo việc siết quyền, tháo gắn đĩa theo batch [[render-2024-su-co-restart-toan-bo]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2024 | 2. Tăng trưởng | HA cho Postgres managed: standby bất đồng bộ, failover tự động sau 30 giây. | [[render-2024-ha-postgresql]] |
| 2024 | 2. Tăng trưởng | DB nội bộ: query join theo trường JSON chạy hàng giờ vì thiếu thống kê trên biểu thức; CREATE STATISTICS đưa về dưới 1 ms. | [[render-2024-postgres-stats]] |
| 2024 | 2. Tăng trưởng | Phần 1 câu chuyện query chậm: deploy staging tắc vì migration chờ lock sau một query ad-hoc chạy 4 giờ; tìm bằng pg_stat_activity, pg_blocking_pids. | [[render-2024-postgres-query-don-gian]] |
| 2024 | 3. Quy mô lớn | Một thay đổi restart mọi workload; service có đĩa mất tới gần bốn giờ vì rate limit tháo gắn đĩa. | [[render-2024-su-co-restart-toan-bo]] |
| 2025 | 3. Quy mô lớn | Incident AWS us-east-1: workload chạy tiếp; giữ min ASG, ưu tiên khách trả phí; thiếu kênh liên lạc dự phòng. | [[render-2025-song-sot-su-co-aws]] |
| 2026 | 1. Khởi đầu | Pipeline dữ liệu nội bộ (team 2 người): sentinel thay đoán giờ, chia model dbt theo phụ thuộc, ba chế độ chạy; ước tiết kiệm 100 nghìn USD/năm. | [[render-2026-workflows-data-pipeline]] |
| 2026 | 3. Quy mô lớn | Bài khái niệm: ứng dụng agent cần queue, idempotency, saga, workflow engine deterministic; giới thiệu Render Workflows. | [[render-2026-ha-tang-ung-dung-agent]] |

## Concept liên quan
- [[cell-based-va-blast-radius]]
- [[chi-phi-ha-tang]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[failover-va-replica]]
- [[giao-dich-phan-tan]]
- [[pipeline-du-lieu-va-analytics]]
- [[query-planner-va-hieu-nang-truy-van]]
- [[su-co-va-postmortem]]
