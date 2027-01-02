---
type: "source"
company: "Meta"
year: 2018
year_note: "Ngày đăng 2018-08-06 (trong URL), trước khi RFC 8446 được công bố. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 64)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2018/08/06/security/fizz/"
tags: "Fizz, TLS 1.3, 0-RTT, Early data, Replay cache, Zero protocol, Async I/O, Futures, Scatter/gather I/O, State machine, C++14, Middlebox, QUIC, mvfst"
concepts: ["bao-mat-ha-tang-va-secret", "batching-va-round-trip", "transport-protocol"]
fulltext: true
---
# Deploying TLS 1.3 at scale with Fizz, a performant open source TLS library (2018)

**[[meta]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2018/08/06/security/fizz/)

> Số liệu là "theo Facebook", năm 2018.

## Bối cảnh
- Facebook đã chạy Zero protocol, một protocol riêng để thử kết nối bảo mật 0-RTT, và cùng IETF chuẩn hoá TLS 1.3 nhiều năm. TLS 1.3 mã hoá cả handshake, đổi cách derive key và có 0-RTT resumption.
- Để thay Zero protocol bằng chuẩn, Facebook viết Fizz, một TLS library C++14, và deploy vào mobile app, Proxygen, load balancer, service nội bộ và thư viện QUIC mvfst.

## Thay đổi chính
- **Async mặc định:** mọi callback (thao tác certificate, giải mã ticket) có thể trả future, nên server gọi service ở nơi khác giữa handshake mà không chặn các handshake khác. Lý do: key ký certificate thường nằm ở một service bảo mật xa load balancer.
- **Zero copy:** mọi API nhận scatter/gather, Fizz mã hoá tại chỗ trên các chunk của ứng dụng, thay vì bắt ứng dụng copy vào một vùng nhớ liền mạch như nhiều library khác.
- **State machine tường minh, kiểm khi compile:** transition định nghĩa ở một chỗ; handler gọi transition không có trong state machine thì không compile được (variadic template và variant của C++).
- **Early data có kiểm soát:**
  1. **Client** chỉ gửi các request trong allowlist dưới dạng 0-RTT.
  2. **Replay cache** cạnh load balancer phát hiện và từ chối data bị replay.
  3. **Server** quên key thì từ chối early data; Fizz cho retry trong suốt hoặc để ứng dụng đổi data khi retry.
  4. **Client** fallback về handshake 1-RTT nếu 0-RTT thất bại lặp lại.

## Vì sao
- Lỗ hổng TLS trước đây nhiều lần do state machine sai: lỗi CCS injection buộc OpenSSL dùng key đoán được dù protocol vẫn an toàn. Handler tự gọi transition dễ lệch khỏi state machine, nên Fizz chuyển kiểm tra đó sang compile time.
- Early data cắt latency nhất ở lúc mở app khi chưa có connection để dùng lại. Cái giá theo bài: attacker có thể replay early data, nên chỉ request trong allowlist được gửi sớm, và phải chạy replay cache cạnh load balancer.
- Middlebox không chịu được thay đổi protocol làm handshake các bản nháp đầu thất bại nhiều ở vài vùng. Cùng Firefox và Chrome, Facebook làm phần đầu handshake TLS 1.3 trông giống resumption TLS 1.2, sau đó deploy được mà không cần fallback về TLS 1.2. Với early data, ClientHello được gửi trong một TCP packet riêng.
- Kết quả: hơn 50% traffic internet của Facebook dùng TLS 1.3, hàng triệu handshake mỗi giây; benchmark tổng hợp trên load balancer cho throughput cao hơn khoảng 10% so với stack trước.

## Bài học cho SWE
- Khi protocol có state machine phức tạp và lỗi state là lỗi bảo mật, mã hoá các transition hợp lệ vào type system, vì lỗi bị bắt lúc compile thay vì trong production.
- Khi bật 0-RTT hay bất cứ thứ gì có thể bị replay, giới hạn nó vào request an toàn khi chạy hai lần và đặt replay cache, vì protocol không tự chống replay cho bạn.

## Liên quan
- [[transport-protocol]]
- [[bao-mat-ha-tang-va-secret]] · [[batching-va-round-trip]]
- [[meta-2014-proxygen]] · [[meta-2020-quic]] · [[meta-2018-katran-l4-load-balancer]]
