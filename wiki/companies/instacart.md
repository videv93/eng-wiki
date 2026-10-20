---
type: "company"
name: "Instacart"
years: "2020–2023"
sources: 3
---
# Instacart

## Mạch tiến hoá
Năm 2020, để bật mã hoá at-rest cho RDS Postgres vài TB mà không downtime nhiều giờ, Instacart dựng replica logic từ snapshot (đẩy vị trí replication khớp LSN của snapshot) thay vì copy toàn bộ; cách này về sau dùng cho nâng cấp, đổi schema lớn và tạo shard logic [[instacart-2020-logical-replica-tu-snapshot]]. Năm 2023, sau đại dịch, Instacart làm lại hệ dự đoán còn hàng: chấm điểm theo độ nóng thay vì đồng loạt [[instacart-2023-item-availability-ml]], và đưa điểm vào DB phục vụ bằng full sync cộng làm mới theo lượt search [[instacart-2023-item-availability-kien-truc]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020 | 3. Quy mô lớn | Replica logic từ snapshot RDS: không copy lại, hơn hai chục lần dùng (mã hoá, nâng cấp, shard logic). | [[instacart-2020-logical-replica-tu-snapshot]] |
| 2023 | 4. Điều chỉnh | Dự đoán còn hàng: từ batch chấm mọi item mỗi 2–4 giờ sang lịch phân tầng theo độ nóng và real-time; chi phí tính toán giảm khoảng 80%. | [[instacart-2023-item-availability-ml]] |
| 2023 | 4. Điều chỉnh | Phục vụ điểm còn hàng: full sync từ Snowflake + lazy refresh khi item hiện trong search (giảm 2/3 tải ingest); mỗi model một cột để thử song song. | [[instacart-2023-item-availability-kien-truc]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[migration-khong-downtime]]
- [[nen-tang-ml]]
- [[pipeline-du-lieu-va-analytics]]
