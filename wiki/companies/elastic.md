---
type: "company"
name: "Elastic"
years: "2026–2026"
sources: 2
---
# Elastic

## Mạch tiến hoá
Elastic (nhà cung cấp Elasticsearch) xuất hiện trong wiki qua các bài 2026 về vector search. Năm 2026, query vector có filter được engine tự chọn lọc trước hay lọc sau theo độ chọn lọc ước tính, có thử lại và lùi về lọc trước để không bao giờ trả thiếu kết quả [[elastic-2026-knn-filter-post-filtering]]. Cũng năm 2026, việc dựng index HNSW được đẩy sang GPU để không tranh CPU với query [[elastic-2026-gpu-vector-indexing-cuvs]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 3. Quy mô lớn | (Nhà cung cấp) kNN filter tự động post-filter: ước tính độ chọn lọc, lấy dư theo mô hình nhị thức, retry, fallback; nhanh hơn 104/120 cặp trên 10M vector. | [[elastic-2026-knn-filter-post-filtering]] |
| 2026 | 3. Quy mô lớn | (Nhà cung cấp) Dựng HNSW trên GPU bằng cuVS: 138M vector dưới 10 phút, p90 search khi đang index thấp hơn 6 lần. | [[elastic-2026-gpu-vector-indexing-cuvs]] |

## Concept liên quan
- [[ha-tang-tim-kiem]]
- [[query-planner-va-hieu-nang-truy-van]]
- [[vector-search-va-index-ann]]
