---
type: "source"
company: "Meta"
year: 2009
year_note: "Ngày đăng 2009-02-17 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 60)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2009/02/17/web/chat-stability-and-scalability/"
tags: "Facebook Chat, Erlang, Channel server, Presence, Heap fragmentation, Load balancer connection limit, Reconnect storm"
concepts: ["realtime-va-fan-out", "su-co-va-postmortem"]
fulltext: true
---
# Chat Stability and Scalability (2009)

**[[meta]] · 2009 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2009/02/17/web/chat-stability-and-scalability/)

> Số liệu là "theo Facebook", năm 2009.

## Bối cảnh
- Chat ra mắt 4/2008 cho 70 triệu user; mười tháng sau Facebook có hơn 175 triệu user. Backend gồm ba service: channel server (Erlang, giữ queue tin nhắn và đẩy qua HTTP long-poll), chatlogger (C++, lưu trạng thái hội thoại) và presence server (ai đang online).

## Thay đổi chính
- **Channel server:** dùng mảng ký tự thay string dạng linked list của Erlang, và ép garbage collection trước khi process ngủ chờ tin, đổi CPU lấy RAM.
- **Chatlogger:** sau vài ngày CPU tăng vọt vì `malloc`; `lexical_cast` trong vòng lặp làm heap phân mảnh. Đưa cấp phát ra ngoài vòng lặp là hết.
- **Presence:** channel server gửi theo lô vài bit cho mỗi user; ghi lấn át đọc và chạm trần bandwidth, nên nén zlib trước khi gửi (đổi CPU lấy bandwidth).
- **Incident load balancer:** họ tưởng load balancer không giới hạn connection. Vượt trần thì nó reset connection, browser kết nối lại qua web server, tạo đợt request mới, rồi lại bị reset. Ban đầu chỉ ở giờ cao điểm, sau lan sang web và channel server. Sửa vài lỗi không liên quan mới tìm ra gốc; thêm load balancer là hết.

## Vì sao
- Erlang hợp với hàng triệu connection đồng thời, nhưng ở gần trần tài nguyên thì lỗi ẩn mới lộ ra.

## Bài học cho SWE
- Thiết bị network cũng có trần connection; client reconnect có thể khuếch đại incident.
- Gần trần tài nguyên, lỗi ẩn lộ ra ở cả hai phía: ở Erlang, kiểu dữ liệu tiện (string là linked list) tốn RAM nên phải đổi sang mảng ký tự; ở chatlogger C++, `lexical_cast` cấp phát trong vòng lặp làm heap phân mảnh sau vài ngày, chỉ profile mới thấy.

## Liên quan
- [[realtime-va-fan-out]] · [[su-co-va-postmortem]]
- [[whatsapp-2012-2-trieu-ket-noi]] · [[meta-2011-messages-back-end]]
