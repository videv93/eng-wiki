---
type: "company"
name: "Goldman Sachs"
years: "2021–2023"
sources: 3
---
# Goldman Sachs

## Mạch tiến hoá
Mảng Transaction Banking phải chứng minh với cơ quan quản lý rằng hệ thống chạy tiếp khi mất region. Với RDS Oracle và Aurora PostgreSQL, họ chọn ứng dụng active/passive, replication bất đồng bộ và tự xây công cụ failover không phụ thuộc region chính hay IaC, kèm đồng bộ secret giữa region [[goldmansachs-2021-multi-region-rds-aurora]]. Ở nền tảng giao dịch 30 năm tuổi SecDb, họ chuyển giám sát từ TSDB và email batch sang Prometheus theo từng bước, bắt đầu bằng probe không đụng vào DB [[goldmansachs-2023-secdb-observability]]. Năm 2022, resilience test của một ứng dụng trên AWS được đưa vào pipeline CI/CD kèm game day, tìm ra health check quá thưa và runbook lỗi thời [[goldmansachs-2022-chaos-testing-aws]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020 | 4. Điều chỉnh | SecDb (hơn 10.000 DB trong RAM): TSDB + email → Prometheus/Alertmanager qua probe ngoài, metric server trong DB, Prometheus khu vực (khoảng 2020–2023). | [[goldmansachs-2023-secdb-observability]] |
| 2021 | 3. Quy mô lớn | Failover đa region cho RDS/Aurora: Lambda điều phối, CNAME theo region, mô hình black/red, đồng bộ secret. | [[goldmansachs-2021-multi-region-rds-aurora]] |
| 2022 | 3. Quy mô lớn | Chaos trong pipeline GitLab (ChaosToolkit, k6) cho ứng dụng 7 microservice trên AWS; game day không báo trước. | [[goldmansachs-2022-chaos-testing-aws]] |

## Concept liên quan
- [[do-tin-cay-va-multi-region]]
- [[kiem-thu-do-tin-cay]]
- [[observability-va-monitoring]]
- [[xu-ly-su-co-va-on-call]]
