---
type: "company"
name: "LINE (LY Corp)"
years: "2026–2026"
sources: 3
---
# LINE (LY Corp)

## Mạch tiến hoá
Năm 2026 LY Corp thêm mã hoá đầu-cuối giữa producer và consumer cho một topic Kafka tới 1 triệu message/giây: mã hoá từng record qua interceptor, KEK dùng chung để header không phình, consumer hiểu cả hai định dạng deploy trước rồi producer bật dần 1% → 100% [[line-2026-e2ee-kafka]]. Sau sáp nhập, LY Corp gộp hai private cloud thành Flava; DBaaS mới dựng theo operator pattern và coi migration là sản phẩm tự phục vụ [[line-2026-flava-dbaas]]. Phía dữ liệu, hai HDFS tổng hơn một exabyte được nối bằng DistCP trước khi nghĩ tới việc gộp [[line-2026-noi-hai-hdfs]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 3. Quy mô lớn | E2EE cho Kafka: DEK/KEK, plaintext fallback, rollout theo tỉ lệ trong hai tuần, key rotation chồng lấn; CPU tăng dưới khoảng 1%. | [[line-2026-e2ee-kafka]] |
| 2026 | 4. Điều chỉnh | Flava DBaaS: operator trên Kubernetes, infra operator tách IaaS, công cụ migrate tự phục vụ. | [[line-2026-flava-dbaas]] |
| 2026 | 4. Điều chỉnh | Nối HDFS của LINE và Yahoo Japan bằng DistCP, chưa gộp thành một. | [[line-2026-noi-hai-hdfs]] |

## Concept liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[event-driven-va-message-queue]]
- [[migration-khong-downtime]]
- [[nen-tang-noi-bo-cho-service]]
- [[object-storage-va-file-system]]
- [[pipeline-du-lieu-va-analytics]]
- [[tu-dong-hoa-van-hanh]]
