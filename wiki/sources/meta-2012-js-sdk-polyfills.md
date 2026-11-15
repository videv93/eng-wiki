---
type: "source"
company: "Meta"
year: 2012
year_note: "Ngày đăng 2012-11-20 (trong URL); phần tiếp loạt bài về JavaScript SDK. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 70, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2012/11/20/developer-tools/under-the-hood-the-javascript-sdk-the-use-of-polyfills/"
tags: "JavaScript SDK, Polyfill, Transpile, ES5, ES3, AST rewrite, jspatch, Method cache, Third-party script"
concepts: ["kien-truc-frontend"]
fulltext: true
---
# Under the Hood: The JavaScript SDK – The use of polyfills (2012)

**[[meta]] · 2012 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2012/11/20/developer-tools/under-the-hood-the-javascript-sdk-the-use-of-polyfills/)

> Theo Facebook, 2012. Phần trước: [[meta-2012-js-sdk-error-handling]].

## Bối cảnh
- Polyfill bù tính năng thiếu (ES5 như `JSON.parse`, `Array.isArray`, `map`) bằng cách thêm global hoặc sửa prototype có sẵn, tức là sửa runtime dùng chung với mọi script trên trang.
- SDK chạy trên site bên thứ ba nên không được sửa built-in hay thêm global nào ngoài `FB`, và không được tin vào tính năng có thể đã bị polyfill bởi script khác. Vẫn muốn viết code ES5 thông thường.

## Thay đổi chính
1. **Build** transpile ES5 sang ES3 bằng `jspatch` (dự án jsgrep): luật pattern match trên AST, giữ nguyên phần code còn lại.
2. **Mỗi lời gọi ES5** thành `ES5(đối tượng, tên method, có phải instance method, …args)`, ví dụ `JSON.stringify(x)` thành `ES5('JSON', 'stringify', false, x)`.
3. **Hàm `ES5`** tra method trong method cache theo kiểu thật của đối tượng, không có thì dùng function đặt trên chính đối tượng, nên `.map` của mảng khác `.map` của một object tự định nghĩa.
4. **Method cache** được nạp lần đầu: dùng bản native nếu `toString` trả `[native code]` và không nằm trong blocklist (`JSON` luôn dùng polyfill riêng), còn lại dùng polyfill của SDK.

## Vì sao
- Runtime chỉ còn phụ thuộc ES3, nên không cần polyfill theo nghĩa thông thường; cache chỉ chứa function an toàn, tránh bản không tương thích mà thư viện khác (bản cũ của Prototype) gắn vào runtime.
- Cái giá theo bài: code sau transpile lớn hơn ES3 viết tay và `ES5` thêm một indirection layer; Facebook coi là không đáng kể. Sandbox bằng iframe là cách khác nhưng có thách thức riêng.

## Bài học cho SWE
- Khi thư viện chạy chung trang với code không kiểm soát, viết code hiện đại rồi transpile lời gọi qua một lớp trung gian riêng, vì sửa prototype dùng chung phá kỳ vọng của script khác.

## Liên quan
- [[kien-truc-frontend]]
- [[meta-2012-js-sdk-error-handling]]
