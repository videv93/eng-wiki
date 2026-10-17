---
type: "company"
name: "Instacart"
years: "2020–2020"
sources: 1
---
# Instacart

## Mạch tiến hoá
Năm 2020, để bật mã hoá at-rest cho RDS Postgres vài TB mà không downtime nhiều giờ, Instacart dựng replica logic từ snapshot (đẩy vị trí replication khớp LSN của snapshot) thay vì copy toàn bộ; cách này về sau dùng cho nâng cấp, đổi schema lớn và tạo shard logic [[instacart-2020-logical-replica-tu-snapshot]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020 | 3. Quy mô lớn | Replica logic từ snapshot RDS: không copy lại, hơn hai chục lần dùng (mã hoá, nâng cấp, shard logic). | [[instacart-2020-logical-replica-tu-snapshot]] |

## Concept liên quan
- [[migration-khong-downtime]]
