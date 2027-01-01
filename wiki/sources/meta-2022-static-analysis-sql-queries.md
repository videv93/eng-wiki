---
type: "source"
company: "Meta"
year: 2022
year_note: "Bài đăng 2022-11-30 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 78)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2022/11/30/data-infrastructure/static-analysis-sql-queries/"
tags: "UPM, SQL, Static analysis, Semantic tree, Data lineage, Presto, Spark, XStream, Type checking, Linter"
concepts: ["pipeline-du-lieu-va-analytics", "query-planner-va-hieu-nang-truy-van", "data-quality-va-catalog"]
fulltext: true
---
# Enabling static analysis of SQL queries at Meta (2022)

**[[meta]] · 2022 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2022/11/30/data-infrastructure/static-analysis-sql-queries/)

> Số liệu là theo Meta, năm 2022. Bài không nêu số query hay số table.

## Bối cảnh
- Kỹ sư và data scientist chạy SQL trên data warehouse cho analytics và monitoring, trong pipeline định kỳ lẫn khám phá tức thời. Hai vấn đề nêu trong bài:
  - Cần static analysis (performance linter, data lineage) trước khi query tới query engine, nhưng phải làm riêng cho từng engine và dialect.
  - Type system giới hạn: cột chỉ có physical type của Hive (string, integer...), nên không bắt được lỗi như UNION hai cột `timestamp` khác đơn vị.

## Thay đổi chính
Meta xây **UPM (Unified Programming Model)**, thư viện độc lập biến SQL thành **semantic tree** phân cấp (ví dụ `SelectQuery` chứa `SelectItem`, `CallExpression`, `ColumnRef`).
1. **Một front end SQL** cho người viết (superset của dialect Presto) dù engine đích là Presto, Spark hay XStream (stream processing nội bộ).
2. **Tool đọc semantic tree** theo ba cách: inspect (linter), modify (rewrite query), hoặc dùng làm front end cho query engine để dựng plan, hoặc render lại SQL cho dialect khác.
3. **Type check nâng cao:** mỗi cột có thể gắn thêm user-defined type (Email, TimestampMilliseconds, UserID) không đổi cách mã hoá trên đĩa. UPM bắt lỗi UNION giữa timestamp mili giây và nano giây ngay trong editor, trước khi query chạm engine.
4. **Column-level data lineage:** tool của team lineage phân tích semantic tree của mọi query lặp lại trong warehouse để dựng graph lineage từ cột sang cột kèm phép biến đổi (ví dụ `DATE`, `COUNT_DISTINCT`).

## Vì sao
- Semantic tree làm format chung nên team làm tool không phải lo parse, phân tích hay tích hợp từng engine và dialect (theo bài; so sánh với Velox là execution engine cắm được, UPM là front end cắm được).
- Lineage trả lời được câu hỏi chất lượng ("data sai đến từ đâu", "table hỏng ảnh hưởng downstream nào") và refactoring ("table này xoá an toàn chưa").
- Cái giá nêu trong bài: kiểm kiểu chặt được bật dần để các pipeline SQL cũ kịp migrate; đa số table Hive đã có user-defined type nhưng chưa phải tất cả. UPM đã tích hợp vào các surface viết SQL chính, mục tiêu dài hạn là front end SQL chung cho mọi engine. Bài không nêu số liệu hiệu quả.

## Bài học cho SWE
- Khi nhiều tool cần hiểu SQL của nhiều engine, parse một lần thành cây ngữ nghĩa chung (vì mỗi tool tự parse từng dialect sẽ trùng công và lệch nhau).
- Khi cột cùng kiểu vật lý nhưng khác nghĩa (đơn vị, loại ID), gắn kiểu ngữ nghĩa vào schema rồi kiểm ở nơi viết query (vì lỗi bắt trong editor rẻ hơn lỗi bắt khi dữ liệu đã sai).

## Liên quan
- [[data-quality-va-catalog]]
- [[pipeline-du-lieu-va-analytics]] · [[query-planner-va-hieu-nang-truy-van]]
- [[meta-2013-presto]] · [[meta-2024-composable-data-management]] · [[meta-2022-tulip]] · [[meta-2022-java-nullsafe]]
