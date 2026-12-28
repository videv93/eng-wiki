---
type: "source"
company: "Canva"
year: 2021
year_note: "Ngày đăng 2021-05-27 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.canva.dev/blog/engineering/enabling-real-time-collaboration-with-rsocket/"
tags: "WebSocket gateway, RSocket, Backpressure, Load balancing, Reconnect"
concepts: ["realtime-va-fan-out", "load-shedding-va-backpressure", "api-gateway-va-bff", "collaborative-editing"]
fulltext: true
---
# Canva dồn mọi luồng realtime vào một connection (Canva, 2021)

**[[canva]] · 2021 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.canva.dev/blog/engineering/enabling-real-time-collaboration-with-rsocket/)

> Theo Canva, 2021. Bài không nêu số liệu tải hay incident cụ thể.

## Bối cảnh
Sửa chung một thiết kế, trình chiếu trực tiếp: nhiều service cần đẩy dữ liệu tới client. Mỗi service một WebSocket thì số connection nhân lên theo số tính năng.

## Thay đổi chính
Một **WebSocket gateway** nhận một connection từ mỗi người, xác thực rồi chia tin tới từng backend. WebSocket chỉ chuyển byte, không phân biệt tin của service nào, nên Canva đặt giao thức RSocket lên trên. RSocket mở nhiều channel trong một connection.

## Vì sao chọn RSocket
Mỗi channel có **backpressure riêng**: bên nhận phải xin thì bên gửi mới gửi. Backend soạn thảo sập thì ngừng xin, client ngừng gửi vào channel đó, còn channel trình chiếu vẫn chạy. Không cần đợi tới ngưỡng lỗi như circuit breaker.

Client phải tự quyết định khi bị chặn: analytics thì đệm rồi bỏ, thao tác của người dùng thì báo lỗi ngay.

## Connection dài làm hỏng thói quen cũ
- **Load balancing:** gateway chỉ mở vài connection tới backend, nên load balancer thường không đưa được việc sang máy mới. Gateway phải biết địa chỉ từng máy và chia theo channel, chọn máy ít tải nhất; chia vòng tròn sẽ tiếp tục dồn vào máy đã đầy.
- **Deploy:** connection không tự hết. Máy cũ phải chủ động đóng dần để client nối sang máy mới.
- **Nối lại:** client chờ theo backoff có jitter, nếu không cả đoàn sẽ quay lại cùng lúc.
- **Autoscaling:** theo số connection trước, CPU sau, vì connection rảnh vẫn tốn RAM.

## Cái giá
Gateway thành thành phần dùng chung của mọi tính năng realtime. RxJS ở frontend không có backpressure nên phải có chỗ chuyển đổi. Đo tỉ lệ lỗi của stream khó hơn request, họ dùng tỉ lệ frame lỗi.

## Bài học cho SWE
- Khi nhiều tính năng dùng chung một connection thì đòi flow control theo từng luồng (vì một backend chậm sẽ chặn hết).
- Khi chuyển từ request ngắn sang connection dài thì xem lại load balancing và deploy (vì cả hai đều ngầm dựa vào việc connection sớm kết thúc).

## Liên quan
- [[realtime-va-fan-out]] · [[load-shedding-va-backpressure]] · [[api-gateway-va-bff]] · [[collaborative-editing]]
- [[canva-2024-con-tro-chuot-realtime]] (tính năng chạy trên hạ tầng này)
