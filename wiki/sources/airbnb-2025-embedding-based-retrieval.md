---
type: "source"
company: "Airbnb"
year: 2025
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://airbnb.tech/ai-ml/embedding-based-retrieval-for-airbnb-search/"
tags: "Embedding, Two-tower, IVF, HNSW, Search"
concepts: ["vector-search-va-index-ann", "ha-tang-tim-kiem"]
fulltext: true
---
# Airbnb chọn IVF thay HNSW vì giá phòng đổi liên tục và hầu hết query có filter (Airbnb, 2025)

**[[airbnb]] · 2025 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://airbnb.tech/ai-ml/embedding-based-retrieval-for-airbnb-search/)

> Nhận định là theo Airbnb, 2025.

## Bối cảnh
Tìm cả vùng California hay ngày linh hoạt trả về quá nhiều nhà cho model xếp hạng nặng. Airbnb thêm bước retrieval bằng embedding để thu hẹp trước.

## Model
- **Hai tháp:** tháp nhà ở tính offline mỗi ngày, tháp query tính lúc có request.
- **Dữ liệu train theo chuyến đi:** gom mọi lượt tìm của một người trước khi đặt. Nhà đã đặt là mẫu dương, nhà đã thấy mà không đặt là mẫu âm. Lấy mẫu âm ngẫu nhiên thì bài toán quá dễ và model kém.

## Vì sao IVF
HNSW có recall nhỉnh hơn một chút, nhưng thua ở hai điểm của workload này:
1. Giá và lịch trống cập nhật liên tục, làm phần memory của index HNSW phình quá lớn.
2. Hầu hết query có filter, nhất là theo vùng địa lý. Chạy HNSW song song với filter thì latency kém.

Với IVF, index chỉ cần lưu centroid và mỗi nhà thuộc cluster nào. Lúc query, số cluster trở thành **một filter bình thường** trong hệ search đang có.

## Bẫy: hàm khoảng cách
Dot product và Euclid cho chất lượng model tương đương, nhưng Euclid chia cluster đều hơn nhiều. Cluster quá to thì retrieval kém chọn lọc. Airbnb đoán là do dot product bỏ qua độ lớn của vector, trong khi nhiều feature là số đếm.

## Kết quả
Trong A/B test, lượng đặt phòng tăng ngang những cải tiến ranking lớn nhất hai năm qua. Bài không nêu mức tăng, latency, recall hay số cluster.

## Bài học cho SWE
- Khi dữ liệu đổi nhanh và query có filter thì so cả memory và latency, đừng chỉ so recall (vì HNSW thắng recall ở đây mà vẫn bị loại).
- Khi dùng IVF thì kiểm tra phân bố cỡ cluster trước khi chốt hàm khoảng cách (vì cluster lệch làm giảm khả năng chọn lọc).

## Liên quan
- [[vector-search-va-index-ann]] · [[ha-tang-tim-kiem]]
- [[meta-2023-instagram-explore]] (cũng hai tháp) · [[qdrant-2026-filtered-vector-search-acorn]] (HNSW với filter)
