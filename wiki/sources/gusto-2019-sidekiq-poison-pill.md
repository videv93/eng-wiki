---
type: "source"
company: "Gusto"
year: 2019
year_note: "Thân bài không ghi ngày; Ruby Weekly số 440 (7/3/2019) giới thiệu bài này."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://engineering.gusto.com/debugging-sidekiq-poison-pills/"
tags: "Sidekiq, Redis, Poison pill, Incident, Retry"
concepts: ["job-queue-va-workflow", "su-co-va-postmortem"]
fulltext: true
---
# Job độc: cơ chế chống mất job lại làm sập mọi job (Gusto, 2019)

**[[gusto]] · 2019 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineering.gusto.com/debugging-sidekiq-poison-pills/)

> Theo Gusto, 2019.

## Bối cảnh
Gusto dùng Sidekiq cho việc nền, gồm cả job đêm lo trả lương và bảo hiểm đúng. Một sáng, hàng trăm nghìn job nằm chờ. Cả 25 thread đều chạy cùng một loại job, bài gọi là `DisasterJob`.

## Chuyện gì xảy ra
1. `DisasterJob` dùng quá bộ nhớ, container bị giết, kéo theo bốn job khác đang chạy chung.
2. Sidekiq khi đó dùng chiến lược **Reliable Fetch**: job của process chết được chuyển sang một "reliable queue" để khỏi mất.
3. Worker mới khởi động đọc reliable queue **trước** mọi queue khác.
4. Nó nhận ngay job vừa giết worker trước, và chết theo.

Vòng này lặp mãi. Chỉ log của container cho thấy lỗi.

## Gỡ
`DisasterJob` chạy định kỳ nên xoá được, sẽ đặt lại sau. Xoá ở queue chính chưa hết, vì job còn trong các reliable queue; họ phải quét mọi key trong Redis để tìm đủ.

## Sửa cho lần sau
Chuyển sang **Super Fetch**: job của process chết quay về **queue thường**, xếp hàng lại như mọi job. Chạy thử đúng các job độc đó: worker vẫn chết, nhưng job khác chen vào được. Queue chậm đi thay vì đứng hẳn.

## Cái giá
Super Fetch chỉ giới hạn job độc. Vì sao một class chạy ổn ba năm bỗng ngốn bộ nhớ thì bài hẹn kể sau.

## Bài học cho SWE
- Khi trả job của worker đã chết về queue thì đừng cho nó ưu tiên (vì rất có thể chính nó giết worker).
- Khi có job lỗi lặp lại thì nhìn log của container, không chỉ log ứng dụng (vì process bị giết không kịp báo gì).

## Liên quan
- [[job-queue-va-workflow]] · [[su-co-va-postmortem]]
- [[gitlab-2020-scale-sidekiq]] · [[monzo-2024-queue-tren-kafka]] (dead letter cho đúng loại lỗi này)
