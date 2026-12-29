---
type: "company"
name: "Tinder"
years: "2019–2022"
sources: 10
---
# Tinder

## Mạch tiến hoá
Nhiều năm Tinder dùng một index Elasticsearch cho gợi ý; năm 2019 chia thành 40–100 geoshard cân theo load score trên S2 [[tinder-2019-geosharding]]. Shard được hiện thực là nhiều index trong một cluster, chốt cỡ bằng performance test, và rải ngẫu nhiên replica để bù lệch tải theo múi giờ; kết quả xử lý gấp 20 lần lượng tính toán [[tinder-2019-geosharding-kien-truc]]. Vì document dời giữa shard khi user đổi vị trí, họ đưa lệnh ghi qua Kafka theo key, đọc strong consistency và refeed từ source of truth [[tinder-2019-geosharding-consistency]]. Ở rìa hệ thống, năm 2022 hơn 500 microservice được gom sau TAG, một framework gateway chung thay cho các gateway bên thứ ba mỗi team một kiểu [[tinder-2022-api-gateway]]. Cùng năm 2019, hệ gợi ý trên Elasticsearch được tối ưu bằng plugin nạp lúc chạy rồi bằng bitmap nén cho danh sách bỏ qua [[tinder-2019-elasticsearch-plugins-phan-1]] [[tinder-2019-elasticsearch-plugins-phan-2]]. Trước Swipe Night (10/2019), một tính năng mở cho cả nước cùng lúc kèm push toàn quốc, Tinder load test tới 3 lần traffic thường và diễn tập bằng push thật [[tinder-2020-ultimate-load-test]]. Cùng giai đoạn 2019–2020, nền tảng experimentation Phoenix gồm phần gán thí nghiệm [[tinder-2019-phoenix-experimentation-phan-1]], remote config để đổi trải nghiệm không cần phát hành app [[tinder-2019-phoenix-experimentation-phan-2]] và pipeline Spark tính kết quả [[tinder-2020-phoenix-experimentation-phan-3]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 3. Quy mô lớn | Geoshard trên Elasticsearch bằng S2/Hilbert, 40–100 shard toàn cầu. | [[tinder-2019-geosharding]] |
| 2019 | 3. Quy mô lớn | Multi-index trong một cluster; performance test; rải ngẫu nhiên replica chống lệch múi giờ. | [[tinder-2019-geosharding-kien-truc]] |
| 2019 | 3. Quy mô lớn | Thứ tự ghi qua Kafka, GET + Index thay Reindex, retry có jitter, refeed. | [[tinder-2019-geosharding-consistency]] |
| 2019 | 3. Quy mô lớn | Elasticsearch plugin nạp jar lúc chạy cho hàm relevance, phát hành qua canary và dark run; latency 500 → dưới 400 ms. | [[tinder-2019-elasticsearch-plugins-phan-1]] |
| 2019 | 3. Quy mô lớn | Danh sách bỏ qua dạng RoaringBitmap thay terms query: latency giảm khoảng 80%, CPU giảm 35–50%. | [[tinder-2019-elasticsearch-plugins-phan-2]] |
| 2019 | 3. Quy mô lớn | Load test cho Swipe Night: môi trường 1/30, traffic production có kill switch, diễn tập bằng push toàn quốc (bài 1/2020). | [[tinder-2020-ultimate-load-test]] |
| 2019 | 3. Quy mô lớn | Phoenix (experimentation): assignment bằng hash có salt, experiment family, feature gating khác thí nghiệm (phần 1). | [[tinder-2019-phoenix-experimentation-phan-1]] |
| 2019 | 3. Quy mô lớn | Levers: remote config cho iOS/Android/Web, manifest kiểu + giá trị dự phòng; tách giao trải nghiệm khỏi bản phát hành app (phần 2). | [[tinder-2019-phoenix-experimentation-phan-2]] |
| 2020 | 3. Quy mô lớn | Pipeline metric thí nghiệm: hơn 80 job Spark/ngày trên EMR, Airflow, kết quả ra RDS; chỉ hiện statistical significance sau 2 tuần (phần 3). | [[tinder-2020-phoenix-experimentation-phan-3]] |
| 2022 | 3. Quy mô lớn | TAG: gateway chung trên Spring Cloud Gateway thay nhiều gateway bên thứ ba; mỗi team dựng instance bằng cấu hình. | [[tinder-2022-api-gateway]] |

## Concept liên quan
- [[api-gateway-va-bff]]
- [[chi-phi-ha-tang]]
- [[deploy-va-release-an-toan]]
- [[event-driven-va-message-queue]]
- [[geospatial]]
- [[ha-tang-tim-kiem]]
- [[hot-partition-va-thundering-herd]]
- [[kien-truc-frontend]]
- [[load-test-va-capacity]]
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
- [[pipeline-du-lieu-va-analytics]]
- [[sharding-va-tach-database]]
- [[thu-nghiem-ab-va-experimentation]]
