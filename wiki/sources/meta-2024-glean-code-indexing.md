---
type: "source"
company: "Meta"
year: 2024
year_note: "Bài đăng 2024-12-19 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 80)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2024/12/19/developer-tools/glean-open-source-code-indexing/"
tags: "Glean, Code indexing, Angle, RocksDB, Incremental indexing, Glass, Monorepo, Code navigation"
concepts: ["nen-tang-noi-bo-cho-service", "ha-tang-tim-kiem"]
fulltext: true
---
# Indexing code at scale with Glean (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2024/12/19/developer-tools/glean-open-source-code-indexing/)

> Số liệu là theo Meta, năm 2024 (Glean open source từ 8/2021).

## Bối cảnh
- Công cụ như code navigation, code search, tài liệu hoá đều cần thông tin trích từ source. IDE tự index lúc mở project, nhưng với monorepo lớn và nhiều developer thì việc đó chậm (C++ nặng vì compile lâu) và lặp lại trên từng máy.
- Meta muốn một hệ thống index tập trung, truy vấn qua network: nhiều job index chạy song song, query service phân tán, database replicate ở các query server và backup tập trung.

## Thay đổi chính
Glean là hệ thống thu thập và truy vấn **fact** về source code, thiết kế không gắn với ngôn ngữ hay use case:
1. **Schema theo từng ngôn ngữ**: Glean không áp dữ liệu cố định; mỗi ngôn ngữ có schema riêng và lưu trong RocksDB. Predicate giống table, fact giống row.
2. **Angle**: ngôn ngữ truy vấn declarative dựa trên logic, cho phép derive thông tin lúc query hoặc ahead of time, và định nghĩa lớp abstraction trong schema (tương tự SQL view) để client thấy view trung lập ngôn ngữ trong khi vẫn giữ dữ liệu chi tiết.
3. **Incremental indexing**: lưu thay đổi thành các layer chồng lên nhau, mỗi layer thêm hoặc ẩn fact của layer dưới, nên xem được index ở nhiều revision mà không giữ nhiều bản đầy đủ.
4. **Dùng ở Meta**: code navigation qua symbol server Glass (một call `documentSymbols(repo, path, revision)` trả definition và reference), cùng code search và tài liệu hoá.

## Vì sao
- Mục tiêu chi phí index là O(changes) thay vì O(repository); không thì index của monorepo luôn cũ nhiều giờ.
- Không sửa dữ liệu gốc mà thêm layer để cùng lúc phục vụ nhiều revision mà không lưu nhiều bản copy đầy đủ.
- Với nhiều ngôn ngữ không đạt O(changes) đúng nghĩa: header C++ đổi thì phải xử lý lại mọi source include nó, nên Glean tính fanout cho từng ngôn ngữ (với C++ bằng chính query tìm file include lặp lại tới khi hết).
- So với IDE, theo bài index tập trung có sẵn ngay (không đợi IDE, build system và LSP server khởi động), dùng được ở bất kỳ app nào hiện code (ví dụ công cụ code review), thấy mọi reference trên toàn repo (tìm dead code, tìm client của API sắp đổi), và điều hướng được qua ranh giới ngôn ngữ như RPC hay FFI.
- Cái giá: bài nói rõ incremental indexing không đơn giản và cần fanout riêng cho từng ngôn ngữ; không nêu chi phí lưu trữ hay số liệu quy mô.

## Bài học cho SWE
- Khi nhiều công cụ cùng cần thông tin về code, xây một hệ thống index trung tâm với schema theo ngôn ngữ và một lớp view chung (vì không phải chọn giữa dữ liệu chi tiết và view lowest-common-denominator).
- Khi codebase và tốc độ commit cùng tăng, thiết kế index theo thay đổi, kèm cách tính fanout theo từng ngôn ngữ (vì index toàn repo luôn trễ).

## Liên quan
- [[nen-tang-noi-bo-cho-service]] · [[ha-tang-tim-kiem]]
- [[meta-2019-zoncolan]] · [[meta-2014-scaling-mercurial]]
