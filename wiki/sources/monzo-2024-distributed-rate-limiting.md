---
type: "source"
company: "Monzo"
year: 2024
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://monzo.com/blog/enabling-horizontal-autoscaling-with-co-operative-distributed-rate-limiting"
tags: "Rate limiting, Lease, Leader election, Autoscaling"
concepts: ["load-shedding-va-backpressure"]
fulltext: true
---
# Rate limit phân tán kiểu co-operative để autoscale được (Monzo, 2024)

**[[monzo]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://monzo.com/blog/enabling-horizontal-autoscaling-with-co-operative-distributed-rate-limiting)

> Theo Monzo, 2024.

## Bối cảnh
Monzo có gần 3.000 microservice, ban đầu đặt rate limit theo từng replica, ví dụ `eventsPerSecondPerReplica` khi đọc Kafka. Thêm replica là tổng limit tăng theo, nên service dùng rate limit phải tắt autoscaling. Kiểu này cũng không tăng dần khi tải bật từ 0 lên tối đa, và con số đặt tay cũ đi khi ngân hàng lớn lên. Bài giải vấn đề đầu.

## Thay đổi chính
Monzo nhắm vào loại hay gặp nhất: ít limiter (một cho mỗi cặp topic và consumer group) nhưng throughput cao. Lấy cảm hứng từ Doorman:
1. Client khai tổng capacity của limiter và định kỳ poll `service.distrate`.
2. Server chia capacity cho các client nó biết (`EvenShare`: tổng chia số client) và trả về dưới dạng lease kèm chu kỳ refresh.
3. Client cập nhật limiter trong bộ nhớ; hot path chỉ hỏi limiter này.
4. Nếu không gọi được server trước khi lease hết, client dùng một "safe capacity" thay vì dừng.

Server giữ toàn bộ state trong bộ nhớ, bầu một leader để quyết; leader mới phải đợi client poll lại mới biết hết. Thời điểm đọc config làm fencing token để replica cũ không kéo capacity lùi về giá trị trước.

## Vì sao
- Limiter tập trung trên Redis tốn một round-trip cho mỗi lần kiểm, mà gom batch không hợp với đa số chỗ dùng.
- Đây không phải môi trường có kẻ phá, nên tin client tự tuân thủ được.
- Không dựa vào API Kubernetes để đếm replica vì khó giữ nhất quán.

## Cái giá
Lúc còn đang phát hiện client, có client nhận thừa, có client nhận thiếu (tổng không vượt limit). `EvenShare` chia đều bất kể mức dùng, là điểm gây khó chịu và nhầm lẫn nhất với kỹ sư; chia theo mức dùng thực tế mới là dự định.

## Bài học cho SWE
- Khi limit phải giữ theo tổng fleet và client đáng tin thì phát quota xuống client (vì hot path không cần gọi network).
- Khi dịch vụ chia quota là phụ thuộc mới thì định sẵn mức an toàn lúc mất liên lạc (vì dừng hẳn tệ hơn giới hạn tạm).

## Liên quan
- [[load-shedding-va-backpressure]]
- [[monzo-2024-kafka-ordered-consumption]] (cùng thư viện Kafka)
