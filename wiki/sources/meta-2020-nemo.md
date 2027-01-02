---
type: "source"
company: "Meta"
year: 2020
year_note: "Ngày đăng 2020-10-09 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 77, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2020/10/09/data-infrastructure/nemo/"
tags: "Nemo, Data discovery, Unicorn, Elasticsearch, Hive, Scuba, Ranking, Gradient boosted decision tree, Natural language query, Trust signal, Search infrastructure"
concepts: ["pipeline-du-lieu-va-analytics", "ha-tang-tim-kiem", "data-quality-va-catalog"]
fulltext: true
---
# Nemo: Data discovery at Facebook (2020)

**[[meta]] · 2020 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2020/10/09/data-infrastructure/nemo/)

> Theo Facebook, 2020. Số liệu là theo bài.

## Bối cảnh
- Facebook có hơn một chục loại data artifact (Hive table, Scuba table, dashboard, AI data set, Cubrick). Theo khảo sát nội bộ, tìm đúng dữ liệu là điểm đau lớn của data engineer; kiến thức "tìm ở đâu" thường chỉ có ở vài người lâu năm.
- Giải pháp đầu dùng Elasticsearch cluster index metadata, tìm bằng text thuần; chất lượng tìm giảm khi data set lớn lên.

## Thay đổi chính
Nemo là data discovery engine nội bộ (2020):
1. Lưu dữ liệu trong Unicorn, cùng search infrastructure với social graph, thay cho Elasticsearch.
2. Indexing có hai đường: bulk hằng ngày cho signal nặng (có thể lag một đến hai ngày) và instant indexing, nên Hive table mới tạo tìm được theo tên hoặc người tạo trong vài giây.
3. Serving: thư viện NLP dựa trên spaCy parse câu hỏi; Unicorn retrieval và xếp hạng đầu; hậu xếp hạng bằng gradient-boosted decision tree huấn luyện trên FBLearner, cộng tín hiệu xã hội và cá nhân hoá theo vai trò, team.
4. Query lọc được theo usage (dashboard xem ít nhất 200 lần mỗi tháng), độ mới và hạn chế privacy, hiểu cả câu tự nhiên; quyền xem dữ liệu vẫn do hệ thống permission.
5. Trust score độc lập với query, dựa trên usage và freshness theo heuristic thủ công.

Kết quả: tỉ lệ tìm dữ liệu thành công tăng hơn 50% dù số artifact tăng hơn gấp ba và QPS tăng hơn gấp đôi; hàng chục nghìn engineer dùng hằng ngày.

## Vì sao
- Số bảng mới tăng mỗi ngày và khoảng cách giữa team tạo và team dùng dữ liệu tăng, nên text thuần không đủ; usage, freshness và cá nhân hoá giúp tìm đúng và đáng tin.
- Indexing hiểu pipeline: cột sao chép xuống bảng hạ nguồn mang theo mô tả và tên bảng gốc; query Presto tăng điểm cho bảng và cho chính người tìm.

## Cái giá
Số user nội bộ ít nên mỗi A/B test mất vài ngày đến vài tuần. Gán nhãn cần kinh nghiệm miền và nhãn nhanh lỗi thời; làm golden set định kỳ tốn thời gian. Bài không nêu số so sánh với bản Elasticsearch.

## Bài học cho SWE
- Khi tìm bằng text trên metadata kém đi theo quy mô thì dựng retrieval trên search infrastructure có sẵn và hậu xếp hạng bằng usage, freshness (vì Nemo tăng tỉ lệ tìm thành công trên 50% dù artifact gấp ba).

## Liên quan
- [[data-quality-va-catalog]]
- [[pipeline-du-lieu-va-analytics]] · [[ha-tang-tim-kiem]]
- [[meta-2013-presto]] · [[meta-2013-graph-search-ranking]]
