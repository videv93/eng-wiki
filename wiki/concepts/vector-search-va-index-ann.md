---
type: concept
name: Vector search và index ANN
sources: [cockroach-2025-cspann-vector-index, memgraph-2026-single-store-vector-index, qdrant-2026-filtered-vector-search-acorn, elastic-2026-knn-filter-post-filtering, elastic-2026-gpu-vector-indexing-cuvs, ebay-2023-similarity-engine, uber-2026-delivery-search-platform, instacart-2022-embeddings-search]
---
# Vector search và index ANN

## Bài toán
Search ngữ nghĩa, gợi ý và RAG quy về tìm các vector (embedding vài trăm tới vài nghìn chiều) gần một vector query. Vector không có thứ tự tự nhiên, nên B-tree hay inverted index không dùng được; ở quy mô lớn phải dùng index **xấp xỉ** (ANN: HNSW, IVF, cây K-means) và chấp nhận recall dưới 100%. Khi đưa vào production, các nguồn trong wiki gặp ba bài toán lặp lại:
- **Đặt index ở đâu:** một vector DB riêng phải đồng bộ với DB chính; nhúng vào DB chính thì index giành RAM và phải khớp cơ chế bền vững, chia nhỏ, cô lập sẵn có.
- **Bộ nhớ:** vector 1.536 chiều f32 khoảng 6 KB; hàng triệu vector làm RAM thành nút thắt, nên lượng tử hoá (f16, 1 bit) cộng rerank là chuẩn.
- **Query có filter** (tenant, ngôn ngữ, quyền): filter cắt đồ thị thành đảo rời hoặc bắt dựng bitset trên mọi tài liệu; chọn lọc trước hay sau tìm vector là một quyết định của planner.

Trang này giữ phần hạ tầng của index vector. Search văn bản (inverted index, cụm Elasticsearch) ở [[ha-tang-tim-kiem]]; chất lượng embedding và ranking bằng ML nằm ngoài phạm vi.

