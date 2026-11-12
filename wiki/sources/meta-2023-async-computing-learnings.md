---
type: "source"
company: "Meta"
year: 2023
year_note: "Ngày đăng 2023-01-31 (trong URL). Tiếp nối bài Async 2020 (meta-2020-async-computing). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 66)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Kiến trúc"
url: "https://engineering.fb.com/2023/01/31/production-engineering/meta-asynchronous-computing/"
tags: "Async tier, Serverless, FOQS, Scribe, Tailer, Scheduler, Push vs pull, Queue vs stream, At-least-once, Retry, Delay service, Flow control"
concepts: ["event-driven-va-message-queue", "load-shedding-va-backpressure", "stream-processing"]
fulltext: true
---
# Asynchronous computing at Meta: Overview and learnings (2023)

**[[meta]] · 2023 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2023/01/31/production-engineering/meta-asynchronous-computing/)

> Theo Meta, năm 2023. Bài nói nền tảng chạy hàng nghìn tỉ workload mỗi ngày và tăng năm lần trong hai năm, không nêu số đo latency trước và sau.

## Bối cảnh
- Async tier là nền tảng serverless: team đăng ký function rồi submit workload qua SDK, nền tảng chạy chúng trên fleet worker kèm load balancing, rate limit, quota và bảo vệ downstream.
- Bản 2020 ([[meta-2020-async-computing]]): service **Submitter** validate rồi enqueue vào FOQS (priority queue trên MySQL, dequeue theo lease, ACK/NACK); **Dispatcher** kéo item từ FOQS và gửi tới worker.
- Dispatcher dần ôm mọi thứ: quản lý vòng đời item, điều chỉnh tốc độ dequeue để bảo vệ FOQS, rate limit, quota, ưu tiên, load balancing trong và giữa region. Team khó làm song song nhiều tính năng.
- Nhiều khách hàng muốn chạy workload từ dữ liệu đã nằm ở stream, warehouse, blob storage hay pub/sub. Họ phải tự viết code đọc rồi submit, và dữ liệu luôn bị copy vào FOQS chỉ để làm buffer.

## Thay đổi chính
1. **Scheduler** là transport layer không phụ thuộc nguồn dữ liệu, có API chung, chỉ lo phần compute: rate limit, quota, load balancing.
2. **Tailer**, mỗi loại nguồn một adapter, đọc workload mới từ nguồn như lệnh `tail`; nền tảng dựng tailer cho từng nguồn khi khách hàng onboard.
3. Tailer **push** workload sang scheduler bằng RPC, thay vì transport tự pull từ queue; load balancing giữa region do tailer điều khiển tập trung.
4. Với stream, tailer đọc theo batch và chỉ đẩy checkpoint khi cả batch xong. Workload lỗi được chuyển sang **controlled-delay service** để retry sau một khoảng (có thể exponential backoff) mà không chặn stream.

## Vì sao
- Push qua RPC cho biết ngay thành công hay lỗi, không phải chờ ACK/NACK hay hết lease, nên latency đầu cuối và phân tải giữa region tốt hơn, và hết cảnh copy dữ liệu vào FOQS.
- Queue linh hoạt nhờ lease và thứ tự tuỳ ý: retry từng item, chạy lâu tuỳ ý. Đổi lại phải có hệ thống quản lý vòng đời item và secondary index cho priority. Stream rẻ hơn ở traffic lớn nhưng dữ liệu bất biến theo batch, không retry từng item được.
- Trên stream, một item lỗi giữ checkpoint đứng yên; với stream traffic cao, lag dồn lên tới mức không đuổi kịp. Bỏ item lỗi thì vi phạm at-least-once. Delay service giải quyết cả hai.
- Delay service có hai phương án: dùng priority queue cho phần nhỏ item lỗi (nhưng khi 100% job lỗi thì phải để stream tắc thay vì copy hết sang), hoặc ghép các delay stream cố định (30 giây, 1, 5, 30 phút) chỉ dùng truy cập tuần tự nên rẻ hơn ở quy mô lớn.
- Cái giá theo bài: push là RPC nên không hợp workload chạy lâu, vì cả hai phía giữ tài nguyên kết nối suốt thời gian chạy và lỗi tạm thời buộc chạy lại từ đầu. Phần lớn workload xong trong vài giây nên Meta chấp nhận.

## Bài học cho SWE
- Khi workload ngắn và traffic lớn, chạy từ stream với RPC; khi cần chạy lâu hoặc retry từng item, dùng queue và chấp nhận chi phí quản lý lease và thứ tự.
- Khi stream phải giữ at-least-once, tách item lỗi sang một service retry riêng, vì một item lỗi sẽ giữ checkpoint và làm lag dồn lên.
- Khi một component điều phối gom hết tính năng mới, tách phần đọc nguồn ra khỏi phần scheduling qua một API chung, vì team không làm song song được trên một khối.

## Liên quan
- [[event-driven-va-message-queue]] · [[load-shedding-va-backpressure]] · [[stream-processing]]
- [[meta-2020-async-computing]] · [[meta-2021-foqs]] · [[meta-2019-scribe]]
