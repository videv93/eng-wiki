---
type: "source"
company: "Cloudflare"
year: 2026
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki   # sheet "Roadmap đọc" không có stage/difficulty
roadmap: "4. Hành trình tiến hoá"
url: "https://blog.cloudflare.com/500-tbps-of-capacity/"
tags: "Network, Edge, DDoS, Tiến hoá 16 năm"
concepts: ["do-tin-cay-va-multi-region", "hot-partition-va-thundering-herd", "cdn-va-edge"]
fulltext: true
---
# 500 Tbps of capacity: 16 years of scaling our global network

**[[cloudflare]] · 2026 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://blog.cloudflare.com/500-tbps-of-capacity/)

> Bài hồi tưởng và quảng bá nhân mốc 500 Tbps. Phần về AI crawler chỉ tóm tắt ngắn.

## Bối cảnh
- **2010:** khởi đầu từ một văn phòng ở Palo Alto, **một nhà cung cấp transit** (nLayer, nay là GTT), một reverse proxy cài bằng cách đổi hai nameserver.
- **2026:** vượt **500 Tbps năng lực kết nối ra ngoài** (tổng cổng tới transit, peering, Internet exchange) ở hơn 330 thành phố, hơn 125 nước, hơn 13.000 network peer. Đây không phải lưu lượng đỉnh; theo Cloudflare, phần lớn năng lực còn lại là **"ngân sách DDoS"**.

## Tiến hoá chính
- **Mở rộng từng thành phố:** Chicago, Ashburn, San Jose, Amsterdam, Tokyo... Mỗi nơi là hợp đồng colocation, kéo cáp, lắp rack, peering qua IX. Có tháng năm 2018 họ mở 31 thành phố trong 24 ngày.
- **Network thành lớp bảo mật:** từ cache website sang bảo vệ nhân viên, thay MPLS, bảo vệ cả network doanh nghiệp, bằng phần mềm chạy trên chính network thay vì thiết bị chuyên dụng.
- **Chống DDoS tự động trên mọi server:**
  - gói tin vào NIC đi thẳng vào chuỗi chương trình **XDP/eBPF**; `l4drop` lọc theo luật;
  - `dosd` phát hiện mẫu tấn công, áp luật cục bộ và **lan ra toàn cầu trong vài giây** qua Quicksilver (KV phân tán);
  - sau đó gói tin mới tới Unimog (cân tải L4).
  - Năm 2025 họ chặn một đợt **31,4 Tbps** kéo dài 35 giây (botnet gồm nhiều Android TV nhiễm mã độc), một trong hơn 5.000 đợt hôm đó, **không ai bị gọi dậy**. Không chuyển traffic về trung tâm lọc; mỗi server tự nhận ra và bỏ gói ở tốc độ đường truyền.
- **Nền tảng developer ở mọi thành phố:** đã chạy eBPF trên mọi máy thì chạy luôn code của khách: Workers, sau đó KV, Durable Objects, và năm 2025 là Containers.
- **Giao thức:** áp dụng sớm IPv6, RPKI (bỏ route không hợp lệ chống BGP hijack); tiếp theo là ASPA (kiểm tra cả đường đi của route).

## Bài học cho SWE
- **Đưa khả năng phòng vệ tới từng node** (vòng điều khiển cục bộ, luật lan nhanh) thay vì gom về một trung tâm. Cùng nguyên tắc "giữ vòng điều khiển cục bộ" của Airbnb ([[airbnb-2026-adaptive-traffic-kv-store]], [[hot-partition-va-thundering-herd]]).
- **Năng lực dư có chủ đích** là một phần của độ tin cậy: phần lớn 500 Tbps tồn tại để hấp thụ tấn công ([[do-tin-cay-va-multi-region]]).
- Kiểm soát toàn bộ stack (phần cứng, network, phần mềm) cho phép tái dùng hạ tầng cho sản phẩm mới (Workers chạy trên chính các server chống DDoS).

## Liên quan
- [[do-tin-cay-va-multi-region]]
- [[hot-partition-va-thundering-herd]]
- [[cdn-va-edge]]
- Cùng công ty: [[cloudflare-2024-migrate-dns-db]], [[cloudflare-2025-outage-dashboard-api]]
