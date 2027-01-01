---
type: "source"
company: "Zalando"
year: 2024
year_note: "Ngày đăng 2024-06-18 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://engineering.zalando.com/posts/2024/06/next-level-customer-experience-with-http3-traffic-engineering.html"
tags: "HTTP/3, QUIC, CloudFront, Congestion control, 5G, MTU"
concepts: ["transport-protocol", "cdn-va-edge"]
fulltext: true
---
# HTTP/3 cho toàn bộ media, và những gì nó chưa giải (Zalando, 2024)

**[[zalando]] · 2024 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.zalando.com/posts/2024/06/next-level-customer-experience-with-http3-traffic-engineering.html)

> Theo Zalando, 2024.

## Bối cảnh
Zalando muốn khách châu Âu tải media nhanh hơn. Theo họ, hạ tầng nhà mạng sẽ không đổi nhiều trong 3–5 năm, nên chỗ sửa được là **giao thức**.

Một request HTTP/2 "lạnh" cần 5–6 round-trip (DNS, TCP, TLS, HTTP). HTTP/3 cần 3, vì QUIC gộp bước TCP và TLS.

## Kết quả sau khi bật
Zalando dùng HTTP/3 cho toàn bộ media, qua edge của CloudFront:

| | |
|---|---|
| User sang HTTP/3 | 36,6% |
| User còn ở HTTP/2 | 61,6% |
| User lùi về HTTP/1 | 1,8% |
| Latency trung bình | Từ hai chữ số xuống một chữ số, bớt khoảng 94% |
| Latency p99 so với HTTP/2 | Từ bốn chữ số xuống hai chữ số, bớt 96% |

Họ không gặp incident nào do HTTP/3. Bài không nêu đơn vị, cách đo, hay hai nhóm user có giống nhau không.

## Những gì HTTP/3 chưa giải
- **Head-of-line blocking chưa hết hẳn.** Nhiều stream có thể nằm chung một packet; mất packet đó thì các stream này cùng chờ.
- **Tốn bộ nhớ và CPU hơn:** phải giữ dữ liệu tới sai thứ tự, và copy giữa kernel và userspace.
- **Network đối xử khác với UDP:** nhà mạng có luật riêng cho TCP và UDP; firewall và load balancer phải cấu hình lại.
- **MTU tối thiểu 1.280 byte:** đường nào nhỏ hơn thì gặp vấn đề.
- **Congestion control vẫn là bài toán mở.** Trên 5G, packet rớt do nhiễu sóng bị NewReno và CUBIC hiểu nhầm là nghẽn. Theo bài, chỉ BBR giữ được RTT thấp trong các tình huống đó.

QUIC dời congestion control từ kernel lên userspace, tức là từ hãng làm network và hệ điều hành sang hãng làm trình duyệt. Theo Zalando, nhờ vậy dễ thử cái mới hơn, kể cả dùng reinforcement learning.

## Bài học cho SWE
- Khi bật HTTP/3 thì giữ HTTP/2 chạy tốt (vì sau khi bật, hơn 60% user vẫn ở đó).
- Khi dùng HTTP/3 cho nhiều request song song thì tự đặt thứ tự ưu tiên (vì các stream vẫn có thể chung packet và cùng bị chặn).

## Liên quan
- [[transport-protocol]]
- [[cdn-va-edge]]
- [[loveholidays-2021-http3]] · [[meta-2020-quic]] · [[meta-2024-optimizing-rtc-bandwidth-estimation-machine-learning]] (dùng ML để tách nhiễu sóng với nghẽn)
