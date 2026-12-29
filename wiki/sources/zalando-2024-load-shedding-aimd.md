---
type: "source"
company: "Zalando"
year: 2024
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.zalando.com/posts/2024/04/enhancing-distributed-system-load-shedding-with-tcp-congestion-control-algorithm.html"
tags: "AIMD, Backpressure, RabbitMQ, Priority"
concepts: ["load-shedding-va-backpressure", "event-driven-va-message-queue"]
fulltext: true
---
# Cắt tải ở cửa vào bằng AIMD cho hệ gửi thông báo (Zalando, 2024)

**[[zalando]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.zalando.com/posts/2024/04/enhancing-distributed-system-load-shedding-with-tcp-congestion-control-algorithm.html)

> Theo Zalando, 2024.

## Bối cảnh
Hệ gửi thông báo cho khách của Zalando nhận event từ event bus Nakadi, với hơn 1.000 loại event, rồi đẩy qua RabbitMQ tới các service render và kiểm consent. Tài nguyên có hạn nên đôi lúc tồn đọng, mà không phải message nào cũng quan trọng như nhau. Cơ chế cắt tải ở proxy HTTP Skipper không dùng được cho hệ event-driven.

## Thay đổi chính
Stream Consumer, điểm vào duy nhất, tự điều tiết tốc độ đọc bằng AIMD (tăng cộng, giảm nhân):
1. Bộ thu thống kê đo latency publish vào RabbitMQ (ví dụ P50) và lỗi.
2. Bộ phát hiện congestion so với ngưỡng cấu hình.
3. Mỗi loại event có một throttle riêng; throttle tính batch size mới theo tín hiệu và mức ưu tiên.
4. Nakadi chưa cho đổi batch size khi đang chạy, nên ứng dụng tự đọc chậm lại hoặc nhanh lên.

Khi khoẻ, event ưu tiên cao được tăng nhiều hơn; khi nghẽn, bị giảm ít hơn (bài minh hoạ bằng giả định giảm 20%, 40%, 60% cho ba mức).

## Vì sao
- Đặt ở một component thì không phải sửa và ưu tiên hoá trong từng microservice.
- Không cần biết trước điểm gãy của service, tự theo kịp khi scale out, và các throttle chỉ giữ state cục bộ nên không cần phối hợp.
- Phần chưa xử lý nằm lại ở Nakadi thay vì dồn vào RabbitMQ; lúc khẩn cấp có thể bỏ hẳn message ưu tiên thấp.

## Cái giá
Sau khoảng 6 tháng production (2024), thời gian xử lý xác nhận đơn hàng ổn định, còn message quảng cáo chậm hơn; Zalando chấp nhận điều đó. Ngưỡng latency publish phải chỉnh tay: đủ tải để kích autoscaling mà không dồn message trong RabbitMQ.

## Bài học cho SWE
- Khi nguồn là log hoặc queue bền thì điều tiết ngay lúc đọc vào (vì việc chưa làm được nằm yên ở nguồn).
- Khi có nhiều mức ưu tiên thì cho mỗi mức hệ số tăng giảm khác nhau (vì ưu tiên được thể hiện mà không cần queue ưu tiên bên trong).

## Liên quan
- [[load-shedding-va-backpressure]] · [[event-driven-va-message-queue]]
