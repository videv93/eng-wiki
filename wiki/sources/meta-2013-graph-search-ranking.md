---
type: "source"
company: "Meta"
year: 2013
year_note: "Ngày đăng 2013-03-14 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 71, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2013/03/14/core-infra/under-the-hood-indexing-and-ranking-in-graph-search/"
tags: "Graph Search, Unicorn, Vertical, Top aggregator, Query rewriting, Weak-and, Strong-or, Forward index, Result set scoring, Blending, Nested query"
concepts: ["ha-tang-tim-kiem", "nen-tang-ml"]
fulltext: true
---
# Under the Hood: Indexing and ranking in Graph Search (2013)

**[[meta]] · 2013 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2013/03/14/core-infra/under-the-hood-indexing-and-ranking-in-graph-search/)

> Series Graph Search: [[meta-2013-graph-search-beta]], hạ tầng Unicorn [[meta-2013-graph-search]], ngôn ngữ tự nhiên [[meta-2013-graph-search-natural-language]].

## Bối cảnh
- Unicorn là inverted index trong RAM: một vertical chia index thành shard, mỗi shard một index server; Vertical Aggregator broadcast query tới mọi index server rồi gộp kết quả. Mặc định trả theo static rank, không xét query.
- Ranking theo vòng: nghĩ ra thay đổi, launch cho phần rất nhỏ user, đo CTR, NDCG, engagement.

## Thay đổi chính
- **Mỗi loại entity (user, page, ảnh...) một vertical**, thêm **top aggregator** điều phối, vì yêu cầu ranking từng loại rất khác.
- **`weak-and` và `strong-or`:** "and" cho phép thiếu một phần, "or" bắt buộc một tỉ lệ khớp.
- **Query rewriting** theo vertical: hiểu ý định, thêm ngữ cảnh xã hội, sửa chính tả, synonym.
- **Forward index:** mỗi entity mang blob metadata để scoring sau retrieval.
- **Result set scoring** xét cả tập để tránh kết quả một chiều (quá nhiều ảnh của Mark Zuckerberg); **blending** chuẩn hoá điểm giữa vertical.
- **Nested query** qua toán tử `apply`, thêm framework gắn scorer riêng cho từng bước; framework A/B cho ranking.

## Một query đi qua hệ thống
1. Phase gợi ý: module NLP parse text, gửi từng đoạn kèm gợi ý loại entity ("people who live in Sri" thì "sri" nghiêng về địa điểm).
2. Top aggregator fan out tới mọi vertical, rewrite query cho từng vertical.
3. Index server retrieve, score, trả top kết quả; Vertical Aggregator gộp.
4. Top aggregator chạy result set scoring, blend, trả về NLP để chấm parse tree.
5. Phase search: parse tree được chọn thành query plan gọi vertical **tuần tự**, ví dụ "nhà hàng nhân viên Facebook thích": tìm nhân viên ở user vertical, rồi đưa danh sách fbid vào query của places vertical.

## Vì sao
- Rewrite xã hội: tìm "mark" thành `(and mark (or friend:...))` chỉ trả bạn và bạn của bạn; đổi sang `weak-and` với `[0.7]` để vẫn có người nổi tiếng tên Mark.
- Scoring là tổ hợp tuyến tính của số ít feature được thiết kế kỹ thay vì hàng nghìn feature, để công thức dễ hiểu và chỉnh tay được. Đa dạng giữ bằng nhiều scorer cho cùng query (phổ biến, xã hội, khoảng cách), lấy top theo từng scorer rồi để result set ranking phân xử.
- Index lúc launch: hàng trăm tỉ node, hàng nghìn tỉ cạnh.

## Bài học cho SWE
- Khi cần cá nhân hoá kết quả mà không loại hẳn kết quả phổ biến, đưa ngữ cảnh vào query dưới dạng ràng buộc mềm có tỉ lệ, vì ràng buộc cứng làm mất kết quả ngoài vòng quan hệ.
- Khi scoring phải debug và chỉnh tay, giữ mô hình tuyến tính trên ít feature và lấy đa dạng từ nhiều scorer, vì mô hình phức tạp khó giải thích khi kết quả sai.

## Liên quan
- [[ha-tang-tim-kiem]] · [[nen-tang-ml]]
- [[meta-2013-graph-search]] · [[meta-2013-graph-search-beta]] · [[meta-2013-graph-search-natural-language]] · [[meta-2013-posts-search]]
