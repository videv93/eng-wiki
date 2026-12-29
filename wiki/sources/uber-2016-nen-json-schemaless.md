---
type: "source"
company: "Uber"
year: 2016
year_note: "Năm theo bản Wayback sớm nhất (2016-03-10)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.uber.com/us/en/blog/trip-data-squeeze-json-encoding-compression/"
tags: "JSON, MessagePack, zlib, Protocol Buffers, Benchmark"
concepts: ["compression", "chi-phi-ha-tang"]
fulltext: true
---
# Uber chọn cách nén JSON bằng cách thử hết (Uber, 2016)

**[[uber]] · 2016 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://www.uber.com/us/en/blog/trip-data-squeeze-json-encoding-compression/)

> Theo Uber, 2016. Benchmark bằng Python trên 2.219 chuyến ở New York.

## Bối cảnh
Mỗi chuyến đi là một blob JSON khoảng **20 KB**, lưu vào Schemaless, kho chỉ ghi thêm chứ không xoá. Với một triệu chuyến mỗi ngày, đĩa 1 TB đầy sau khoảng một tháng.

## Thay đổi chính
Uber thử 10 cách mã hoá kết hợp ba thuật toán nén, đo cả kích thước lẫn thời gian, rồi loại dần:
1. Lấy JSON nén zlib làm mốc; bỏ mọi cặp lớn hơn hoặc chậm hơn nó.
2. Bỏ các cách mã hoá cần schema.
3. Bỏ thứ chỉ chạy trên Python.
4. So hai cách còn lại theo tốc độ.

Kết quả là **MessagePack với zlib**: nhỏ hơn JSON thô 86%.

## Vì sao không lấy cặp tốt nhất
Protocol Buffers với zlib nhỏ hơn nhiều, chỉ hơn 8% kích thước gốc. Nhưng nó cần schema, mà dữ liệu giữa các service của Uber trước cuối 2014 không có schema chặt, và Schemaless cũng không ép. Dùng nó nghĩa là phải định nghĩa và bắt buộc schema ở kho dữ liệu trước.

## Vài kết quả ngoài dự đoán
- Pickle, cách của riêng Python, còn **lớn hơn** JSON thô.
- Bản Avro thuần Python chậm hơn JSON 32 lần. Đây là chuyện của bản cài đặt, không phải của định dạng.

## Kết quả
Đĩa 1 TB dùng được 347 ngày thay vì 30 ngày.

## Cái giá
Ghi chậm hơn: mã hoá mất 4.231 ms so với 3.260 ms của JSON trên bộ thử. Bù lại đọc nhanh hơn, 715 ms so với 3.275 ms. Dữ liệu lưu xuống không còn đọc bằng mắt được.

## Bài học cho SWE
- Khi chọn định dạng lưu trữ thì đo trên dữ liệu và ngôn ngữ của mình (vì cùng định dạng, chất lượng library chênh hàng chục lần).
- Khi cách nén tốt nhất đòi schema thì tính cả công ép schema (vì đó là việc của mọi team ghi dữ liệu, không chỉ của kho).

## Liên quan
- [[compression]] · [[chi-phi-ha-tang]]
- [[gocardless-2020-nen-pubsub]] (cũng tính tiền trước khi nén)
