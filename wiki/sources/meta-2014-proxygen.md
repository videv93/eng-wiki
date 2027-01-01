---
type: "source"
company: "Meta"
year: 2014
year_note: "Ngày đăng 2014-11-05 (trong URL); Proxygen bắt đầu và nhận traffic production từ 2011. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 63)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2014/11/05/production-engineering/introducing-proxygen-facebook-s-c-http-framework/"
tags: "Proxygen, HTTP framework, C++, Reverse proxy, Load balancer, SPDY, HTTP/2, HPACK, Session/codec/transaction/handler, Folly, Thrift, epoll"
concepts: ["nen-tang-noi-bo-cho-service", "transport-protocol"]
fulltext: true
---
# Introducing Proxygen, Facebook's C++ HTTP framework (2014)

**[[meta]] · 2014 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2014/11/05/production-engineering/introducing-proxygen-facebook-s-c-http-framework/)

> Số liệu là "theo Facebook", năm 2014. Bài công bố open source; phần giữ lại ở đây là lý do tự viết HTTP stack và kiến trúc.

## Bối cảnh
- Proxygen bắt đầu năm 2011 như một thư viện để dựng reverse-proxy load balancer HTTP(S). Lúc đó đã có Apache, nginx, HAProxy, Varnish, nhưng Facebook chọn tự viết.
- Theo bài, Facebook đã thử làm cho các stack có sẵn chạy được, và một số chạy được khá lâu; nhưng vận hành một hạ tầng HTTP rất lớn dựng trên nhiều workaround cuối cùng không scale nữa.

## Thay đổi chính
- **Tự viết HTTP stack vì bốn lý do:**
  - Tích hợp: quản trị bằng Thrift, đo bằng ODS, nên ít overhead vận hành.
  - Tái dùng code: hơn một chục hệ nội bộ dựng trên lõi Proxygen (một phần Haystack, HHVM, HTTP load balancer, một phần hạ tầng mobile); thêm HTTP/2 một lần là mọi hệ có.
  - Scale: lý do workaround ở trên.
  - Feature khó gắn vào dự án khác: SPDY, WebSockets, keep-alive, TLS false start, thuật toán load scheduling riêng của Facebook.
- **Lõi HTTP chia bốn phần:** mỗi connection có một session; session có một codec theo protocol để serialize và deserialize message; session map từng message vào một transaction; người dùng thư viện viết handler nhận callback của một transaction. Nhờ vậy SPDY và HTTP/2 (multiplexing) không phải nhân đôi code.
- Dùng C++ mới (move semantics để tránh copy buffer và header), Folly, Thrift, non-blocking IO trên epoll. Team lõi ba tới bốn người từ 2011; mốc: SPDY/2 năm 2012, SPDY/3 năm 2013, SPDY/3.1 xong năm 2014, bắt đầu HTTP/2.

## Vì sao
- Stack nội bộ cho phép thử nghiệm nhanh trong production: Facebook cài HPACK trên SPDY, đẩy đồng thời ra mobile client và server khi chưa có client HTTP/2 nào và spec còn đang đổi, rồi đo hiệu quả thật.
- Cái giá theo bài: HTTP server đi kèm ưu tiên dễ dùng hơn hiệu năng tối đa; filter model dễ ghép và unit test nhưng tạo allocation không hợp ứng dụng cần hiệu năng cao nhất.

## Bài học cho SWE
- Khi hạ tầng HTTP lớn phải sống bằng nhiều workaround trên phần mềm có sẵn thì cân nhắc một lõi riêng có tách codec khỏi session và transaction, vì protocol mới khi đó chỉ cần một codec mới.

## Liên quan
- [[nen-tang-noi-bo-cho-service]]
- [[transport-protocol]]
- [[meta-2020-quic]] · [[meta-2009-haystack-luu-tru-anh]]