## Diễn tiến theo thời gian
- **2022 · Instacart (người dùng):** model hai tháp cho query và sản phẩm (hơn 1 tỉ sản phẩm); embedding sản phẩm tính offline hằng ngày, index FAISS trong service ANN rebuild hằng ngày; embedding query hơn 95% lấy từ feature store, phần đuôi tính lúc request, dưới 8 ms. Retrieval bằng vector chạy **bổ sung** cho keyword và danh mục, điểm vector còn là feature xếp hạng; theo Instacart, thêm vào giỏ mỗi lượt tìm +4,1% [[instacart-2022-embeddings-search]]
- **2023 · eBay (người dùng, không phải nhà cung cấp):** Similarity Engine trên 1,7 tỉ listing: index HNSW hoặc ScaNN dựng phân tán theo shard, query node C++ nạp index mới rồi hot swap, cập nhật gần thời gian thực qua stream, control plane ngoài đường phục vụ (sập thì chạy tiếp với phân bổ cũ). Post-filter thiếu kết quả nên lọc ngay trong lúc duyệt đồ thị HNSW; filter chặt làm tìm gần vét cạn nên đặt trần 800 bước và rơi về brute-force. Theo eBay: 13 index ở production, top k=200 trong 12 ms ở p95. [[ebay-2023-similarity-engine]]
- **2025 · Cockroach Labs (nhà cung cấp):** vector index trong DB phân tán, ràng buộc là không điều phối trung tâm, không cấu trúc lớn trong RAM, ít round-trip. C-SPANN: cây K-means rộng và nông (fanout khoảng 100; 10 tỉ vector chỉ 5 tầng), mỗi partition là một dải hàng trong range nên split/rebalance như dữ liệu thường; tự tách, gộp, dời vector khi dữ liệu đổi; RaBitQ nén 94% + rerank; cột tiền tố cho **mỗi tenant một cây**. Filter `WHERE` ngoài cột tiền tố chưa dùng được index (bản 25.2). [[cockroach-2025-cspann-vector-index]]
- **2026 · Memgraph (nhà cung cấp):** vector index là một loại index trong cùng storage engine của graph DB trong bộ nhớ: chung snapshot/WAL, khôi phục cùng lượt, khoá index là con trỏ tới đỉnh, property store chỉ giữ tham chiếu nên vector chỉ có một bản; tìm vector chạy READ_UNCOMMITTED. Bản 3.8.0 giảm RAM 66% (f32) và 76% (f16) so với 3.7.2 cho 1 triệu node × 1024 chiều. [[memgraph-2026-single-store-vector-index]]
- **2026 · Qdrant (nhà cung cấp):** filter làm đồ thị HNSW rời rạc (bỏ 96% điểm thì còn dưới 1 cạnh mỗi node). Hai cách vá cộng dồn: cạnh thêm theo từng trường payload lúc dựng (dựng chậm 4,4–5,6 lần; giá trị quá phổ biến bị bỏ qua mà không báo) và ACORN-1 lúc tìm (hàng xóm của hàng xóm, latency gấp vài lần); planner đưa filter rất hẹp sang payload index. Ở cấu hình mặc định một filter AND chỉ đạt recall 39,7%. [[qdrant-2026-filtered-vector-search-acorn]]
- **2026 · Elastic (nhà cung cấp):** pre-filter phải dựng bitset trên mỗi segment, tỉ lệ với kích thước segment (filter phrase rộng: 2,3 ms → 395 ms trên segment 10M). Engine tự chọn post-filter khi độ chọn lọc ước tính ≥ 0,7: lấy dư ứng viên theo mô hình nhị thức, thử lại một lần, rồi lùi về pre-filter nếu thiếu, nên không bao giờ trả thiếu k. Nhanh hơn ở 104/120 cặp trên tập 10M, recall chênh không quá 0,01. [[elastic-2026-knn-filter-post-filtering]]
- **2026 · Elastic (nhà cung cấp):** dựng đồ thị HNSW trên GPU (NVIDIA cuVS) để CPU dành cho query: 138 triệu vector dưới 10 phút thay vì khoảng 1 giờ, p90 search khi đang index thấp hơn 6 lần, force merge từ khoảng 4 giờ còn 5 phút, recall không đổi (95%). Chi phí dựng lại index là trục riêng khi catalog hay embedding model đổi thường xuyên. [[elastic-2026-gpu-vector-indexing-cuvs]]
- **2026 · Uber:** semantic search Uber Eats trên hàng tỉ tài liệu: pre-filter boolean (hexagon, thành phố, loại) trước ANN; giảm k mỗi shard 1.200 → khoảng 200 (latency −34%, CPU −17%), int7 (latency hơn −50%, recall trên 0,95), Matryoshka 256 chiều (mất dưới 0,3%, storage gần −50%); làm mới model và index hai tuần một lần. [[uber-2026-delivery-search-platform]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Nhúng index vào DB chính | Không đồng bộ hai hệ; chung bền vững, giao dịch, HA | Giành RAM/IO với dữ liệu chính; bị ràng buộc bởi kiến trúc DB | [[memgraph-2026-single-store-vector-index]], [[cockroach-2025-cspann-vector-index]] |
| Index khớp đơn vị chia nhỏ sẵn có (range, segment) | Thừa hưởng split, rebalance, merge | Chi phí cố định mỗi đơn vị (dựng filter theo từng segment) | [[cockroach-2025-cspann-vector-index]], [[elastic-2026-knn-filter-post-filtering]] |
| Lượng tử hoá (f16, 1 bit) + rerank | RAM giảm 2–16 lần | Phải đọc lại vector đầy đủ để chấm chính xác | [[cockroach-2025-cspann-vector-index]], [[memgraph-2026-single-store-vector-index]] |
| Pre-filter (dựng bitset) | Đúng ngữ nghĩa, luôn đủ k | Chi phí tỉ lệ kích thước segment, kể cả khi filter gần như không loại gì | [[elastic-2026-knn-filter-post-filtering]] |
| Post-filter tự động có fallback | Chỉ kiểm filter trên ứng viên; không cần cache filter | Phụ thuộc ước tính độ chọn lọc; filter tương quan với vector làm tốn thêm một lượt | [[elastic-2026-knn-filter-post-filtering]] |
| Cạnh thêm lúc dựng (filterable HNSW) | Recall cao, latency thấp cho từng trường | Dựng chậm vài lần; không phủ tổ hợp AND; giá trị phổ biến bị bỏ | [[qdrant-2026-filtered-vector-search-acorn]] |
| Sửa lúc tìm (ACORN) | Phủ chỗ cạnh thêm không tới | Latency gấp nhiều lần; chững ở filter rất hẹp | [[qdrant-2026-filtered-vector-search-acorn]] |
| Index theo tenant (cột tiền tố) | Chi phí theo kích thước tenant; ranh giới an toàn | Chỉ hợp khi query luôn giới hạn theo chủ sở hữu | [[cockroach-2025-cspann-vector-index]] |

## Quy tắc rút ra
1. **Query vector có filter là một bài toán planner:** ước tính độ chọn lọc từ thống kê rẻ, chọn đường (lọc trước, lọc sau, quét payload index), và có đường lùi đúng đắn khi ước tính sai. [[elastic-2026-knn-filter-post-filtering]] [[qdrant-2026-filtered-vector-search-acorn]] Xem [[query-planner-va-hieu-nang-truy-van]].
2. **Đo recall theo từng hình dạng filter,** không bằng một con số tổng: lỗ hổng nằm ở giá trị phổ biến và tổ hợp AND. [[qdrant-2026-filtered-vector-search-acorn]]
3. **Nhúng index vào DB thì thiết kế cho nó khớp đơn vị chia nhỏ và cơ chế bền vững sẵn có,** và trả giá bằng tài nguyên chung; tối ưu bộ nhớ là điều kiện chứ không phải tối ưu sau. [[cockroach-2025-cspann-vector-index]] [[memgraph-2026-single-store-vector-index]]
4. **Khi phép so khoảng cách đã nhanh, nút thắt dời sang phần còn lại** (dựng filter, đọc vector để rerank). [[elastic-2026-knn-filter-post-filtering]] Xem mẫu 28 "đo từng phần trước khi tối ưu" trong overview.
5. **Filter chặt làm tìm xấp xỉ thoái hoá thành vét cạn:** đặt trần số bước và có đường lùi rẻ hơn (brute-force trên tập ứng viên nhỏ); đây là cùng ý "đường lùi đúng đắn" của quy tắc 1 nhưng từ phía người dùng production. [[ebay-2023-similarity-engine]]
6. **Dựng index ngoài, phát hành bằng hot swap, vá bằng luồng cập nhật gần thời gian thực;** control plane phân bổ shard đứng ngoài đường phục vụ để sập vẫn chạy được với phân bổ cũ. [[ebay-2023-similarity-engine]]

## Câu hỏi mở
- Các nguồn nhà cung cấp đều tự đo. eBay 2023 là nguồn đầu tiên từ phía người dùng production (kiến trúc, latency, số index, doanh thu) [[ebay-2023-similarity-engine]], và Instacart 2022 là nguồn thứ hai (ANN là nguồn ứng viên bổ sung cho keyword, index rebuild hằng ngày, kèm số A/B) [[instacart-2022-embeddings-search]]; cả hai vẫn chưa nêu chi phí vận hành, recall thật trên traffic hay sự cố.
- Vector DB riêng (Qdrant) so với index nhúng (Memgraph, CockroachDB, Postgres): chưa có nguồn so sánh trên cùng workload, nhất là chi phí đồng bộ khi dữ liệu đổi.
- Filter tương quan với vector (ngôn ngữ, tenant): Elastic chưa đo, Qdrant chỉ có một trường tương quan dễ.
- Liên hệ: [[ha-tang-tim-kiem]], [[nen-tang-ml]], [[query-planner-va-hieu-nang-truy-van]], [[chon-database-theo-workload]], [[hot-partition-va-thundering-herd]].
