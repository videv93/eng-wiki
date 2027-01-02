---
type: "source"
company: "Uber"
year: 2019
year_note: "Ngày đăng 2019-05-14 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://www.uber.com/us/en/blog/employing-quic-protocol/"
tags: "QUIC, TCP, Cronet, Head-of-line blocking, Tail latency, Mobile"
concepts: ["transport-protocol", "he-thong-do-tre-thap", "cdn-va-edge", "timeout-va-tail-latency"]
fulltext: true
---
# Đưa QUIC vào app để bớt tail latency trên sóng di động (Uber, 2019)

**[[uber]] · 2019 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.uber.com/us/en/blog/employing-quic-protocol/)

> Theo Uber, 2019.

## Bối cảnh
App của Uber chạy gần như hoàn toàn qua sóng di động. Tail latency của HTTPS cao ở mọi nơi, kể cả Mỹ và Anh. Trước khi đổi giao thức, Uber kiểm xem TCP có phải thủ phạm không: bắt packet một tuần ở edge với traffic từ Ấn Độ, và đưa máy chạy app đo cho nhân viên ở đó.

| Đo được | Giá trị |
|---|---|
| RTT p50 / p99 | 350 ms / 2.300 ms |
| Kết nối mất ít nhất một packet | 45% |
| Thời gian gửi lại p50 / p99 | 1 giây / 28 giây |

TCP chờ lâu mới gửi lại, nên một packet rớt khiến request phải đợi cỡ giây.

## Những cách đã loại
- **PoP gần user:** không giúp nhiều, vì phần lớn RTT và mất packet nằm ở chặng sóng di động.
- **Chỉnh TCP:** edge chạy nhiều bản OS nên khó làm đồng loạt; trên máy user thì không có quyền.
- **Giao thức UDP cho video:** thiếu bảo mật chuẩn.

## Đưa QUIC vào app
1. **App** dùng thư viện Cronet, cài bên dưới API sẵn có (OkHttp trên Android, `NSURLProtocol` trên iOS), nên code gọi network không phải sửa.
2. **Load balancer của Google Cloud** gửi header `alt-svc` để báo có QUIC; request sau sẽ dùng nó.
3. Sau load balancer, request đi tiếp bằng HTTP/2 trên TCP.

Cronet không nạp được thì app quay về OkHttp.

## Lợi bao nhiêu còn tuỳ so với gì
| So sánh | Latency bớt |
|---|---|
| Thử ở Delhi, TCP kết thúc tại NGINX | 50%, từ p50 tới p99 |
| Lần hai, cả hai kết thúc tại PoP của Google | 10–30% ở tail |
| Production, rider và driver app | 10–30% ở tail |

Khi TCP được kết thúc gần user và chỉnh tốt, nó nhanh lên nhiều và khoảng cách thu hẹp. Proxy QUIC tự viết ở xa hơn 50 ms vẫn cho lợi ích gần bằng, nên theo Uber bottleneck là chặng sóng cuối cùng.

## Cái giá
Khoảng 80% session dùng QUIC cho mọi request, 15% lẫn cả hai. Uber đoán Cronet quay về TCP khi timeout, vì không phân biệt được UDP bị chặn với sóng yếu.

## Bài học cho SWE
- Khi nghi giao thức thì đo ở mức packet trước (vì số gửi lại mới cho biết TCP có phải nguyên nhân).
- Khi so giao thức mới với cũ thì chỉnh cả bên cũ cho tốt (vì 50% của Uber còn 10–30% khi TCP có PoP gần).
- Khi thay network stack trong app thì cài dưới API cũ (vì team khác không phải sửa code).

## Liên quan
- [[transport-protocol]]
- [[timeout-va-tail-latency]]
- [[he-thong-do-tre-thap]] · [[cdn-va-edge]]
- [[uber-2022-push-platform-grpc]] · [[meta-2020-quic]] · [[dropbox-2023-http3-search]]
