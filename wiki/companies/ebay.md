---
type: "company"
name: "eBay"
years: "2019–2026"
sources: 4
---
# eBay

## Mạch tiến hoá
Hai bài về nhất quán và độ bền ở eBay: protocol GRIT (2019) cho giao dịch ACID xuyên microservice và nhiều DB bằng OCC + log + áp bất đồng bộ [[ebay-2019-grit-giao-dich-phan-tan]]; và các phương án chạy Kafka đa region khi event phải đúng thứ tự (2020), trong đó không phương án nào miễn phí [[ebay-2020-kafka-dr]]. Năm 2026, team Monetization dựng Minerva để giám sát hệ tính phí theo chỉ số kinh doanh mà không thêm độ trễ hay rủi ro vào đường thu tiền [[ebay-2026-minerva-observability]]. Ở mảng công cụ, năm 2022 eBay kể cách release hàng nghìn thư viện theo DAG phụ thuộc, với worker tự kéo việc thay vì bị đẩy job [[ebay-2022-library-releases]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 3. Quy mô lớn | GRIT: giao dịch phân tán xuyên microservice (OCC, commit logic, áp bất đồng bộ); hiện thực cho JanusGraph. | [[ebay-2019-grit-giao-dich-phan-tan]] |
| 2020 | 3. Quy mô lớn | Kafka đa region có thứ tự: 4 phương án (mirror, ghi toàn cục, active/passive, sắp lại theo version). | [[ebay-2020-kafka-dr]] |
| 2022 | 3. Quy mô lớn | Release hơn 3.000 thư viện sau khi bỏ Ant: DAG phụ thuộc + hàng đợi ưu tiên; Jenkins đổi từ push (2–3 ngày) sang pull (khoảng 2 giờ). | [[ebay-2022-library-releases]] |
| 2026 | 3. Quy mô lớn | Minerva: giám sát hệ tính phí theo chỉ số kinh doanh; hàng đợi cục bộ có giới hạn, enrich bất đồng bộ, ClickHouse, alert theo phân đoạn. | [[ebay-2026-minerva-observability]] |

## Concept liên quan
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[giao-dich-phan-tan]]
- [[load-shedding-va-backpressure]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[realtime-va-fan-out]]
