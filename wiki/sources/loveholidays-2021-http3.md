---
type: "source"
company: "loveholidays"
year: 2021
year_note: "Ngày đăng 2021-12-03 (`datePublished`); nội dung có vẻ viết từ trước đó, khi HTTP/3 còn là draft và Safari 14 chưa bật mặc định."
stage: "2. Tăng trưởng"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://tech.loveholidays.com/making-loveholidays-18-faster-with-http-3-1860879528a7"
tags: "HTTP/3, Fastly, TTFB, LCP, Safari, alt-svc"
concepts: ["transport-protocol", "kien-truc-frontend", "cdn-va-edge"]
fulltext: true
---
# Bật HTTP/3 ở CDN: TTFB bớt 18%, trang chỉ nhanh thêm 1–2% (loveholidays, 2021)

**[[loveholidays]] · 2021 · 2. Tăng trưởng · Độ khó: Dễ** — [bài gốc](https://tech.loveholidays.com/making-loveholidays-18-faster-with-http-3-1860879528a7)

> Theo loveholidays, 2021. So user có HTTP/3 với user HTTP/2, không chia ngẫu nhiên.

## Bối cảnh
loveholidays được Fastly cho dùng thử HTTP/3, bật từ ngày 30/7. Log CDN đưa vào BigQuery để so hai nhóm, chỉ tính trang chính, bỏ file tĩnh.

## Ít user nhận được hơn dự tính
Chỉ khoảng **18%** user dùng HTTP/3, vì hai lý do:

- **Lần tải đầu luôn là HTTP/2.** Server báo có HTTP/3 qua header `alt-svc`, trình duyệt chỉ dùng từ trang thứ hai.
- **Safari chưa bật mặc định**, mà user mobile ở Anh phần lớn dùng iOS. 78% request HTTP/3 đến từ Chrome.

## Kết quả
| Metric | HTTP/3 so với HTTP/2 |
|---|---|
| TTFB (p75) | Nhanh hơn 18% |
| LCP | Tốt hơn khoảng 1–2% |
| Time to interactive | Gần như y nguyên |

## Vì sao
HTTP/3 rút ngắn bước bắt tay, nên lợi ích nằm ở byte đầu tiên. Time to interactive thì phụ thuộc vào lượng JavaScript của trang, giao thức không giúp được.

Tác giả lưu ý số liệu còn chỗ lạ: 8,3% request HTTP/3 đến từ Safari, dù trình duyệt này chưa bật sẵn.

## Bài học cho SWE
- Khi ước tính lợi ích của HTTP/3 thì nhân với tỉ lệ user nhận được nó (vì trang đầu và trình duyệt chưa hỗ trợ không hưởng gì).
- Khi TTFB tốt lên thì vẫn đo LCP và time to interactive (vì phần JavaScript không đổi theo giao thức).

## Liên quan
- [[transport-protocol]]
- [[kien-truc-frontend]] · [[cdn-va-edge]]
- [[loveholidays-2021-log-fastly-loki]] · [[dropbox-2023-http3-search]]
