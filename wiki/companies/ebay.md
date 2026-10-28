---
type: "company"
name: "eBay"
years: "2019–2026"
sources: 7
---
# eBay

## Mạch tiến hoá
Hai bài về nhất quán và độ bền ở eBay: protocol GRIT (2019) cho giao dịch ACID xuyên microservice và nhiều DB bằng OCC + log + áp bất đồng bộ [[ebay-2019-grit-giao-dich-phan-tan]]; và các phương án chạy Kafka đa region khi event phải đúng thứ tự (2020), trong đó không phương án nào miễn phí [[ebay-2020-kafka-dr]]. Năm 2026, team Monetization dựng Minerva để giám sát hệ tính phí theo chỉ số kinh doanh mà không thêm latency hay rủi ro vào đường thu tiền [[ebay-2026-minerva-observability]]. Ở mảng công cụ, năm 2022 eBay kể cách release hàng nghìn thư viện theo DAG phụ thuộc, với worker tự kéo việc thay vì bị đẩy job [[ebay-2022-library-releases]]. Ở tầng vận hành và tốc độ, CAL gom khoảng 2,5 PB log mỗi ngày với yêu cầu đọc kịp để client không bỏ dữ liệu [[ebay-2019-cal-logging-tap-trung]], và trang item được prefetch vào cache ngay khi user còn ở trang tìm kiếm [[ebay-2020-prefetch-cache-item]]. Năm 2023, một engine vector similarity tìm listing giống nhau trên toàn bộ 1,7 tỉ listing, lọc thuộc tính ngay trong lúc duyệt đồ thị HNSW [[ebay-2023-similarity-engine]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 3. Quy mô lớn | GRIT: distributed transaction xuyên microservice (OCC, commit logic, áp bất đồng bộ); hiện thực cho JanusGraph. | [[ebay-2019-grit-giao-dich-phan-tan]] |
| 2019 | 3. Quy mô lớn | CAL Ingress gom khoảng 2,5 PB log/ngày qua 1 triệu kết nối: tách đọc/xử lý (Netty), off-heap, nén theo lô, ghi lười qua ring buffer. | [[ebay-2019-cal-logging-tap-trung]] |
| 2020 | 3. Quy mô lớn | Kafka đa region có thứ tự: 4 phương án (mirror, ghi toàn cục, active/passive, sắp lại theo version). | [[ebay-2020-kafka-dr]] |
| 2020 | 3. Quy mô lớn | Prefetch trang item từ kết quả tìm kiếm vào memcached (fail-open, TTL vài phút): phủ 70% traffic, nhanh hơn khoảng 400 ms. | [[ebay-2020-prefetch-cache-item]] |
| 2022 | 3. Quy mô lớn | Release hơn 3.000 thư viện sau khi bỏ Ant: DAG phụ thuộc + priority queue; Jenkins đổi từ push (2–3 ngày) sang pull (khoảng 2 giờ). | [[ebay-2022-library-releases]] |
| 2023 | 3. Quy mô lớn | Similarity Engine: ANN (HNSW/ScaNN) trên 1,7 tỉ listing, shard + hot swap + cập nhật gần thời gian thực, filter trong đồ thị có trần bước; p95 12 ms. | [[ebay-2023-similarity-engine]] |
| 2026 | 3. Quy mô lớn | Minerva: giám sát hệ tính phí theo chỉ số kinh doanh; queue cục bộ có giới hạn, enrich bất đồng bộ, ClickHouse, alert theo phân đoạn. | [[ebay-2026-minerva-observability]] |

## Concept liên quan
- [[batching-va-round-trip]]
- [[cache-va-invalidation]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[giao-dich-phan-tan]]
- [[ha-tang-tim-kiem]]
- [[load-shedding-va-backpressure]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[quan-ly-fleet-va-migrate-code]]
- [[realtime-va-fan-out]]
- [[vector-search-va-index-ann]]
