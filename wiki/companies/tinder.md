---
type: "company"
name: "Tinder"
years: "2019–2022"
sources: 4
---
# Tinder

## Mạch tiến hoá
Nhiều năm Tinder dùng một index Elasticsearch cho gợi ý; năm 2019 chia thành 40–100 geoshard cân theo load score trên S2 [[tinder-2019-geosharding]]. Shard được hiện thực là nhiều index trong một cluster, chốt cỡ bằng performance test, và rải ngẫu nhiên replica để bù lệch tải theo múi giờ; kết quả xử lý gấp 20 lần lượng tính toán [[tinder-2019-geosharding-kien-truc]]. Vì document dời giữa shard khi user đổi vị trí, họ đưa lệnh ghi qua Kafka theo key, đọc nhất quán mạnh và refeed từ nguồn sự thật [[tinder-2019-geosharding-consistency]]. Ở rìa hệ thống, năm 2022 hơn 500 microservice được gom sau TAG, một framework gateway chung thay cho các gateway bên thứ ba mỗi team một kiểu [[tinder-2022-api-gateway]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 3. Quy mô lớn | Geoshard trên Elasticsearch bằng S2/Hilbert, 40–100 shard toàn cầu. | [[tinder-2019-geosharding]] |
| 2019 | 3. Quy mô lớn | Multi-index trong một cluster; performance test; rải ngẫu nhiên replica chống lệch múi giờ. | [[tinder-2019-geosharding-kien-truc]] |
| 2019 | 3. Quy mô lớn | Thứ tự ghi qua Kafka, GET + Index thay Reindex, retry có jitter, refeed. | [[tinder-2019-geosharding-consistency]] |
| 2022 | 3. Quy mô lớn | TAG: gateway chung trên Spring Cloud Gateway thay nhiều gateway bên thứ ba; mỗi team dựng instance bằng cấu hình. | [[tinder-2022-api-gateway]] |

## Concept liên quan
- [[event-driven-va-message-queue]]
- [[hot-partition-va-thundering-herd]]
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
- [[sharding-va-tach-database]]
