---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-12-04 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 82, bài mới sau khi dựng queue)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2026/12/04/ml-applications/meta-long-memory-search/"
tags: "RAG, Retrieval, MMR, Vector index, Quantization, User history, Catastrophic forgetting"
concepts: ["nen-tang-ml", "vector-search-va-index-ann"]
fulltext: true
---
# Long Memory Search: lịch sử dài cho ads ranking theo kiểu retrieval (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2026/12/04/ml-applications/meta-long-memory-search/)

> Theo Meta, 2026. Bài tóm kết quả, ít chi tiết hệ thống.

## Bối cảnh
LastN (giữ N event gần nhất) đơn giản nhưng bỏ tín hiệu dài hạn và cắt mọi người như nhau. Kéo dài history thì chi phí lưu, serve, xử lý tăng tuyến tính tới bậc hai, còn model train theo sliding window quên dần mẫu cũ.

## Thay đổi chính
Coi history là corpus, mỗi ad request là query:
- Index chia history theo thời gian và chủ đề, gom ngày thành tuần, nén thành vector quantized, chuẩn bị async trước khi có request.
- Retrieval dùng Maximal Marginal Relevance: phạt ứng viên gần trùng với thứ đã chọn.
- Kết quả vào ranking như embedding lúc inference, hoặc như training example cũ được replay.

## Vì sao
Hành vi gần đây hay lặp, nên match gần nhất thường là bản sao của cùng một sở thích và đẩy tín hiệu cũ ra ngoài. Index dựng sẵn và nearest-neighbor search giữ việc nặng ngoài critical path. Đang chạy cho các model ranking lớn từ 2025; Meta báo CTR tăng 1% trên Facebook Feed và Reels, conversion rate 1,2%, hiệu quả compute gấp 5–10 lần so với kéo dài tuyến tính.

## Cái giá
Bài không nêu cái giá ngoài serving overhead được gọi là rất nhỏ.

## Bài học cho SWE
- Khi context quá dài để đưa hết vào model thì retrieve phần liên quan (vì chi phí tăng theo độ dài còn giá trị thì không).
- Khi retrieval trả nhiều kết quả gần trùng thì xếp hạng cả theo diversity (vì relevance thuần bỏ sót ý định khác).

## Liên quan
- [[nen-tang-ml]] · [[vector-search-va-index-ann]]
- [[meta-2024-sequence-learning-personalized-ads-recommendations]] · [[meta-2025-gem-ads-model]]
