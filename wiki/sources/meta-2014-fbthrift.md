---
type: "source"
company: "Facebook"
year: 2014
year_note: "Bài đăng 20/2/2014, theo đường dẫn trên blog kỹ thuật."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://code.facebook.com/posts/1468950976659943/"
tags: "Thrift, fbthrift, RPC, Head-of-line blocking, Memory allocator"
concepts: ["rpc-va-schema-evolution"]
fulltext: true
---
# fbthrift: trả lời không theo thứ tự, và một chỗ để nhét tính năng mới (Facebook, 2014)

**[[meta]] · 2014 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://code.facebook.com/posts/1468950976659943/)

> Số liệu là theo Facebook, 2014.

## Bối cảnh
Facebook tạo Thrift năm 2006 cho service viết bằng nhiều ngôn ngữ, open source năm 2007. Tới 2014 có hơn 100 service production dùng nó.

Hai vấn đề lộ ra khi service bắt đầu gọi service:
- Response phải về đúng thứ tự, nên request chậm chặn request sau.
- Mỗi team tự viết lại phần nén, xác thực và bộ đếm.

## Thay đổi chính
**Trả lời không theo thứ tự.** Bản cũ dùng chung một buffer cho mọi request. Bản mới xin buffer mới cho từng request rồi nối lại. Mọi buffer cùng cỡ nên phần lớn lấy được từ cache theo thread của JEMalloc, nhanh ngang việc dùng lại buffer.

**THeader.** Mỗi request mang header, giống HTTP. Service bật nén hay đổi timeout mà không sửa thư viện lõi, và vẫn nói chuyện được với transport cũ. Request giữa hai data center được nén, trong cùng rack thì không.

Một số service chuyển sang code sinh kiểu mới giảm latency tới 50%.

## Cái giá
Phải viết lại mọi protocol của Thrift. Bản nội bộ cũng thành một nhánh riêng, tách khỏi Apache Thrift.

## Bài học cho SWE
- Khi thiết kế RPC thì chừa chỗ cho metadata theo request (vì nhu cầu nén, xác thực, tracing của mỗi service một khác).
- Khi một kết nối mang nhiều request thì cho trả lời lệch thứ tự (vì một request chậm sẽ chặn cả hàng).

## Liên quan
- [[rpc-va-schema-evolution]]
- [[meta-2022-tulip]] (Thrift làm định dạng dữ liệu) · [[dropbox-2019-courier-grpc]]
