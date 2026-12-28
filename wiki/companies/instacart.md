---
type: "company"
name: "Instacart"
years: "2018–2023"
sources: 5
---
# Instacart

## Mạch tiến hoá
Năm 2020, để bật mã hoá at-rest cho RDS Postgres vài TB mà không downtime nhiều giờ, Instacart dựng replica logic từ snapshot (đẩy vị trí replication khớp LSN của snapshot) thay vì copy toàn bộ; cách này về sau dùng cho nâng cấp, đổi schema lớn và tạo shard logic [[instacart-2020-logical-replica-tu-snapshot]]. Năm 2023, sau đại dịch, Instacart làm lại hệ dự đoán còn hàng: chấm điểm theo độ nóng thay vì đồng loạt [[instacart-2023-item-availability-ml]], và đưa điểm vào DB phục vụ bằng full sync cộng làm mới theo lượt search [[instacart-2023-item-availability-kien-truc]]. Năm 2022, search thêm nguồn ứng viên bằng embedding (model hai tháp, index ANN rebuild hằng ngày) cạnh retrieval theo từ khoá và danh mục [[instacart-2022-embeddings-search]]. Trước kiến trúc 2023, thế hệ đầu (12/2018) chấm 200 triệu món mỗi giờ bằng một job batch mà bottleneck là pipeline chấm điểm [[instacart-2018-du-doan-availability]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2018 | 2. Tăng trưởng | Thế hệ đầu dự đoán còn hàng: 200 triệu món mỗi 60 phút, XGBoost, tối ưu pipeline chấm điểm (bài 12/2018). | [[instacart-2018-du-doan-availability]] |
| 2020 | 3. Quy mô lớn | Replica logic từ snapshot RDS: không copy lại, hơn hai chục lần dùng (mã hoá, nâng cấp, shard logic). | [[instacart-2020-logical-replica-tu-snapshot]] |
| 2022 | 3. Quy mô lớn | Embedding-based retrieval: model hai tháp, FAISS/ANN rebuild hằng ngày, embedding query lấy từ feature store; bổ sung cho keyword và danh mục. | [[instacart-2022-embeddings-search]] |
| 2023 | 4. Điều chỉnh | Dự đoán còn hàng: từ batch chấm mọi item mỗi 2–4 giờ sang lịch phân tầng theo độ nóng và real-time; chi phí tính toán giảm khoảng 80%. | [[instacart-2023-item-availability-ml]] |
| 2023 | 4. Điều chỉnh | Phục vụ điểm còn hàng: full sync từ Snowflake + lazy refresh khi item hiện trong search (giảm 2/3 tải ingest); mỗi model một cột để thử song song. | [[instacart-2023-item-availability-kien-truc]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[ha-tang-tim-kiem]]
- [[migration-khong-downtime]]
- [[nen-tang-ml]]
- [[order-inventory-va-reservation]]
- [[pipeline-du-lieu-va-analytics]]
- [[vector-search-va-index-ann]]
