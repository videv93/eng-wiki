---
type: "company"
name: "TigerBeetle"
years: "2024–2026"
sources: 3
---
# TigerBeetle

## Mạch tiến hoá
TigerBeetle là database chỉ cho OLTP kiểu debit/credit. Bài 2026 (bản viết của một talk) lập luận rằng scale là khả năng sống sót, rằng sharding thua scale dọc khi có tranh chấp, và đề xuất "diagonal scaling": replicated state machine nhỏ, nóng, cộng object storage cho cold data để giới hạn thời gian hồi phục [[tigerbeetle-2026-trillion-transactions]]. Bài 2024 kể lý do ra đời: theo nhà sáng lập, row lock giữ qua network round-trip và vài tài khoản nội bộ nóng làm database đa dụng không scale được ghi sổ kép, nên TigerBeetle gom tới 8000 giao dịch vào một request và bỏ row lock [[tigerbeetle-2024-transaction-processing]]. Năm 2026 họ mô tả cách kiểm chứng từ trong ra bằng simulator chạy code thật, bổ sung cho Jepsen [[tigerbeetle-2026-protocol-aware-dst]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2024 | 2. Tăng trưởng | (Nhà cung cấp) Lý do ra đời: payments switch tốn 10–20 câu SQL mỗi giao dịch trong khi giữ row lock; debit/credit là primitive, 8000 giao dịch/request. | [[tigerbeetle-2024-transaction-processing]] |
| 2026 | 3. Quy mô lớn | Demo một nghìn tỷ giao dịch: RSM + LSM + object storage để MTTR có trần. | [[tigerbeetle-2026-trillion-transactions]] |
| 2026 | 3. Quy mô lớn | Deterministic simulation có hiểu giao thức: kiểm bất biến an toàn và liveness của từng replica, ngoài Jepsen. | [[tigerbeetle-2026-protocol-aware-dst]] |

## Concept liên quan
- [[batching-va-round-trip]]
- [[chon-database-theo-workload]]
- [[failover-va-replica]]
- [[hot-partition-va-thundering-herd]]
- [[kiem-thu-do-tin-cay]]
- [[ledger-va-doi-soat-tien]]
- [[sharding-va-tach-database]]
