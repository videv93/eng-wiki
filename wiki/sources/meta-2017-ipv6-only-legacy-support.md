---
type: "source"
company: "Meta"
year: 2017
year_note: "Ngày đăng 2017-01-17 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 75, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2017/01/17/production-engineering/legacy-support-on-ipv6-only-infra/"
tags: "IPv6, IPv4, IPv6-only, Dual-stack, L4LB, L7LB, Proxygen, ExaBGP, BGP, IPVS, Netlink, gnlpy, IP tunnel, Direct server return, Link-local"
concepts: ["migration-khong-downtime"]
fulltext: true
---
# Legacy support on IPv6-only infra (2017)

**[[meta]] · 2017 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2017/01/17/production-engineering/legacy-support-on-ipv6-only-infra/)

> Theo Facebook, 2017. Bài trước về IPv6: [[meta-2012-ipv6-launch-network]], [[meta-2015-linux-ipv6-routing-cache]].

## Bối cảnh
- Lúc viết bài, 99% traffic nội bộ của Facebook là IPv6 và một nửa số cluster là IPv6-only, nhưng chỉ 15% người dùng có IPv6.
- Request đi qua chuỗi load balancer đóng vai proxy, nên chỉ cần giữ một phần IPv4 ở đó.

## Thay đổi chính
1. **L4LB (shiv) quảng bá VIP qua ExaBGP với next-hop là IPv4 link-local**, vì server không có IPv4 routable.
2. **L4LB bọc IPv4 trong tunnel IPv6** tới L7LB (Proxygen) ở rack khác. Tool dựng IPVS cũ không hỗ trợ tunnel trộn version, nên Facebook viết gnlpy (open-source) cấu hình IPVS qua Netlink.
3. **L7LB decapsulate bằng kernel module riêng** (module mặc định của Linux chỉ gỡ tunnel cùng version), rồi trả lời thẳng client bằng DSR qua IPv4 default gateway và link-local.

## Vì sao
- IPv4 dừng ở load balancer, nên phía sau vẫn IPv6-only. Rollout xong cuối 2015, cluster IPv6-only phục vụ IPv4 trong suốt và sau này tắt được dễ dàng.
- Bài không nêu cái giá hay latency của đường này, ngoài việc tự viết gnlpy và kernel module.

## Bài học cho SWE
- Khi data center đã IPv6-only mà phần lớn user còn IPv4 thì giữ IPv4 ở load balancer đóng vai proxy (vì nhờ đó mọi thứ phía sau vẫn IPv6-only).

## Liên quan
- [[migration-khong-downtime]]
- [[meta-2012-ipv6-launch-network]] · [[meta-2015-linux-ipv6-routing-cache]] · [[meta-2018-katran-l4-load-balancer]] · [[meta-2014-proxygen]]
