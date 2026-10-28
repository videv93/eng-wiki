---
type: "source"
company: "Instacart"
year: 2022
year_note: "Ngày 2022-09-14 theo datePublished trong bản Wayback 2023-03-08 (tech.instacart.com là Medium custom domain; fetch thường thất bại, toàn văn lấy từ snapshot đó). Sheet để trống năm."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://tech.instacart.com/how-instacart-uses-embeddings-to-improve-search-relevance-e569839c3c36"
tags: "Embedding-based retrieval, two-tower, bi-encoder, Sentence Transformers, FAISS, ANN, feature store, precompute embedding, Griffin, hybrid retrieval, semantic dedup"
concepts: ["vector-search-va-index-ann", "ha-tang-tim-kiem"]
fulltext: true
---
# How Instacart Uses Embeddings to Improve Search Relevance

**[[instacart]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://tech.instacart.com/how-instacart-uses-embeddings-to-improve-search-relevance-e569839c3c36)

> Bài đi kèm paper SIGIR eCom 2022. Phần huấn luyện model (in-batch negative, cascade training, multi-task) chỉ tóm tắt ngắn; wiki giữ phần phục vụ và vị trí của retrieval bằng vector trong hệ search.

## Bối cảnh
- 2022: catalog hơn 1 tỉ sản phẩm từ hơn 900 nhà bán lẻ. Query lệch mạnh: dưới 1.000 query phổ biến chiếm hơn 50% traffic, còn lại là long tail từ rất cụ thể tới rất rộng. Với query phổ biến hoặc cụ thể có thể dựa vào tương tác cũ và khớp danh mục/thương hiệu/từ khoá; long tail thì không.

## Thay đổi chính
- **ITEMS**: model hai tháp (bi-encoder, Sentence Transformers) chiếu query và sản phẩm vào cùng không gian vector. Hai tháp độc lập nên **embedding sản phẩm không phụ thuộc query** và tính trước được. Huấn luyện từ log tìm kiếm (thêm vào giỏ sau khi tìm), lọc nhiễu "mua kèm" bằng ngưỡng tần suất, thêm query tổng hợp cho sản phẩm chưa có lượt mua.
- **Phục vụ** qua nền tảng MLOps Griffin: job chấm điểm **offline hằng ngày** tính embedding cho query và sản phẩm mới; embedding sản phẩm được đánh index bằng **FAISS** trong một service **ANN**, index cập nhật hằng ngày. Embedding query theo kiểu lai: hơn 95% query lấy sẵn từ **feature store**, phần còn lại (chưa có trong cache) tính ngay lúc request; phủ 100% query với latency dưới 8 ms.
- **Embedding-based retrieval (EBR)** chạy **bổ sung** cho retrieval theo từ khoá và theo danh mục, mạnh nhất với query dài hoặc mơ hồ; điểm embedding còn là một feature trong hàm xếp hạng (cân relevance, độ phổ biến, sở thích cá nhân).
- Dùng lại cùng embedding để **khử trùng lặp ngữ nghĩa** trong autocomplete ("fresh bananas" và "bananas fresh").
- Theo Instacart, A/B test: MRR của sản phẩm mua đầu tiên +1,2%, số lần thêm vào giỏ mỗi lượt tìm +4,1%, GMV tăng đáng kể.

## Vì sao
- Kiến trúc hai tháp cho phép tính trước gần như mọi thứ (sản phẩm offline, query phổ biến trong cache), chỉ phần đuôi phải tính lúc request, nên ANN thêm vào hệ search mà latency gần như không đổi.

## Bài học cho SWE
- Vector search ở đây là **một nguồn ứng viên thêm vào** cạnh keyword và danh mục, không thay thế; điểm vector còn đi vào ranking như một feature.
- Phân phối query lệch biến bài toán latency thành bài toán cache: tính trước cho đầu phân phối, tính lúc chạy cho đuôi.
- Index rebuild hằng ngày đủ khi catalog đổi theo ngày; bài không nói cách xử lý sản phẩm mới trong ngày.

## Liên quan
- [[vector-search-va-index-ann]] · [[ha-tang-tim-kiem]]
- Cùng công ty: [[instacart-2023-item-availability-ml]] · [[instacart-2023-item-availability-kien-truc]]
- Cùng bài toán: [[ebay-2023-similarity-engine]] (ANN production phía người dùng) · [[uber-2026-uber-eats-search-pipeline]] · [[grab-2022-search-revamp]]
