---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-07-01 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 74, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2016/07/01/web/building-a-better-way-to-write-posts-in-multiple-languages/"
tags: "Multilingual composer, TAO, Data model, Author translation, Machine translation, React, Flux, Naive Bayes, Server-side selection, Integration test"
concepts: ["chon-database-theo-workload", "kien-truc-frontend"]
fulltext: true
---
# Building a better way to write posts in multiple languages (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2016/07/01/web/building-a-better-way-to-write-posts-in-multiple-languages/)

> Theo Facebook, 2016. Số liệu là theo Facebook.

## Bối cảnh
- 50% cộng đồng Facebook nói ngôn ngữ khác tiếng Anh. Page muốn nói nhiều ngôn ngữ phải đăng nhiều post có targeting, nối mọi bản vào một post dài, hoặc lập Page riêng.
- Multilingual composer cho viết một post nhiều ngôn ngữ, người xem chỉ thấy bản hợp với mình. Đầu 2016 nó mở cho mọi Page: khoảng 5.000 Page, gần 10.000 post/ngày, 70 triệu lượt xem/ngày (25 triệu ở ngôn ngữ phụ); 7/2016 bắt đầu thử cho cá nhân.

## Thay đổi chính
1. **Composer (React + Flux) thêm ô cho từng ngôn ngữ;** đang thử pre-fill bằng machine translation từ bản đầu.
2. **Storage chọn author translation thay vì concatenation:** code cũ giả định post chỉ có một message, tối đa một ngôn ngữ. Concatenation để mọi bản trên một TAO object kèm metadata khoảng ký tự, nên sửa post phải theo dõi khoảng ký tự qua mọi bộ ký tự. Author translation giữ bản đầu trên post object, mỗi ngôn ngữ thêm là một TAO object riêng, nên sửa mọi bản cùng lúc dễ hơn.
3. **Interface chung tách storage khỏi validation,** để bản dịch đi qua validation và processing như một post. Một phần metadata được cache trên post gốc để render nhanh hơn.
4. **Integration test cho từng loại post** vì mỗi loại (status, ảnh, video, share) có thể đi code path khác trong codebase đổi liên tục.
5. **Server chọn bản để hiện lúc tải feed:** dựa vào ngôn ngữ ưa thích, locale và ngôn ngữ người xem hay đăng (naive Bayes classifier); không khớp thì hiện bản đầu kèm "See Translation". Client native chỉ nhận message đã chọn.

## Vì sao
- Chọn ở server cho trải nghiệm giống nhau trên mọi platform mà không sửa app native, lặp nhanh hơn vì user nâng cấp app chậm, và chạy cả trên app cũ.
- Cái giá: mỗi author translation phải qua validation và processing như một post, nên phải dựng interface chung tách storage khỏi validation; thêm integration test cho từng loại post vì mỗi loại có thể chạy code path khác.

## Bài học cho SWE
- Khi dữ liệu vốn giả định "một giá trị" phải chứa nhiều biến thể thì lưu mỗi biến thể thành object riêng thay vì nối chuỗi kèm offset (vì sửa theo khoảng ký tự rất rối khi có đủ loại bộ ký tự).
- Khi logic chọn nội dung còn đổi thường xuyên thì đặt ở server (vì không phải chờ user nâng cấp app).

## Liên quan
- [[chon-database-theo-workload]] · [[kien-truc-frontend]]
- [[meta-2013-tao]] · [[meta-2016-facebook-lite]]
