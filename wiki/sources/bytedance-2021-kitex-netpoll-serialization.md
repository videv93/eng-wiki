---
type: "source"
company: "ByteDance"
year: 2021
year_note: "Bài đăng 23/9/2021, theo đường dẫn."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.cloudwego.io/blog/2021/09/23/performance-optimization-on-kitex/"
tags: "Kitex, Netpoll, epoll, Thrift, Serialization, Zero-copy, SIMD"
concepts: ["rpc-va-schema-evolution", "he-thong-do-tre-thap"]
fulltext: true
---
# Kitex: nhường goroutine đúng lúc, và tính trước kích thước message (ByteDance, 2021)

**[[bytedance]] · 2021 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://www.cloudwego.io/blog/2021/09/23/performance-optimization-on-kitex/)

> Số liệu là theo ByteDance; phần serialize đo trên máy cá nhân với Go 1.13.

## Bối cảnh
Kitex là framework RPC viết bằng Go, lúc đó có khoảng 8.000 service nội bộ dùng. Nó chạy trên thư viện network tự viết là Netpoll, và chủ yếu nói Thrift dạng Binary.

## Network: trung bình thấp mà TP99 cao
Vòng lặp chờ event gọi `epoll_wait`. Chờ vô hạn thì mỗi lần gọi chậm hơn; không chờ thì đốt CPU khi rảnh. Đổi qua lại giữa hai chế độ chỉ tiết kiệm được khoảng 50 ns, không đáng kể.

Phần lợi thật nằm ở scheduler của Go. Khi không có event, vòng lặp gọi lại `epoll_wait`, bị chặn, rồi mới bị đổi ra một cách bị động. Thêm một dòng **chủ động nhường** (`runtime.Gosched`) trước đó: throughput tăng 12%, TP99 giảm 64%.

## Serialize: chỉ được đổi thời gian, không đổi định dạng
Hàng nghìn service đang nói Thrift Binary, nên không thể nén hay đổi cách mã hoá. Còn lại là giảm số lần cấp phát và copy:
1. Tính tổng kích thước message trước, xin bộ nhớ **một lần**, rồi ghi thẳng vào đó.
2. Chuỗi và khối binary lớn thì chèn vào danh sách buffer thay vì copy.
3. Danh sách số nguyên mã hoá bằng SIMD.

Với message 6 MB, ghi nhanh hơn 77%, số lần cấp phát từ 3.350 xuống 10; đọc nhanh hơn khoảng 53%.

Tăng mức inline của trình biên dịch lên cao nhất thì không giúp gì.

## Bỏ hẳn bước serialize thì sao
Họ thử kiểu Cap'n Proto: đọc ghi thẳng trên buffer, vẫn giữ định dạng Thrift. Với message từ 4 KB thì phần lớn các cỡ nhanh hơn, tối đa 40%. Dưới mức đó lại **chậm hơn** khoảng 15%.

## Cái giá
Code sinh ra phức tạp hơn và dùng `unsafe`: slice tạo từ string mà ghi vào thì hành vi không xác định.

## Bài học cho SWE
- Khi trung bình đẹp mà TP99 xấu thì xem scheduler trước khi tối ưu từng lệnh gọi (vì 50 ns mỗi lệnh không giải thích được long tail).
- Khi không đổi được wire format thì tính trước kích thước (vì phần tốn là cấp phát và copy).

## Liên quan
- [[rpc-va-schema-evolution]] · [[he-thong-do-tre-thap]]
- [[bytedance-2024-kitex-performance]] (phần tiếp) · [[bytedance-2022-kitex-thong-nhat-open-source]] · [[vitess-2021-protobuf-generator-go]]
