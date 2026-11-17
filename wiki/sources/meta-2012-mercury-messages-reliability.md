---
type: "source"
company: "Meta"
year: 2012
year_note: "Ngày đăng 2012-08-22 (trong URL), ngày rollout giao diện messages mới. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 70, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2012/08/22/developer-tools/under-the-hood-improving-messages/"
tags: "Mercury project, Chat, JavaScript module system, CommonJS, Unit test, Functional style, Continuation, Incremental loading"
concepts: ["kien-truc-frontend", "realtime-va-fan-out"]
fulltext: true
---
# Under the hood: Improving messages (2012)

**[[meta]] · 2012 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2012/08/22/developer-tools/under-the-hood-improving-messages/)

> Theo Facebook, 2012. Phần client JavaScript của messages; back end ở [[meta-2011-messages-back-end]].

## Bối cảnh
- Chat và messages nằm trong trang web nên phải tin cậy mà vẫn tải nhanh, tải dần. Lỗi: mất kết nối, đếm tin sai, mất tin, lặp tin. "Mercury project" thay bản cài đặt chat và jewel messages bằng bản tin cậy hơn.

## Thay đổi chính
- **Module system:** hệ cũ khai báo "provides/requires" chỉ hứa cả hai file có mặt khi document ready, không đảm bảo thứ tự, không đảm bảo chạy một lần, mọi thứ ở global scope. Mercury chuyển sang hệ giống CommonJS: mỗi file một module, chỉ evaluate khi các module phụ thuộc đã định nghĩa.
- **Test:** coverage trên 85%; team chỉ nhận patch kèm thay đổi unit test; framework test của mercury lan ra toàn Facebook.
- **Functional thay OOP:** domain object là dữ liệu thuần trả về qua continuation (`Threads.get(id, cb)` rồi `Participants.getNames(ids, cb)`), thay vì object có method và event `load`.

## Vì sao
- Code có thể chạy đúng khi file tình cờ được evaluate theo thứ tự giả định; do cách đóng gói script, lỗi hay chạy được trên máy dev rồi hỏng trên production, nên regression lọt tới user.
- Tin nhắn có thể tới trước khi biết tên người gửi. Truyền dữ liệu thuần qua continuation làm cache trở nên đơn giản và cho khởi tạo với cập nhật dùng chung một code path, nên mọi thứ cập nhật tăng dần được.
- Kết quả theo bài: từ khi ship mercury chat, rất ít regression khi thêm tính năng và đổi kiến trúc. Bài không nêu số đo reliability.

## Bài học cho SWE
- Khi lỗi chỉ xuất hiện trên production do thứ tự load script, dùng module system có thứ tự evaluate rõ ràng, vì thứ tự ngẫu nhiên trên máy dev che mất lỗi.
- Khi dữ liệu realtime đến không theo thứ tự, cho khởi tạo và cập nhật đi chung một code path, vì dữ liệu ban đầu không còn cần xử lý riêng.

## Liên quan
- [[kien-truc-frontend]] · [[realtime-va-fan-out]]
- [[meta-2011-messages-back-end]] · [[meta-2012-messenger-for-windows]]
