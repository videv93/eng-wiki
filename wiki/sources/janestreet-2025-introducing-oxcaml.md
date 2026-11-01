---
type: "source"
company: "Jane Street"
year: 2025
year_note: "Ngày đăng 2025-06-14 (ngày ghi trên trang). Ngoài sheet; chọn từ archive blog.janestreet.com."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://blog.janestreet.com/introducing-oxcaml/"
tags: "OCaml, OxCaml, compiler fork, performance engineering, data race freedom, layouts, unboxed types, SIMD, allocation control, Flambda2, upstream, erasable extensions"
concepts: ["doi-ngon-ngu-va-runtime", "he-thong-do-tre-thap"]
fulltext: true
---
# Introducing OxCaml

**[[jane-street]] · 2025 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://blog.janestreet.com/introducing-oxcaml/)

> Bài thông báo ngắn. Giá trị với wiki: cách một công ty giữ một **fork compiler làm compiler production** mà vẫn tương thích ngôn ngữ gốc.

## Bối cảnh
- Jane Street sửa OCaml từ lâu (xem GC 2015 ở [[janestreet-2015-lower-latency-gc]]). Vài năm gần đây các phần mở rộng ngôn ngữ đủ lớn để thành một nhánh compiler riêng, vẫn open source, với mục tiêu đưa dần vào OCaml upstream.
- Năm 2025 họ đặt tên nhánh này là **OxCaml**, kèm website, hướng dẫn cài và tài liệu, để người ngoài dùng được.

## Thay đổi chính
- OxCaml vừa là **compiler production** của Jane Street vừa là "phòng thí nghiệm" cho các phần mở rộng hướng hiệu năng. Bốn nhóm phần mở rộng:
  - **Fearless concurrency:** type system loại bỏ data race lúc compile.
  - **Layouts:** lập trình viên chỉ định cách dữ liệu nằm trong bộ nhớ (unboxed), truy cập SIMD trực tiếp.
  - **Kiểm soát cấp phát:** giảm áp lực GC, làm hành vi chương trình thân thiện cache và deterministic hơn.
  - Các tiện ích dùng hằng ngày không riêng cho systems programming.
- Dựng trên middle-end **Flambda2**.
- Mọi chương trình OCaml hợp lệ đều là chương trình OxCaml hợp lệ. Phần mở rộng thì **không hứa ổn định** hay tương thích ngược.
- Đi kèm bộ công cụ đã sửa: quản lý package tương thích dune/opam, LSP server, formatter.
- Thư viện open source của Jane Street phát hành hai bản: một bản cho OCaml upstream (đã gỡ phần mở rộng), một bản cho OxCaml. Phần mở rộng nào không gỡ được thì thư viện chỉ có cho OxCaml, tới khi upstream nhận phần mở rộng đó.

## Vì sao
- Theo Jane Street, kỹ thuật hiệu năng cần quyền kiểm soát, và kiểm soát đó phải **an toàn, tiện, đoán trước được**: giữ type inference của OCaml, đưa chi tiết hiệu năng quan trọng lên tầng type, và chỉ phải trả giá phức tạp ở chỗ thật sự dùng ("pay-as-you-go").
- Mục tiêu sâu hơn là để OxCaml giống "OCaml tiến hoá thành bản tốt hơn của chính nó", không phải một ngôn ngữ mới.

## Bài học cho SWE
- Một fork compiler chỉ sống được lâu nếu nó là tập cha nghiêm ngặt của ngôn ngữ gốc và có đường quay về upstream.
- Phân biệt rõ phần ổn định (ngôn ngữ gốc) với phần thử nghiệm (phần mở rộng) giúp vừa chạy production vừa còn đổi thiết kế được.
- Phát hành song song hai bản thư viện là cái giá của fork; phải tính trước.

## Liên quan
- [[janestreet-2026-flex-model-feature-engineering]] (float unboxed nhờ OxCaml giảm tail latency) · [[janestreet-2026-oxcaml-refcount-python]] (mode `local`/`unique` dùng cho cầu nối Python) · [[hrt-2025-python-fork-lazy-imports]] (một fork CPython khác)
- [[doi-ngon-ngu-va-runtime]] · [[he-thong-do-tre-thap]]
