---
type: "source"
company: "Dropbox"
year: 2023
year_note: "Ngày đăng 2023-05-16 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://dropbox.tech/frontend/investigating-the-impact-of-http3-on-network-latency-for-search"
tags: "HTTP/3, HTTP/2, 0-RTT, Head-of-line blocking, Tail latency, A/B test"
concepts: ["transport-protocol", "he-thong-do-tre-thap", "thu-nghiem-ab-va-experimentation"]
fulltext: true
---
# HTTP/3 cho search: gần như không đổi ở p50, bớt 21% ở p95 (Dropbox, 2023)

**[[dropbox]] · 2023 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://dropbox.tech/frontend/investigating-the-impact-of-http3-on-network-latency-for-search)

> Theo Dropbox, 2023.

## Bối cảnh
Năm 2022, một lần search trên web mất 400–450 ms (p75), và khoảng một nửa là thời gian đi lại trên network. 40% request đến từ châu Âu và châu Á, nơi latency có thể cao gấp hai và gấp ba Bắc Mỹ. HTTP/3 nghe hợp lý, nhưng Dropbox muốn có số trước khi đầu tư.

## Cách đo để chỉ còn network
Team Traffic dựng một subdomain riêng có HTTP/3, với một endpoint không làm gì, nên thời gian đo được gần như chỉ là network. Trình duyệt của user thật chạy phép thử sau khi search xong, mỗi lần tải trang một lần:

1. Gửi hai request làm nóng, bỏ kết quả. Request đầu luôn là HTTP/2, vì client cần nó để biết server có HTTP/3.
2. Gửi **năm request song song** qua HTTP/2.
3. Gửi năm request song song qua HTTP/3.

Gửi song song vì trang thật làm vậy, và vì đó là chỗ head-of-line blocking lộ ra. Phép thử chạy khoảng hai tuần, 300.000 request HTTP/3 mỗi ngày.

## Kết quả
| | HTTP/3 so với HTTP/2 |
|---|---|
| p50 | −5,6 ms (−4%) |
| p75 | −13 ms (−6%) |
| p90 | −48 ms (−13%) |
| p95 | −146 ms (−21%) |

Châu Á bớt nhiều nhất tính bằng ms: 200 ms ở p95. Tính theo phần trăm thì p95 các vùng như nhau, khoảng 22%.

## Vì sao
TCP giao byte theo đúng thứ tự, nên một packet rớt chặn cả các request không liên quan. HTTP/3 chạy trên UDP, request nào mất packet thì chỉ request đó chờ. Packet hay rớt trên network kém, nên lợi ích dồn về p90 trở lên.

**0-RTT gần như không quan trọng**, vì hầu hết kết nối tới dropbox.com sống lâu.

Lúc viết bài, Dropbox mới dự định dựng HTTP/3 cho production.

## Bài học cho SWE
- Khi đánh giá giao thức mới thì dùng endpoint rỗng và giữ đúng kiểu tải của trang (vì như vậy số đo không lẫn thời gian server mà vẫn lộ lợi ích khi chạy song song).
- Khi đọc kết quả HTTP/3 thì nhìn p90, p95 (vì p50 chỉ nhích vài ms).
- Khi cân nhắc 0-RTT thì xem kết nối sống bao lâu (vì kết nối dài hiếm khi phải bắt tay lại).

## Liên quan
- [[transport-protocol]]
- [[he-thong-do-tre-thap]] · [[thu-nghiem-ab-va-experimentation]]
- [[meta-2020-quic]] · [[uber-2019-quic]] · [[loveholidays-2021-http3]]
