---
type: "source"
company: "Meta"
year: 2013
year_note: "Ngày đăng 2013-04-29 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 71, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2013/04/29/web/under-the-hood-the-natural-language-interface-of-graph-search/"
tags: "Graph Search, Natural language interface, Weighted context-free grammar, Semantic parsing, Entity detection, n-gram language model, N-shortest path, Fallback"
concepts: ["ha-tang-tim-kiem"]
fulltext: true
---
# Under the Hood: The natural language interface of Graph Search (2013)

**[[meta]] · 2013 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2013/04/29/web/under-the-hood-the-natural-language-interface-of-graph-search/)

> Series Graph Search: [[meta-2013-graph-search-beta]], [[meta-2013-graph-search]], [[meta-2013-graph-search-ranking]].

## Bối cảnh
- Graph có hàng trăm loại node và hàng nghìn loại cạnh. Keyword hợp để khớp object nhưng không khớp quan hệ: "friends Facebook" có ba nghĩa. Form với dropdown sẽ cần hàng trăm filter.
- Giữa 2011 team chọn giao diện ngôn ngữ tự nhiên; gợi ý luôn là câu tự nhiên nói rõ hệ thống hiểu gì, nên user biết trước khi chạy search.

## Thay đổi chính
- **Weighted context-free grammar** định nghĩa những gì search được; mỗi rule có hàm semantic, parse tree sinh semantic tree rồi dịch sang ngôn ngữ của Unicorn. Ba loại cost: cost của rule, cost khớp entity (theo query và người tìm), cost khớp token (chèn, xoá, thay, đảo).
- **Entity detection:** n-gram language model cho từng loại entity (hơn 20 loại) và cho ngôn ngữ query; cho phép các đoạn chồng nhau và nhiều loại mỗi đoạn. Đoạn tin cậy cao được Unicorn typeahead resolve thành entity.
- **Lexical analysis:** synonym và paraphrase (có cost), filler bỏ được tuỳ ngữ cảnh ("all photos" nhưng không phải "friends of all"), từ liên quan từ WordNet ("surfers" ra trang "surfing"), biến tố bắt buộc hợp ngữ pháp nên câu hiển thị luôn đúng.
- **Parsing:** khớp terminal rule, rồi tìm K parse tree tốt nhất bằng biến thể N-shortest path (mở rộng Dijkstra); khó nhất là heuristic để đủ nhanh cho typeahead.
- **Semantic scoring** hạ hoặc loại câu mâu thuẫn ("non-friends who are my friends") và câu trùng nghĩa. Query ngoài grammar thì fallback sang gợi ý entity hoặc web search.

## Vì sao
- Câu gợi ý tự nhiên cho user thấy cách hệ thống hiểu ý định trước khi chạy, và cho thấy loại câu nào hiểu được.
- Cái giá theo bài: lúc launch gần như không có dữ liệu user thật, nhiều thành phần thiết kế theo trực giác và chỉnh trên ít mẫu; bước sau là khép vòng feedback bằng dữ liệu dùng thật.

## Bài học cho SWE
- Khi input tự do phải ánh xạ vào tập query có cấu trúc, hiển thị lại diễn giải bằng câu chuẩn trước khi chạy, vì user sửa được ngay khi hệ thống hiểu sai.
- Khi grammar sinh được câu đúng cú pháp nhưng vô nghĩa, kiểm semantic ngay trong lúc tìm parse tree, vì lọc sau sẽ lãng phí top K cho câu rỗng.

## Liên quan
- [[ha-tang-tim-kiem]]
- [[meta-2013-graph-search-beta]] · [[meta-2013-graph-search]] · [[meta-2013-graph-search-ranking]] · [[meta-2010-typeahead]]
