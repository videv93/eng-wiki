---
type: "source"
company: "Meta"
year: 2012
year_note: "Ngày đăng 2012-06-06 (trong URL), ngày World IPv6 Launch; World IPv6 Day chạy thử năm 2011. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 70, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2012/06/06/networking-traffic/under-the-hood-network-implementation-for-world-ipv6-launch/"
tags: "IPv6, DSR, Layer 3 DSR, IP-in-IP tunneling, Load balancer, VIP, Linux kernel, L3 cluster"
concepts: ["nen-tang-noi-bo-cho-service", "migration-khong-downtime"]
fulltext: true
---
# Under the Hood: Network implementation for World IPv6 Launch (2012)

**[[meta]] · 2012 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2012/06/06/networking-traffic/under-the-hood-network-implementation-for-world-ipv6-launch/)

> Theo Facebook, 2012.

## Bối cảnh
- Sau World IPv6 Day 2011, hạ tầng IPv6 phải ngang IPv4 (tự động, ổn định, scale được) và phủ www, mobile, API, upload ảnh và video.
- Cluster IPv4 dùng DSR (direct server return) để cần ít load balancer hơn. Mỗi rack là một L2 domain riêng với dải CIDR riêng, route tới mọi rack khác, nên phải dùng Layer 3 DSR.

## Thay đổi chính
1. **Hardware load balancer** bọc packet thêm một IP header (nguồn load balancer, đích backend): IP-in-IP tunneling, chọn thay cho truyền VIP qua DSCP bit.
2. **Backend** đặt VIP trên `tunl0` thay vì loopback; driver tunnel bỏ header ngoài, nhận packet trong (nguồn client, đích VIP) và trả lời thẳng client từ VIP.
3. **Bản IPv6:** vendor load balancer làm thêm IP6-in-IP6, VIP đặt trên `ip6tnl0`, nhưng driver tunnel IPv6 chỉ decapsulate packet khớp tunnel khai báo rõ (bản IPv4 decapsulate trên fallback device). Team viết patch kernel mô phỏng bản IPv4; bản tổng quát đã gửi upstream.
- Load balancer, router, phần mềm cấu hình thiết bị và công cụ cấp phát địa chỉ đều phải hiểu IPv6.

## Vì sao
- IP-in-IP ánh xạ sát L2 DSR: bỏ header giao hàng xong vẫn còn packet khiến IP stack tự trả lời client từ VIP.
- Kết quả: kết nối IPv6 đi IPv6 tới tận server terminate kết nối; endpoint và cluster mới đều phải có IPv6.
- Cái giá theo bài: backend vẫn gọi service phía sau bằng IPv4 vì đa số chưa hỗ trợ IPv6.

## Bài học cho SWE
- Khi chuyển cluster sang L3, chọn cách DSR giữ được tính chất của bản L2 (packet trong vẫn mang VIP làm đích), vì backend trả lời client trực tiếp mà không phải sửa ứng dụng.
- Khi port một cơ chế sang IPv6, kiểm cả hành vi mặc định của driver kernel, vì bản IPv6 có thể không có fallback giống bản IPv4.

## Liên quan
- [[nen-tang-noi-bo-cho-service]] · [[migration-khong-downtime]]
- [[meta-2018-katran-l4-load-balancer]] · [[meta-2011-doppler-internet-radar]]
