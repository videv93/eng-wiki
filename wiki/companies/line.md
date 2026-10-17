---
type: "company"
name: "LINE (LY Corp)"
years: "2026–2026"
sources: 1
---
# LINE (LY Corp)

## Mạch tiến hoá
Năm 2026 LY Corp thêm mã hoá đầu-cuối giữa producer và consumer cho một topic Kafka tới 1 triệu message/giây: mã hoá từng record qua interceptor, KEK dùng chung để header không phình, consumer hiểu cả hai định dạng deploy trước rồi producer bật dần 1% → 100% [[line-2026-e2ee-kafka]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 3. Quy mô lớn | E2EE cho Kafka: DEK/KEK, plaintext fallback, rollout theo tỉ lệ trong hai tuần, xoay khoá chồng lấn; CPU tăng dưới khoảng 1%. | [[line-2026-e2ee-kafka]] |

## Concept liên quan
- [[event-driven-va-message-queue]]
- [[migration-khong-downtime]]
