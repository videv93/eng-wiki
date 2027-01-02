---
type: "source"
company: "Zalando"
year: 2026
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.zalando.com/posts/2026/10/thundering-herd-of-circuit-breakers.html"
tags: "Circuit breaker, Autoscaling, Thundering herd, Tracing"
concepts: ["load-shedding-va-backpressure", "hot-partition-va-thundering-herd", "timeout-va-tail-latency"]
fulltext: true
---
# Circuit breaker mở hàng giờ vì tự tạo thundering herd (Zalando, 2026)

**[[zalando]] · 2026 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.zalando.com/posts/2026/10/thundering-herd-of-circuit-breakers.html)

> Theo Zalando, 2026.

## Bối cảnh
Một client gọi service của Zalando có circuit breaker mở hàng giờ, chặn khoảng 95% request, trong khi service không lỗi, không restart. Traffic lúc đó thấp (khoảng 5 RPS mỗi pod), dashboard tổng hợp không cho thấy gì. Ép đóng breaker hoặc scale trước service đều gỡ được.

## Chuỗi nguyên nhân
Đội xuất trace OpenTelemetry ra CSV, dựng công cụ xem hàng loạt trace cùng lúc và thấy vòng lặp:
1. Breaker mở làm traffic tụt, HPA thu service về mức tối thiểu 3 pod.
2. Ở half-open, vài request thăm dò được phục vụ nhanh nên breaker đóng.
3. Toàn bộ traffic bị giữ lại đổ vào cùng lúc, queue đầy, gần như mọi request timeout.
4. Breaker mở lại. Cả đợt chỉ kéo dài khoảng ba giây.

## Vì sao
- Probe đo service đúng như lúc đang thăm dò, không phải lúc chịu đủ tải.
- HPA lấy CPU trung bình theo phút nên đợt ba giây chỉ là một gợn nhỏ, không kích scale.
- Client timeout rồi nhưng service vẫn xử lý request đó, làm queue dài thêm.

## Hướng xử lý
Bài nêu các hướng, không nói đã áp dụng cái nào: autoscale theo độ sâu queue hoặc concurrency thay cho CPU; kéo dài hoặc tăng cửa sổ half-open; scale trước khi breaker đóng; backpressure hoặc load shedding ở biên service; truyền cancellation để ngừng làm việc client đã bỏ.

## Bài học cho SWE
- Khi đặt circuit breaker trước service có autoscaling thì xét số replica còn lại lúc breaker đóng (vì chính breaker làm service bị thu nhỏ).
- Khi số tổng hợp không giải thích được thì xem nhiều trace cùng trên một trục thời gian (vì đợt ngắn bị trung bình hoá mất).

## Liên quan
- [[timeout-va-tail-latency]]
- [[load-shedding-va-backpressure]] · [[hot-partition-va-thundering-herd]]
