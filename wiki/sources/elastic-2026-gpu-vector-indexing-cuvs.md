---
type: "source"
company: "Elastic"
year: 2026
year_note: "`datePublished` 2026-09-25 trên trang."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.elastic.co/search-labs/blog/vector-indexing-gpu-elasticsearch-cuvs"
tags: "Vector search, HNSW, GPU, NVIDIA cuVS, Index build, Force merge, Recall, Rally"
concepts: ["vector-search-va-index-ann"]
fulltext: true
---
# GPU-accelerated vector indexing in Elasticsearch with NVIDIA cuVS

**[[elastic]] · 2026 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.elastic.co/search-labs/blog/vector-indexing-gpu-elasticsearch-cuvs)

> Bài ngắn của nhà cung cấp (viết cùng NVIDIA) giới thiệu tính năng; số liệu là benchmark của chính họ trên một máy. Mọi nhận định là theo Elastic.

## Bối cảnh
- Dựng index vector trên CPU ở quy mô TB–PB có thể mất nhiều ngày (theo một nguồn Elastic dẫn), cản trở những workload phải dựng lại index thường xuyên: catalog sản phẩm làm mới mỗi đêm, đổi embedding model.
- Dựng index ăn CPU nên khi index và search chạy cùng lúc thì latency search tăng và dao động; sau khi index xong, index phân mảnh vẫn làm search chậm, và force merge trên CPU mất hàng giờ tới hàng ngày.

## Thay đổi chính
- Đẩy việc dựng đồ thị **HNSW** sang GPU bằng NVIDIA cuVS; CPU dành cho query.
- Benchmark (Rally, 138 triệu vector 1.024 chiều của MS MARCO, khoảng 4 TB tài liệu; 8 GPU RTX PRO 6000, 2 socket EPYC 9555; bật/tắt GPU trên cùng máy):

| Chỉ số | CPU | GPU |
|---|---|---|
| Dựng index 138M vector | khoảng 1 giờ | dưới 10 phút (throughput ×7) |
| p90 latency search khi đang index | mốc | thấp hơn 6 lần |
| Force merge (4 segment mỗi shard) | khoảng 4 giờ | khoảng 5 phút |
| Recall ở mục tiêu | 95% | 95% |

- Đường cong throughput–recall của index dựng bằng GPU trùng với bản CPU, nên đồ thị dựng trên GPU không làm giảm chất lượng tìm kiếm.

## Vì sao
- Theo Elastic, một cluster có thể vừa nhận dữ liệu thời gian thực vừa trả lời search latency thấp, không phải chọn giữa freshness và hiệu năng.

## Bài học cho SWE
- Với index ANN, chi phí *dựng và gộp* index là một trục vận hành riêng (tần suất dựng lại, tranh CPU với query, thời gian hồi phục sau merge), không chỉ latency query.
- Tách việc nặng ở nền sang tài nguyên khác (GPU, máy khác) là một cách cô lập tải, bên cạnh tiết lưu và ưu tiên.

## Liên quan
- [[elastic-2026-knn-filter-post-filtering]] · [[memgraph-2026-single-store-vector-index]] (ưu tiên giảm RAM) · [[cockroach-2025-cspann-vector-index]]
- [[vector-search-va-index-ann]]
