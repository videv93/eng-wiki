---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-07-27 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 72, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2015/07/27/networking-traffic/linux-ipv6-improvement-routing-cache-on-demand/"
tags: "Linux kernel, IPv6, Routing cache, PMTU, Garbage collection, Writer lock, Per-CPU, Proxygen"
concepts: ["cache-va-invalidation"]
fulltext: true
---
# Linux IPv6 improvement: Routing cache on demand (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2015/07/27/networking-traffic/linux-ipv6-improvement-routing-cache-on-demand/)

> Số liệu là theo Facebook, 2015. Trước đó: [[meta-2012-ipv6-launch-network]].

## Bối cảnh
- Linux tạo một routing cache `/128` cho mỗi peer, phòng khi phải cập nhật PMTU (ICMPv6 too-big). Một triệu peer là một triệu entry: GC chạy dày, `ip -6 r show` tốn CPU, sau restart kết nối mới dồn vào writer lock của tree.

## Thay đổi chính
- **Tạo routing cache khi cần:** peer có PMTU mặc định dùng chung route gateway; patch đã vào kernel upstream.
- Route gateway có entry riêng mỗi CPU để tránh cache bouncing; phải kiểm TCP, UDP, IPsec, IPIP vốn giả định next-hop là `/128`.
- Kết quả: mỗi lần GC dọn khoảng 500 thay vì 200K entry; udpflood không chậm đi, tăng khoảng 6% ở bài 40 process. TCP_CRR của IPv6 vẫn chậm hơn IPv4 khoảng 10%.

## Vì sao
- Trên một edge server chạy Proxygen, 300K routing cache chỉ có 1K mang MTU khác mặc định: gần như mọi entry được tạo vô ích.

## Bài học cho SWE
- Khi cache tạo entry cho mọi key chỉ để phòng trường hợp hiếm, tạo khi trường hợp đó xảy ra, vì entry không dùng vẫn tốn GC và lock.
- Khi gộp nhiều entry thành một entry dùng chung, kiểm tranh chấp giữa các CPU, vì cấu trúc chung nóng có thể ăn mất phần lợi.

## Liên quan
- [[cache-va-invalidation]]
- [[meta-2012-ipv6-launch-network]] · [[meta-2014-proxygen]]
