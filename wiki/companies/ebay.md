---
type: "company"
name: "eBay"
years: "2019–2020"
sources: 2
---
# eBay

## Mạch tiến hoá
Hai bài về nhất quán và độ bền ở eBay: protocol GRIT (2019) cho giao dịch ACID xuyên microservice và nhiều DB bằng OCC + log + áp bất đồng bộ [[ebay-2019-grit-giao-dich-phan-tan]]; và các phương án chạy Kafka đa region khi event phải đúng thứ tự (2020), trong đó không phương án nào miễn phí [[ebay-2020-kafka-dr]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 3. Quy mô lớn | GRIT: giao dịch phân tán xuyên microservice (OCC, commit logic, áp bất đồng bộ); hiện thực cho JanusGraph. | [[ebay-2019-grit-giao-dich-phan-tan]] |
| 2020 | 3. Quy mô lớn | Kafka đa region có thứ tự: 4 phương án (mirror, ghi toàn cục, active/passive, sắp lại theo version). | [[ebay-2020-kafka-dr]] |

## Concept liên quan
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[giao-dich-phan-tan]]
- [[realtime-va-fan-out]]
