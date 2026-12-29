---
type: "source"
company: "Notion"
year: 2024
year_note: "Ngày đăng 2024-07-10 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.notion.com/blog/how-we-sped-up-notion-in-the-browser-with-wasm-sqlite"
tags: "WASM, SQLite, OPFS, SharedWorker, Browser cache"
concepts: ["embedded-database-va-local-first", "kien-truc-frontend"]
fulltext: true
---
# SQLite trong trình duyệt của Notion: nhiều tab, một người ghi (Notion, 2024)

**[[notion]] · 2024 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.notion.com/blog/how-we-sped-up-notion-in-the-browser-with-wasm-sqlite)

> Theo Notion, 2024.

## Bối cảnh
App desktop của Notion nhanh lên nhờ cache bằng SQLite. Muốn làm vậy trên web phải chạy SQLite bằng WASM và ghi vào OPFS, vùng file riêng của trang web.

## Dữ liệu bị hỏng
Bản đầu cho **mỗi tab một worker** cùng ghi một file. Khi thử trên một phần nhỏ người dùng, có người thấy bình luận gắn nhầm tên đồng nghiệp. File SQLite của họ có nhiều dòng trùng ID mà khác nội dung. Notion cho rằng OPFS gần như không điều phối khi nhiều tab cùng ghi. Thêm lock và chỉ cho tab đang xem được ghi làm lỗi giảm, nhưng chưa đủ.

App desktop không bị, vì ở đó chỉ một process ghi.

## Hai biến thể, đều thiếu
- Biến thể thứ nhất cần trang web được cô lập nguồn gốc, tức mọi script bên thứ ba phải đổi header.
- Biến thể thứ hai chạy trên mọi trình duyệt lớn nhưng **chỉ mở được ở một tab**.

## Thay đổi chính
1. Tab gửi query tới một SharedWorker chung.
2. SharedWorker chuyển query tới worker của tab đang được chọn, nơi duy nhất mở file.
3. Mỗi tab giữ một Web Lock; lock mất nghĩa là tab đã đóng, và SharedWorker chọn tab khác.

Với cách này họ dùng được biến thể thứ hai.

## Hai chỗ chậm đi
- Tải library vài trăm KB làm **lần mở đầu tiên** chậm hơn. Họ cho tải nền và chấp nhận trang đầu không dùng cache.
- Máy có đĩa chậm, như điện thoại Android cũ, thì p95 xấu đi. Họ gửi song song hai yêu cầu tới SQLite và API, bên nào về trước thì dùng.

## Kết quả
Chuyển trang nhanh hơn 20%, ở Ấn Độ là 33%, và không còn lỗi hỏng file.

## Cái giá
Cache không giúp lần mở đầu tiên. Mỗi lần đọc có thể tốn thêm một lời gọi API bị bỏ đi.

## Bài học cho SWE
- Khi nhiều tab dùng chung một file thì để đúng một nơi ghi (vì lock từng phần chỉ làm lỗi hiếm hơn).
- Khi thêm cache trên đĩa của client thì xem p95, đừng chỉ xem trung vị (vì đĩa của người dùng có thể chậm hơn network).

## Liên quan
- [[embedded-database-va-local-first]] · [[kien-truc-frontend]]
- [[notion-2025-offline-mode]] (biến cache này thành kho offline)
