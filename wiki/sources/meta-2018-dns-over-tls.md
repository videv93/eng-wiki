---
type: "source"
company: "Meta"
year: 2018
year_note: "Ngày đăng 2018-12-21 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 76, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "6. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2018/12/21/security/dns-over-tls/"
tags: "DNS over TLS, DoT, Cloudflare 1.1.1.1, TLS session resumption, UDP, p99, DPRIVE, Authoritative name server"
concepts: ["ma-hoa-dau-cuoi-va-quyen-rieng-tu", "he-thong-do-tre-thap", "dns-va-network"]
fulltext: true
---
# DNS over TLS giữa resolver và name server của Facebook (2018)

**[[meta]] · 2018 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2018/12/21/security/dns-over-tls/)

> Theo Facebook, 2018. Pilot phối hợp với Cloudflare DNS.

## Bối cảnh
- DNSSEC (2010) xác thực message DNS nhưng request và answer vẫn cleartext. DoT (RFC 7858, 2016) mã hoá đoạn từ thiết bị người dùng tới resolver (như Cloudflare 1.1.1.1), còn đoạn từ resolver tới authoritative name server vẫn cleartext; tháng 5/2018 nhóm DPRIVE của IETF được giao mã hoá đoạn này.

## Thay đổi chính
Facebook chạy pilot vài tháng, bật DoT giữa recursive resolver 1.1.1.1 và authoritative name server của Facebook:
1. Resolver mở kết nối TLS tới name server, thay vì gửi UDP fire-and-forget.
2. Kết nối được dùng lại cho nhiều request và dùng TLS session resumption.
3. Facebook đo latency và overhead trên traffic production.

## Vì sao
- Chạy trên traffic production để thấy vấn đề khi chuyển từ UDP sang giao thức có kết nối mà lúc thiết kế giao thức chưa thấy.
- Latency p99 giữa Cloudflare DNS và name server của Facebook ngang baseline UDP vì chi phí thiết lập kết nối chia đều qua nhiều request. Khi chưa dùng session resumption và mỗi kết nối ít request, latency từ p95 trở lên bị ảnh hưởng.
- Cái giá: kết nối đầu tiên thêm latency. Bài nói TLS 1.3 và TCP Fast Open có thể giảm tiếp; bài không nêu overhead CPU.

## Bài học cho SWE
- Khi chuyển từ UDP sang giao thức có kết nối và mã hoá thì tái dùng kết nối và bật session resumption (vì p99 không tăng khi chi phí thiết lập chia đều).

## Liên quan
- [[dns-va-network]]
- [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]] · [[he-thong-do-tre-thap]]
