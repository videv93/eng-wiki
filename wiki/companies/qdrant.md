---
type: "company"
name: "Qdrant"
years: "2025–2026"
sources: 2
---
# Qdrant

## Mạch tiến hoá
Nguồn duy nhất của Qdrant (vector DB) trong wiki: năm 2026 họ đo hai cách giữ đồ thị HNSW dùng được khi có filter (cạnh thêm lúc dựng index và ACORN lúc tìm) cùng planner chọn đường theo độ chọn lọc, và chỉ ra chỗ cạnh thêm không phủ (giá trị quá phổ biến, tổ hợp AND) [[qdrant-2026-filtered-vector-search-acorn]]. Năm 2025, Qdrant thay RocksDB bằng engine tự viết Gridstore [[qdrant-2025-gridstore]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2025 | 3. Quy mô lớn | Gridstore thay RocksDB cho payload và sparse vector; nạp dữ liệu nhanh gấp đôi theo benchmark của họ. | [[qdrant-2025-gridstore]] |
| 2026 | 3. Quy mô lớn | (Nhà cung cấp) Filterable HNSW + ACORN-1 + planner: benchmark recall/latency theo hình dạng filter; một filter AND chỉ 39,7% recall ở cấu hình mặc định. | [[qdrant-2026-filtered-vector-search-acorn]] |

## Concept liên quan
- [[ha-tang-tim-kiem]]
- [[kiem-thu-do-tin-cay]]
- [[query-planner-va-hieu-nang-truy-van]]
- [[storage-engine]]
- [[vector-search-va-index-ann]]
