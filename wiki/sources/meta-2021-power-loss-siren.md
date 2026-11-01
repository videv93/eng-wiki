---
type: "source"
company: "Meta"
year: 2021
year_note: "Ngày đăng 2021-12-16 (trong URL), sau khi đổi tên Meta; bài nói PLS đã phát triển trong bốn năm. Lấy cho dòng thời gian của Meta (đợt 61)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2021/12/16/data-center-engineering/power-loss-siren/"
tags: "Power Loss Siren, PLS, Data center power, Battery backup, Rack switch, UDP multicast, MySQL failover, Graceful shutdown"
concepts: ["failover-va-replica", "do-tin-cay-va-multi-region"]
fulltext: true
---
# Power Loss Siren: Making Meta resilient to power loss events (2021)

**[[meta]] · 2021 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2021/12/16/data-center-engineering/power-loss-siren/)

> Số liệu là "theo Meta", năm 2021.

## Bối cảnh
- Điện tới rack đi qua một cây thiết bị phân cấp; một thiết bị hỏng thì mọi rack bên dưới mất điện, càng ở cao càng nhiều server. Nguyên nhân: thiết bị hỏng (phổ biến nhất), sụt áp làm nhảy breaker, chuyển nguồn khi bảo trì thất bại. Mất điện chiếm phần đáng kể các outage server có tương quan.
- Mỗi rack có pin dự phòng 90 giây.

## Thay đổi chính
- **PLS Relay** trên mọi top-of-rack switch: nếu sau 45 giây điện AC chưa về (khoảng chờ cho việc chuyển nguồn bình thường), power supply bật tín hiệu, relay gửi UDP multicast link-local cho mọi server trong rack. Mọi phần phát hiện chạy local trong rack, không phụ thuộc hệ thống từ xa.
- **PLS Handler** trên mọi server chạy handler do chủ service cấu hình, trong khoảng còn lại trước khi hết pin.
- **MySQL** (primary đơn, secondary ở region khác, log backup unit dưới nhánh điện khác): bình thường secondary mất hàng chục giây để phát hiện primary chết rồi tự promote. Với PLS, chủ động promote secondary từ xa trong khi primary cũ vẫn chạy bằng pin, gần như không thấy với user.
- **Web tier PHP stateless:** nhận cảnh báo thì graceful shutdown, báo health xấu cho load balancer, xử lý nốt request đang có. Đỉnh lỗi giảm từ hàng trăm nghìn xuống vài nghìn request/giây (khoảng 100 lần).
- Bỏ được các dãy rack cấp điện kép: vốn chỉ bảo vệ tới một mức cây điện, bắt dồn rack MySQL vào một dãy (cần buffer cả dãy) và tính đôi ngân sách điện. Giờ rack storage rải đều được.

## Vì sao
- Dùng pin có sẵn, không thêm phần cứng, mà đổi failover từ phản ứng sau khi server chết sang chủ động trước đó. Hướng tiếp: Tectonic hoãn flush disk cache tới khi mất điện (thử sớm: disk utilization −13%, write latency khoảng −50%), pin lớn hơn cho mất điện cả data center.

## Bài học cho SWE
- Một tín hiệu sớm, chất lượng cao về lỗi sắp tới cho phép failover có kiểm soát thay vì chờ heartbeat timeout.
- Đặt phần phát hiện gần nguồn lỗi, không phụ thuộc thứ có thể chết cùng.

## Liên quan
- [[failover-va-replica]] · [[do-tin-cay-va-multi-region]]
- [[meta-2023-mysql-raft]] · [[meta-2020-throughput-autoscaling]]
