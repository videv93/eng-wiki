---
type: "source"
company: "Meta"
year: 2023
year_note: "Bài đăng 2023-10-24 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 78)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2023/10/24/data-infrastructure/automating-dead-code-cleanup/"
tags: "SCARF, Dead code, Glean, Dependency graph, Codemod, Garbage collection, Static analysis"
concepts: ["quan-ly-fleet-va-migrate-code", "tu-dong-hoa-van-hanh", "deprecation-va-technical-debt"]
fulltext: true
---
# Automating dead code cleanup (2023)

**[[meta]] · 2023 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2023/10/24/data-infrastructure/automating-dead-code-cleanup/)

> Số liệu là theo Meta, năm 2023 (SCARF sau năm năm hoạt động).

## Bối cảnh
- Phần hai của loạt SCARF. Dead code subsystem tự tìm code chết bằng static, runtime và application analysis rồi tạo change request xoá. Dead code còn chặn việc xoá data không dùng vì có tham chiếu tới data.

## Thay đổi chính
1. **Augmented dependency graph:** lấy dependency graph theo từng ngôn ngữ từ compiler qua Glean, bổ sung bằng tín hiệu động như usage endpoint từ operational log, script invocation, template hook của Instagram Django và dispatch method được gọi động của Async. Chạy ở mức symbol thay vì file; hỗ trợ nhiều ngôn ngữ (Java, Objective-C, JavaScript, Hack, Python).
2. **Garbage collection hằng ngày:** tìm node và subgraph không còn reachable, kể cả cycle, rồi tự sinh change request.
3. **Tinh chỉnh graph** bằng luật theo ngôn ngữ (không có chỗ nào khởi tạo `PhotoRenderer` thì nhánh `isinstance` là chết và được inline) và luật theo ứng dụng (endpoint `/photos/` không nhận request production thì xoá được entry trong URI dispatch).
4. **CodemodService** tạo change request kèm mô tả cho reviewer; ở một số ngôn ngữ đủ tin cậy thì tự accept và merge, không cần người.
5. **Fallback an toàn:** tìm thêm tham chiếu dạng text bằng BigGrep, để không xoá nhầm thứ như MySQL table được tham chiếu mà graph chưa biết.

## Vì sao
- Static analysis đơn thuần bỏ sót liên kết tạo bởi tham chiếu động, nên graph phải được bổ sung dữ liệu runtime.
- Cái giá: phải dựng và xử lý đủ index code và pipeline data, nên chu kỳ phát triển dài hơn. Bản đầu phân tích từng symbol và chạy classifier tìm node chết gốc (không có dependency tới) mà không cần graph đầy đủ; chuyển sang phân tích cả graph làm lượng code chết xoá được tăng gần 50% ở một trong các codebase lớn nhất của Meta, và giúp thấy bao nhiêu code còn sống, đã chết, xoá được.
- Quy mô sau năm năm: phân tích hàng trăm triệu dòng; đã tự xoá hơn 100 triệu dòng trong hơn 370.000 change request. False positive reviewer bắt được dùng để cải thiện phân tích, thường là nguồn dùng động mới.
- Bài nói cách này chưa đủ: khó phủ mọi kiểu sử dụng ở mọi ngôn ngữ và framework, nên mới có thêm BigGrep và workflow.

## Bài học cho SWE
- Khi xoá code chết ở codebase lớn, dựng dependency graph đầy đủ cộng tín hiệu runtime rồi xoá theo subgraph (vì xét từng symbol bỏ sót cycle và tham chiếu động).
- Khi tự động hoá thay đổi code, giữ lớp kiểm text làm lưới an toàn và đưa false positive từ review quay lại phân tích (vì graph luôn thiếu một số nguồn dùng động).

## Liên quan
- [[deprecation-va-technical-debt]]
- [[quan-ly-fleet-va-migrate-code]] · [[tu-dong-hoa-van-hanh]]
- [[meta-2023-automating-product-deprecation]] · [[meta-2023-automating-data-removal]] · [[meta-2020-async-computing]]
