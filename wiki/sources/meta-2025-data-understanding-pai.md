---
type: "source"
company: "Meta"
year: 2025
year_note: "Bài đăng 2025-04-28 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 80)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2025/04/28/security/how-meta-understands-data-at-scale/"
tags: "Data understanding, PAI, OneCatalog, Schematization, Annotation, Semantic types, Shift-left, Privacy taxonomy"
concepts: ["pipeline-du-lieu-va-analytics", "bao-mat-ha-tang-va-secret"]
fulltext: true
---
# How Meta understands data at scale (2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2025/04/28/security/how-meta-understands-data-at-scale/)

> Số liệu là theo Meta, năm 2025.

## Bối cảnh
- Data understanding là bước đầu của Privacy Aware Infrastructure (PAI): ghi lại cấu trúc và ý nghĩa của data asset (table, log, AI model) để áp purpose limitation. Meta có hàng trăm hệ thống dữ liệu và hàng triệu asset, mỗi sản phẩm có data model, physical schema và query language riêng.
- Cách đầu tiên (heuristic và classifier phát hiện semantic type ngoài workflow của developer) đạt scale nhưng kém chính xác và trễ, gây hiểu nhầm và làm việc thừa.

## Thay đổi chính
Meta chuyển sang cách "shift-left", đưa schematization và annotation vào lúc phát triển sản phẩm:
1. **Schematize** cấu trúc asset, **annotate** ý nghĩa, và **inventory** vào **OneCatalog** (hệ thống tìm, đăng ký, liệt kê mọi data asset).
2. **Universal privacy taxonomy**: các semantic type dùng chung được biên dịch ra nhiều ngôn ngữ, để mọi hệ thống chia sẻ cùng định nghĩa.
3. **Công cụ và API cho developer** tổ chức asset, phân loại dữ liệu và tự sinh code annotation.
4. Hợp tác với chủ asset để đưa cách làm vào từng hệ thống; minh hoạ bằng dữ liệu "Beliefs" (tôn giáo) của Facebook Dating qua năm bước.

## Vì sao
- Bài nêu bốn khó khăn và cách xử lý: thiếu nền tảng (physical table schema không tái dùng được khi định nghĩa đổi), định nghĩa không nhất quán giữa các hệ thống (giải bằng taxonomy chung), thiếu annotation chất lượng (scan và pattern matching sinh false positive khi thiếu ngữ cảnh, ví dụ số nguyên 64 bit có thể là timestamp hay user ID; gán nhãn tay không scale), và rào cản tổ chức (mỗi hệ thống có cách schematize riêng).
- Gắn annotation vào lúc phát triển cho kết quả sớm, đúng ngữ cảnh, tránh phân loại trễ rồi sửa.
- Cái giá: theo bài đây là khoản đầu tư lớn kéo dài nhiều năm và vẫn còn nhiều việc; không nêu số asset đã được annotate.

## Bài học cho SWE
- Khi cần hiểu ý nghĩa dữ liệu ở quy mô lớn, bắt buộc annotation vào lúc developer tạo schema (vì phân loại muộn bằng heuristic thiếu ngữ cảnh và sai).
- Khi nhiều hệ thống lưu cùng loại dữ liệu theo format khác nhau, dùng một taxonomy duy nhất biên dịch ra mọi ngôn ngữ (vì cùng định nghĩa thì nhận ra cùng một dữ liệu ở nhiều nơi).

## Liên quan
- [[pipeline-du-lieu-va-analytics]] · [[bao-mat-ha-tang-va-secret]]
- [[meta-2025-data-lineage-privacy-flows]] · [[meta-2024-privacy-aware-infrastructure]] · [[meta-2023-automating-data-removal]]
