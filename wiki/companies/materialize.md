---
type: "company"
name: "Materialize"
years: "2026–2026"
sources: 1
---
# Materialize

## Mạch tiến hoá
Nhà cung cấp database streaming. Nguồn duy nhất trong wiki (2026) kể một metastable failure do isolation SERIALIZABLE của PostgreSQL, và cách thay nó bằng một bất biến có chứng minh [[materialize-2026-log-linearizable-read-committed]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 4. Điều chỉnh | Kho metadata trên PostgreSQL chuyển từ SERIALIZABLE sang READ COMMITTED mà vẫn linearizable. | [[materialize-2026-log-linearizable-read-committed]] |

## Concept liên quan
- [[consensus-va-consistency]]
- [[giao-dich-phan-tan]]
- [[migration-khong-downtime]]
