---
type: "source"
company: "Grab"
year: 2022
year_note: "Ngày đăng 2022-05-17 (datePublished trên trang); việc làm lại diễn ra nửa cuối 2021."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "1. Bức tranh tổng thể"
url: "https://engineering.grab.com/search-architecture-revamp"
tags: "Search, Inverted index, Multi-recall, Ranking, Boosting, Blending, Plugin framework, Ads"
concepts: ["ha-tang-tim-kiem", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# Search architecture revamp

**[[grab]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.grab.com/search-architecture-revamp)

> Bài ngắn, ở mức kiến trúc; không có số liệu quy mô hay hiệu năng. Phần relevance (nhận diện ý định, embedding) chỉ tóm tắt.

## Bối cảnh
- Trước 2021, search của Grab (Food, Mart) chỉ **khớp văn bản** qua inverted index, xếp hạng bằng **trọng số viết cứng** (khớp tên merchant luôn ưu tiên, kể cả khi người dùng rõ ràng tìm một món).
- **Trộn kết quả nhiều vertical** (quảng cáo, Food, Mart) làm ở tầng Deliveries API, sau khi search trả về: rò abstraction và mất dữ liệu của bước recall khi xếp hạng chung.
- Code cũ không có cấu trúc để thêm use case mới; mỗi use case search phải dựng lại.

## Thay đổi chính
- Luồng mới nhiều tầng: **boosting** (nhận diện ý định, mở rộng query) → **multi-recall** (nhiều cách lấy ứng viên: lexical, sau đó embedding, graph; và từ nhiều vertical) → **ranking** chung. Kết quả từ các vertical và các cách recall được xếp hạng cùng nhau trong search, không trộn ở API layer nữa; quảng cáo xếp cùng kết quả tự nhiên theo độ liên quan.
- **Framework do nền tảng giữ + plugin do team service viết**, ghép bằng cấu hình: team không có kinh nghiệm search vẫn dựng được luồng mới; plugin dùng lại được (plugin recall quảng cáo dùng cho search Food, Mart, universal...).

## Bài học cho SWE
- Trộn kết quả nhiều nguồn nên làm **trong** hệ search, nơi còn dữ liệu recall, thay vì ở API layer phía sau ([[ha-tang-tim-kiem]]).
- Tách luồng chung (nền tảng) khỏi logic ứng dụng (plugin), cùng mẫu với LinkedIn Galene 2014 và LinkedIn 2018 workflow ([[linkedin-2014-galene]], [[linkedin-2018-search-federation]], [[nen-tang-noi-bo-cho-service]]).

## Liên quan
- Cùng công ty: [[grab-2022-orders-oltp-olap]] · [[grab-2024-migrate-streaming]] · [[grab-2026-data-lake-iceberg]]
- [[ha-tang-tim-kiem]] · [[nen-tang-noi-bo-cho-service]]
