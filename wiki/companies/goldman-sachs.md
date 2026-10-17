---
type: "company"
name: "Goldman Sachs"
years: "2021–2021"
sources: 1
---
# Goldman Sachs

## Mạch tiến hoá
Mảng Transaction Banking phải chứng minh với cơ quan quản lý rằng hệ thống chạy tiếp khi mất region. Với RDS Oracle và Aurora PostgreSQL, họ chọn ứng dụng active/passive, replication bất đồng bộ và tự xây công cụ failover không phụ thuộc region chính hay IaC, kèm đồng bộ secret giữa region [[goldmansachs-2021-multi-region-rds-aurora]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2021 | 3. Quy mô lớn | Failover đa region cho RDS/Aurora: Lambda điều phối, CNAME theo region, mô hình black/red, đồng bộ secret. | [[goldmansachs-2021-multi-region-rds-aurora]] |

## Concept liên quan
- [[do-tin-cay-va-multi-region]]
