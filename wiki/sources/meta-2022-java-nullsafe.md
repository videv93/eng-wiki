---
type: "source"
company: "Meta"
year: 2022
year_note: "Bài đăng 2022-11-22 (trong URL); dự án 0NPE bắt đầu 2019. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 78)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2022/11/22/developer-tools/meta-java-nullsafe/"
tags: "Nullsafe, Static analysis, NullPointerException, Java, Kotlin, Infer, Control flow graph, Android, Gradual typing"
concepts: ["quan-ly-fleet-va-migrate-code", "kiem-thu-do-tin-cay", "doi-ngon-ngu-va-runtime"]
fulltext: true
---
# Retrofitting null-safety onto Java at Meta (2022)

**[[meta]] · 2022 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2022/11/22/developer-tools/meta-java-nullsafe/)

> Số liệu là theo Meta, năm 2022 (Instagram Android, 18 tháng).

## Bối cảnh
- NullPointerException (NPE) là nguyên nhân crash lớn nhất của app trên Google Play. Với hàng triệu dòng code và hàng nghìn thay đổi mỗi ngày, không ai kiểm tay được một thay đổi có gây NPE ở component khác hay không.
- Bài cho rằng vấn đề không phải giá trị null mà là API thiếu thông tin nullness tường minh và thiếu tool kiểm chứng. `Optional` của Java 8 không thay thế được kiểu nullable vì ảnh hưởng performance và tương thích API cũ. Kotlin có nullness tường minh và Meta dùng nhiều, nhưng code Java quan trọng không chuyển sang Kotlin trong một đêm, nên cần giải pháp cho Java.

## Thay đổi chính
Dự án 0NPE (từ 2019, hai năm) làm static analyzer Nullsafe, tích hợp vào workflow của developer, rồi chạy transformation lớn đưa hàng triệu dòng Java về dạng tuân thủ.
1. **Phiên bản đầu** là một phần của Infer (checker eradicate); sau đó chuyển sang hạ tầng dựa trên compiler qua Java compiler API (JSR-199), thêm một pass kiểm tra kiểu để tăng độ chính xác và nối vào tool dễ hơn. Bản này gọi là Nullsafe.
2. **Type inference** dựng control flow graph (CFG) rồi chạy từng lệnh, tạo mapping biểu thức → kiểu có nullness tại từng điểm chương trình (flow-sensitive: sau `if (x == null)` thì nhánh else coi x là non-null). Khi hai nhánh nhập lại, lấy kiểu over-approximation (`@Nullable`).
3. **Type checking** duyệt AST, so kiểu suy ra với chỗ dùng (dereference, argument, return); phần khó là render lỗi kèm trace, nguồn gốc, quick fix.
4. **Generics:** có hỗ trợ dù rất phức tạp (phải suy ra nullness ở mọi tham số kiểu, phải khớp với target typing của Java và bug của compiler).
5. **Ba tier code:** Tier 1 tuân thủ Nullsafe (cả third-party đã có nullness model), Tier 2 first-party chưa tuân thủ (check lạc quan), Tier 3 third-party chưa kiểm (check bi quan). Khi code tier X gọi tier Y thì dùng luật của tier Y.
6. **Triển khai:** quick fix tự động, tích hợp build tool, IDE, CLI, CI, kênh phản hồi giữa developer app và developer analyzer, và dashboard số liệu để giữ đà.

## Vì sao
- Theo bài, viết checker là phần dễ; công sức thật nằm ở tích hợp hạ tầng phát triển, làm việc với cộng đồng developer và đưa hàng triệu dòng sang null-safe.
- Cái giá chính của tier: gọi Tier 2 một cách lạc quan nghĩa là code Tier 1 có thể vẫn có dependency không an toàn. Bài nói đây là unsoundness chấp nhận để rollout dần, vì các cách khác tạo friction quá lớn để scale; khi Tier 2 được chuyển lên Tier 1 thì vấn đề giảm. Xử lý bi quan third-party tạo thêm friction nhưng chưa đến mức không chịu nổi.
- Kết quả trên Instagram Android 18 tháng: phần code tuân thủ tăng từ 3% lên 90%; NPE production giảm 27%; mỗi team giảm 35–80%; NPE ở alpha giảm mạnh. Bài không quy riêng cho Nullsafe vì còn các sáng kiến reliability khác, và chỉ nêu crash không phải metric tốt nhất vì một bug nóng làm lệch số (số crash mới mỗi release cải thiện nhiều lần).

## Bài học cho SWE
- Khi cần thêm một luật kiểm tra vào codebase khổng lồ, chia code thành các tier với luật kiểm khác nhau để rollout dần (vì bắt tuân thủ toàn bộ ngay sẽ không scale).
- Khi xây static analysis, đầu tư quick fix, tích hợp tool và số liệu tiến độ ngang với bản thân checker (vì hiệu quả tỉ lệ với lượng code tuân thủ).

## Liên quan
- [[quan-ly-fleet-va-migrate-code]] · [[kiem-thu-do-tin-cay]] · [[doi-ngon-ngu-va-runtime]]
- [[meta-2022-static-analysis-sql-queries]]
