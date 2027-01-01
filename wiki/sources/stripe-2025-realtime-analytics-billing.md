---
type: "source"
company: "Stripe"
year: 2025
year_note: "Năm 2025 theo sheet."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://stripe.dev/blog/how-we-built-it-real-time-analytics-for-stripe-billing"
tags: "Streaming analytics, Apache Flink, Stateful stream, Apache Pinot, Multi-stage engine, Window aggregation, MRR, Backfill, Metric definition change"
concepts: ["pipeline-du-lieu-va-analytics", "stream-processing", "olap-va-query-engine"]
fulltext: true
---
# How we built it: Real-time analytics for Stripe Billing

**[[stripe]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://stripe.dev/blog/how-we-built-it-real-time-analytics-for-stripe-billing)

> Bài vừa kỹ thuật vừa giới thiệu tính năng; ít số liệu quy mô.

## Bối cảnh
- Dashboard của Stripe Billing hiển thị MRR, churn, tỉ lệ chuyển đổi trial... Hệ cũ chạy **batch**, trễ trung bình 24 giờ: trạng thái hiện tại của một subscription được tính lại bằng cách phân tích toàn bộ lịch sử của nó từ đầu, nên không thể chạy đủ thường để gần realtime. Thêm một bước tiền tổng hợp trước khi đưa vào OLAP (Pinot).

## Thay đổi chính
- **Pipeline event-driven với Flink:** cập nhật của object subscription và invoice thành sự kiện analytics; Flink giữ lịch sử subscription dạng nén làm **state** và cập nhật tăng dần. Khoản trả 20 USD tháng 6 chỉ được cộng vào sổ trong state, không phải đánh giá lại cùng mọi khoản từ tháng 1. Khởi tạo state cho khách lâu năm (phải replay hàng tỉ sự kiện lịch sử) là một thách thức riêng. Latency cập nhật thấp nhất khoảng 15 phút.
- **Bỏ tiền tổng hợp nhờ engine mới của Pinot:** engine đa tầng (v2) của Pinot hỗ trợ aggregation theo cửa sổ thời gian, tính MRR theo thời gian lúc query mà không cần tổng hợp offline. Làm cùng maintainer để đưa engine (chưa từng dùng hướng tới user ở quy mô này) vào production. Đa số cập nhật xử lý dưới 1 phút, gần như tất cả có trong 15 phút; query dưới 300 ms.
- **Khách đổi định nghĩa metric** (ví dụ bỏ coupon một lần khỏi MRR) mà vẫn nhất quán:
  1. Chạy batch tính lại lịch sử theo định nghĩa mới.
  2. Song song vẫn stream sự kiện mới theo định nghĩa cũ.
  3. Đồng thời đệm sự kiện mới trong RAM của ứng dụng Flink.
  4. Xong batch thì vá state của Flink bằng lịch sử đã tính lại, cho Flink xử lý lại sự kiện đã đệm trên lịch sử mới.
  5. Chuyển Dashboard sang dữ liệu mới, dừng xử lý theo định nghĩa cũ.
  Dashboard không bị xám hay bất nhất trong suốt quá trình.

## Vì sao
- Tính lại từ đầu mỗi lần chỉ hợp với batch; state tăng dần trong stream processor biến chi phí mỗi cập nhật thành hằng số ([[pipeline-du-lieu-va-analytics]]).
- Batch không mất đi mà đổi vai: dùng để tính lại lịch sử khi định nghĩa đổi, rồi ghép với stream.

## Bài học cho SWE
- Dữ liệu có lịch sử (subscription) cần state tăng dần thay vì quét lại; khởi tạo state cho dữ liệu cũ là bài toán riêng.
- Đổi logic tính toán trên hệ stream: tính lại lịch sử bằng batch, đệm sự kiện mới, vá state, replay, rồi chuyển một lần.
- Tiền tổng hợp làm nhanh query nhưng làm chậm freshness; engine query mạnh hơn cho phép bỏ bước đó.

## Liên quan
- [[stream-processing]]
- [[olap-va-query-engine]]
- [[stripe-2019-canonical-log-lines]] · [[doximity-2026-batch-sang-near-real-time]] · [[zalando-2026-chuyen-sang-flink]]
- [[pipeline-du-lieu-va-analytics]]
