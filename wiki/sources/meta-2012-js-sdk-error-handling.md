---
type: "source"
company: "Meta"
year: 2012
year_note: "Ngày đăng 2012-11-01 (trong URL); phần đầu loạt bài về JavaScript SDK. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 70, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2012/11/01/developer-tools/under-the-hood-the-javascript-sdk-error-handling/"
tags: "JavaScript SDK, Third-party script, Error reporting, Guard wrapper, Managed error, Entry point, Monkey patching"
concepts: ["kien-truc-frontend", "observability-va-monitoring"]
fulltext: true
---
# Under the Hood: The JavaScript SDK – error handling (2012)

**[[meta]] · 2012 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2012/11/01/developer-tools/under-the-hood-the-javascript-sdk-error-handling/)

> Theo Facebook, 2012. Phần tiếp: [[meta-2012-js-sdk-polyfills]].

## Bối cảnh
- JavaScript SDK chạy trên site bên thứ ba: browser, môi trường JS (prototype bị sửa, constructor bị che), argument truyền vào và callback đều không kiểm soát được, nên code đúng vẫn có thể lỗi. Facebook gắn instrumentation để phát hiện và báo lỗi về.

## Thay đổi chính
- **`guard`:** bọc mọi entry point bằng `try/catch` ghi log rồi throw lại: API công khai, `setTimeout`/`setInterval`, event handler (`onclick`, `onmessage`), callback JSONP và XMLHttpRequest. Log kèm tên entry point và argument.
- **Managed error:** lỗi chủ ý (assert argument sai) dùng kiểu `ManagedError` riêng, throw thẳng cho caller, không ghi log.
- **Callback của bên ngoài:** argument là function được bọc bằng `unguard`; lỗi bên trong được ném lại qua `setTimeout(…, 0)` để hiện ra nhưng không bị tính là lỗi của SDK.
- **Function trả ra ngoài** cũng bọc bằng `guard`, vì đó là entry point mới.
- **Hai view của thư viện:** bản nội bộ không bọc, bản export có `guard`; sau đó SDK chuyển hẳn sang CommonJS nên không còn cần tách.

## Vì sao
- Bọc tất cả các hàm làm mỗi tầng trong call chain ghi cùng một lỗi và tốn thêm lời gọi hàm; tách view nội bộ/công khai tránh cả hai, và monkey patch từ ngoài không ảnh hưởng code bên trong.
- Theo tác giả, dữ liệu lỗi từ site thật cho phép phản ứng nhanh với lỗi mới và sửa lỗi cũ hiếm gặp; monkey patch thường lệch hành vi và tạo thêm lỗi. Bài không nêu số liệu về lượng lỗi.

## Bài học cho SWE
- Khi viết thư viện chạy trong môi trường người khác, bọc mọi entry point để ghi lỗi nhưng tách riêng lỗi do callback của caller, vì không tách thì báo cáo đầy false positive.

## Liên quan
- [[kien-truc-frontend]] · [[observability-va-monitoring]]
- [[meta-2012-js-sdk-polyfills]] · [[meta-2012-mercury-messages-reliability]]
