---
type: "source"
company: "Meta"
year: 2012
year_note: "Ngày đăng 2012-12-08 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 71, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2012/12/08/developer-tools/under-the-hood-the-javascript-sdk-truly-asynchronous-loading/"
tags: "JavaScript SDK, Async script, window.onload, Friendly iFrame (FIF), inDapIF, Third-party script"
concepts: ["kien-truc-frontend"]
fulltext: true
---
# Under the Hood: The JavaScript SDK – Truly Asynchronous Loading (2012)

**[[meta]] · 2012 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2012/12/08/developer-tools/under-the-hood-the-javascript-sdk-truly-asynchronous-loading/)

> Phần ba của series JavaScript SDK: [[meta-2012-js-sdk-error-handling]], [[meta-2012-js-sdk-polyfills]].

## Bối cảnh
- Script bên thứ ba tải async đã rời critical path, nhưng ở hầu hết browser (trừ IE) vẫn chặn `window.onload`.
- Điều này hỏng khi site chạy tính năng "lazy" sau `onload`, hoặc dùng tool analytics coi `onload` là lúc trang xong.

## Thay đổi chính
- SDK hỗ trợ **Friendly iFrame (FIF)**, kỹ thuật của Meebo:
  1. Trang tạo iframe rỗng; `onload` của iframe bắn gần như ngay.
  2. Trong handler đó mới chèn thẻ script, nên `onload` trang cha không chờ script.
  3. Code SDK bọc trong closure nhận `parent.window`, vì `window`/`document` lúc này trỏ vào iframe.
- Cùng một file `all.js` cho cả FIF và cách tải thường; site báo đang dùng FIF bằng biến toàn cục `inDapIF` mà IAB đã chuẩn hoá.

## Vì sao
- Theo Facebook, kết quả là trang tải nhanh như cũ kể cả khi Facebook không truy cập được (ví dụ bị firewall chặn). Cái giá theo bài: cách nhúng phức tạp hơn, globals phải viết qua `window.`, và chỉ chạy khi nhà cung cấp script hỗ trợ. Tính năng còn thử nghiệm.

## Bài học cho SWE
- Khi viết script để site khác nhúng, cho phép tải trong iframe và nhận `window` qua tham số, vì site cần `onload` không phụ thuộc server của bạn.

## Liên quan
- [[kien-truc-frontend]]
- [[meta-2012-js-sdk-error-handling]] · [[meta-2012-js-sdk-polyfills]] · [[meta-2013-like-box-plugin]]
