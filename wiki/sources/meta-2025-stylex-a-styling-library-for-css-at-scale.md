---
type: "source"
company: "Meta"
year: 2025
year_note: "Ngày đăng 2025-11-11 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 81, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Kiến trúc"
url: "https://engineering.fb.com/2025/11/11/web/stylex-a-styling-library-for-css-at-scale/"
tags: "StyleX, CSS-in-JS, Atomic CSS, Babel plugin, Static compilation, Specificity, cx"
concepts: ["kien-truc-frontend", "ci-va-build-quy-mo-lon"]
fulltext: true
---
# StyleX: styling library cho CSS ở scale lớn (Meta, 2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2025/11/11/web/stylex-a-styling-library-for-css-at-scale/)

> Theo Meta, 2025. Số liệu 80% là của Meta, bài không nêu cách đo.

## Bối cảnh
CSS ở Meta từng gặp collision giữa các bundle, khó quản lý phụ thuộc giữa stylesheet và specificity war; kỹ sư dùng selector phức tạp và `!important`, còn bundle CSS nguyên khối khiến browser tải hàng trăm KB rule thừa mỗi trang. Facebook trước đó làm `cx`, hệ kiểu CSS modules nối CSS cục bộ với JavaScript: hết collision nhưng chỉ có style tĩnh trong file riêng. Các hệ CSS-in-JS thời đó inject `<style>` lúc runtime và mutate DOM khi render, có overhead đo được. Khi dựng lại facebook.com, Meta làm StyleX (open source cuối 2023; 2025 là styling chuẩn của Facebook, Instagram, WhatsApp, Messenger, Threads).

## Thay đổi chính
StyleX chỉ giống CSS-in-JS ở cách viết, còn style biên dịch thành CSS tĩnh lúc build. Core là một Babel plugin chạy qua project:
1. `stylex.create()` khai báo style object; mỗi cặp property: value được hash thành một class atomic.
2. `stylex.props()` merge và dedupe; style cục bộ trong module được compile lúc build, style truyền qua ranh giới module dùng một runtime merge rất nhỏ.
3. Compiler chuẩn hoá giá trị, tạo biến thể LTR/RTL, giải constant, sắp rule theo priority rồi ghi ra một stylesheet tĩnh.
4. Giá trị chưa biết lúc build thành CSS variable, runtime ghi inline qua prop `style`.

## Vì sao
Atomic class nên kích thước CSS ngừng tăng khi app lớn (theo Meta giảm 80%). Mỗi file tự đủ để cache: metadata chỉ lấy từ JavaScript của chính file đó, compiler không đọc module được import; giá trị dùng chung qua `defineVars()` và `defineConsts()` sinh hash theo tên biến và import path. Selector global và "styling at a distance" bị cấm; thay vào đó có `stylex.when` để quan sát trạng thái ancestor, descendant, sibling qua `defaultMarker()`.

Về predictability, style cuối cùng luôn thắng: `props(foo, bar)` thì `bar` ghi đè `foo`. Class đơn thuộc tính làm shorthand và longhand dễ xung đột (`margin` đè `margin-top` tuỳ thứ tự), nên compiler tính priority số cho từng rule và dùng `@layer` hoặc polyfill để ép thứ tự đúng.

## Cái giá
Constraint là chủ ý: chỉ nhận giá trị resolve được tĩnh, cấm selector phức tạp. Bài không nêu chi phí migrate từ `cx` hay thời gian build.

## Bài học cho SWE
- Khi cần style dùng chung giữa nhiều team thì compile về atomic CSS lúc build (vì kích thước CSS plateau và không còn collision giữa bundle).
- Khi compiler cần cache theo file thì cấm phụ thuộc vào nội dung module khác (vì mỗi file phải tự tính được metadata của mình).

## Liên quan
- [[kien-truc-frontend]] · [[ci-va-build-quy-mo-lon]]
- [[meta-2023-facebook-ios-architecture]]
