---
type: "source"
company: "Stripe"
year: 2024
year_note: "Ngày đăng 2024-05-09 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://stripe.dev/blog/test-clocks-how-we-made-it-easier-to-test-stripe-billing-integrations"
tags: "Test clock, Simulated time, Billing, Scheduler, Time provider"
concepts: ["dong-ho-va-thoi-gian", "kiem-thu-do-tin-cay", "cron-va-scheduling"]
fulltext: true
---
# Test clock của Stripe: tua thời gian để thử hoá đơn (Stripe, 2024)

**[[stripe]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://stripe.dev/blog/test-clocks-how-we-made-it-easier-to-test-stripe-billing-integrations)

> Theo Stripe, 2024. Bài không nêu số đo hay lỗi gặp khi làm.

## Bối cảnh
Thử một subscription theo tháng thì phải chờ một tháng, hoặc đặt chu kỳ vài giây khác hẳn production. Trong khi đó lỗi hay nằm ở năm nhuận, đổi giờ mùa hè hay tháng hai.

Stripe cho gắn một **test clock** vào khách hàng. Tua đồng hồ thì subscription và hoá đơn của khách đó xử sự như thời gian đã trôi, kể cả gửi webhook.

## Tua bằng cách nhảy
Đi qua từng giây thì quá tốn. Stripe chỉ dừng ở lúc **có việc phải làm**:
1. Tìm thời điểm gần nhất có việc trong mọi object gắn với đồng hồ.
2. Nếu nó còn trước giờ đích, chạy việc đó, đặt giờ của đồng hồ về đúng lúc đó, rồi tìm lại.
3. Nếu nó đã qua giờ đích, đặt đồng hồ ở giờ đích và dừng.

## Vì sao phải tìm lại sau mỗi bước
Một việc có thể sinh ra việc khác hoặc dời lịch, ví dụ tặng khách mười ngày. Danh sách tính sẵn từ đầu sẽ sai.

## Đưa vào hệ đang chạy
- Code nghiệp vụ không hỏi giờ hệ thống nữa, mà hỏi một **time provider**, đằng sau là giờ thật hoặc test clock. Bước này không đổi hành vi.
- Scheduler vẫn quét database tìm subscription tới hạn, nhưng loại object có test clock ra. Đồng hồ tự điều phối chúng.

Nhờ vậy test chạy đúng code của production. Stripe cũng dùng nó để test mọi tính năng Billing mới.

## Cái giá
Mọi chỗ đọc giờ và mọi job quét theo giờ đều phải biết tới test clock.

## Bài học cho SWE
- Khi logic phụ thuộc thời gian thì đưa giờ vào qua một interface (vì gọi thẳng giờ hệ thống là không test được).
- Khi mô phỏng thời gian thì nhảy theo event và tính lại sau mỗi event (vì event này đổi lịch của event khác).

## Liên quan
- [[dong-ho-va-thoi-gian]] · [[kiem-thu-do-tin-cay]] · [[cron-va-scheduling]]
- [[go-2025-testing-synctest]] (thời gian giả trong unit test)
