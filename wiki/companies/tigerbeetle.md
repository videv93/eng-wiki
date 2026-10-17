---
type: "company"
name: "TigerBeetle"
years: "2026–2026"
sources: 1
---
# TigerBeetle

## Mạch tiến hoá
TigerBeetle là database chỉ cho OLTP kiểu debit/credit. Bài 2026 (bản viết của một talk) lập luận rằng scale là khả năng sống sót, rằng sharding thua scale dọc khi có tranh chấp, và đề xuất "diagonal scaling": replicated state machine nhỏ, nóng, cộng object storage cho dữ liệu lạnh để giới hạn thời gian hồi phục [[tigerbeetle-2026-trillion-transactions]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 3. Quy mô lớn | Demo một nghìn tỷ giao dịch: RSM + LSM + object storage để MTTR có trần. | [[tigerbeetle-2026-trillion-transactions]] |

## Concept liên quan
- [[chon-database-theo-workload]]
- [[failover-va-replica]]
- [[sharding-va-tach-database]]
