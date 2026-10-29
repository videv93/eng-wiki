---
type: "source"
company: "SoundCloud"
year: 2016
year_note: "Trang không hiện ngày; bản Wayback sớm nhất 14/2/2017, và bài nói response classification của Finagle \"ra mắt đầu năm nay\" (Finagle công bố 2/2016), nên năm ước lượng là 2016."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://developers.soundcloud.com/blog/lessons-in-resilience-at-SoundCloud"
tags: "Circuit breaker, Finagle, Client-side load balancing, Failure accrual"
concepts: ["load-shedding-va-backpressure", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# Lessons in resilience at SoundCloud

**[[soundcloud]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://developers.soundcloud.com/blog/lessons-in-resilience-at-SoundCloud)

## Bối cảnh
- Phần lớn service của SoundCloud nói chuyện bằng JSON qua HTTP trên **Finagle**, nên khả năng chịu lỗi ở tầng này quyết định uptime.
- **Circuit breaker v1**: ba trạng thái Closed → Open (sau *n* lỗi liên tiếp, chặn mọi request trong một thời gian cố định) → Half-Open (cho một request thử). Hệ quả: **một lỗi** có thể là yếu tố quyết định mở mạch, chặn mọi request tới service đó; người dùng chịu trải nghiệm kém, và phải **restart client bằng tay** để reset trạng thái.

## Những câu hỏi khi chạy tải cao
- Dự đoán sức khoẻ chính xác hơn bằng **sliding window và tỉ lệ thành công**, thay cho *n* lỗi liên tiếp?
- Một vài instance hỏng (ví dụ một vùng network trong data center) trong khi đa số khoẻ: có công bằng khi **chặn cả service**?
- Service vẫn sống nhưng trả 5xx liên tục: client có dùng thông tin application layer để quyết định không?

## Thay đổi chính
Ghép các module có sẵn của Finagle thành chính sách cho client:
- **Failure accrual**: chính sách thành công theo cửa sổ (thời gian hoặc số request), tỉ lệ thành công tối thiểu, thời gian đánh dấu một instance là không dùng được.
- **Theo dõi sức khoẻ theo từng instance** cộng **client-side load balancing**: request chỉ đi tới instance khoẻ, instance xấu được bỏ qua tạm thời để hồi phục. Vài node hỏng không còn làm cả service "biến mất".
- **Response classification**: client tự định nghĩa thế nào là lỗi dựa trên giao thức (ví dụ HTTP 5xx), không chỉ tín hiệu network.
- Chuyển cửa sổ từ *số request* sang *thời gian*, vì khó chọn ngưỡng hợp cho cả service traffic cao lẫn thấp. Cách làm tương tự cho client DB, cache.
- Theo bài, Ribbon + Hystrix của Netflix là lựa chọn thay thế tương đương.

## Câu hỏi bài để ngỏ
Chính sách retry của client; khi traffic tăng đột ngột thì chặn ở edge thế nào để giữ hệ lõi.

## Bài học cho SWE
- Circuit breaker theo **cả service** và theo **lỗi liên tiếp** là quá thô; theo **từng instance** và **tỉ lệ trong cửa sổ** thì chính xác hơn ([[load-shedding-va-backpressure]]).
- Circuit breaker kết hợp load balancing phía client biến "service hỏng" thành "bỏ qua vài instance hỏng".
- Đưa chính sách chịu lỗi vào thư viện RPC chung, với mặc định hợp lý ([[nen-tang-noi-bo-cho-service]]).

## Liên quan
- [[load-shedding-va-backpressure]]
- [[nen-tang-noi-bo-cho-service]]
