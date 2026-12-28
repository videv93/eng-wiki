---
type: "source"
company: "Canva"
year: 2024
year_note: "Ngày đăng 2024-08-15 (trên trang); dự án bắt đầu từ 2020."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.canva.dev/blog/engineering/realtime-mouse-pointers/"
tags: "Redis PubSub, WebRTC, TURN, Presence, Protobuf"
concepts: ["realtime-va-fan-out", "collaborative-editing"]
fulltext: true
---
# Con trỏ chuột realtime ở Canva: từ một Redis tới WebRTC (Canva, 2024)

**[[canva]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.canva.dev/blog/engineering/realtime-mouse-pointers/)

> Theo Canva, 2024.

## Bối cảnh
Whiteboard cần cho thấy con trỏ của người khác. Mục tiêu đầu: ba cập nhật mỗi giây, tối đa 50 người một thiết kế.

## Bước 1: qua server và Redis
Hai người cùng thiết kế có thể nối vào hai server khác nhau, nên Redis chuyển tin giữa server. Canva dùng hai cơ chế cho hai loại tin:
- **Streams** cho việc vào và ra phiên: không được mất.
- **PubSub** cho vị trí con trỏ: mất một tin thì tin sau tới ngay.

Hệ chạy khoảng 100.000 cập nhật mỗi giây, CPU Redis lúc đỉnh 27%.

## Ba điều học được
- **Thêm node làm chậm đi.** Ở Redis 6.2, cluster chép mỗi tin PubSub tới mọi node. Canva bỏ cluster, dùng một node riêng cho PubSub.
- Đổi JSON sang protobuf giảm 30% CPU backend; gom lệnh trước khi gửi giảm 30% CPU Redis.
- Mở connection đắt hơn giữ connection. Sau mỗi lần deploy, load balancer chọn máy ít connection nhất và dồn hết vào máy mới. Họ giảm chi phí lúc mở thay vì đổi cách chia.

## Bước 2: nối thẳng client với client
Muốn 60 cập nhật mỗi giây là tải gấp 20, một Redis không chịu nổi. Canva chuyển sang **WebRTC**, mỗi người nối tới mọi người còn lại, và dùng lại hệ bước 1 để hai bên tìm thấy nhau.

Khi rollout, client không nối được với ít nhất một người thì gửi cả hai đường. Người nhận ưu tiên tin từ WebRTC.

## Vì sao
Tin đi thẳng thì latency thấp hơn và backend không phải chuyển tiếp từng cử động.

## Cái giá
- Khoảng **một nửa** connection không đi thẳng được mà phải qua server trung chuyển TURN, thuê ngoài và tính tiền theo traffic.
- Số connection mỗi client tăng theo số người.
- Frontend phải tự lo nối lại và hai bên cùng mời nhau một lúc.

## Bài học cho SWE
- Khi chọn cách gửi thì xét từng loại tin (vì tin sắp bị thay thế không cần bảo đảm giao).
- Khi định scale bằng cách thêm node thì xem một tin đi tới bao nhiêu node (vì broadcast trong cluster biến node mới thành tải mới).

## Liên quan
- [[realtime-va-fan-out]] · [[collaborative-editing]]
- [[canva-2021-rsocket-gateway]] (hạ tầng WebSocket bên dưới)
