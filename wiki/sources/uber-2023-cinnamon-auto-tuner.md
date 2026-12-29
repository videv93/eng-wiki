---
type: "source"
company: "Uber"
year: 2023
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://www.uber.com/us/en/blog/cinnamon-auto-tuner-adaptive-concurrency-in-the-wild/"
tags: "Adaptive concurrency, TCP Vegas, Covariance, t-digest"
concepts: ["load-shedding-va-backpressure"]
fulltext: true
---
# Auto-tuner của Cinnamon: adaptive concurrency trong production (Uber, 2023)

**[[uber]] · 2023 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://www.uber.com/us/en/blog/cinnamon-auto-tuner-adaptive-concurrency-in-the-wild/)

> Theo Uber, 2023.

## Bối cảnh
Load shedder cần ước lượng năng lực của service: đặt thấp thì bỏ phí tài nguyên, đặt cao thì latency tăng và có thể sập. Con số đúng khác nhau theo service, endpoint, node và giờ trong ngày. Uber dùng ý tưởng của TCP Vegas: so latency đang đo với một latency tham chiếu (`targetLatency`), chậm hơn thì giảm inflight limit, nhanh hơn thì tăng.

## Thay đổi chính
Vegas nguyên bản chỉ ổn trong môi trường test. Ba sửa đổi:
- **Mẫu latency:** lấy P90 theo từng khoảng 2–30 giây (cần ít nhất 250 request), làm mượt, gộp bằng t-digest để tốn ít bộ nhớ. Chỉ tính request thành công và thời gian trong business logic.
- **Reset tham chiếu:** tính covariance giữa số request đồng thời và throughput trên khoảng 50 khoảng gần nhất; covariance âm thì lần reset nào cũng giảm limit.
- **Chặn trên, chặn dưới:** trên là 10 lần số request đồng thời thực tế, dưới là số CPU core. Chạm đáy nhiều lần liên tiếp thì bỏ `targetLatency` đang dùng.

## Vì sao
- Reset tham chiếu bằng mẫu đang đo trong lúc quá tải dài làm tham chiếu tăng mãi: latency cao thành chuẩn mới và limit lại được nới.
- Khi bình thường, tỉ lệ mẫu trên tham chiếu gần 1 nên Vegas cứ tăng limit. Đến lúc quá tải thì mất rất lâu mới kéo xuống được.

Một ca production: dependency chậm đi trong khi traffic không tăng và CPU chưa cạn. Auto-tuner hạ inflight limit, nên service không dồn thêm vào dependency đến mức mọi request đều lỗi.

## Cái giá
Khoảng đo dài cho nhiều tín hiệu nhưng phản ứng chậm. P90 nhảy thất thường với service có cache hit khoảng 90%, phải đổi sang P95 hoặc P80. Uber cũng đã thử AIMD và gradient descent trước khi chọn Vegas vì inflight limit ổn định hơn.

## Bài học cho SWE
- Khi limit tự chỉnh theo latency thì kiểm riêng ca quá tải kéo dài (vì tham chiếu có thể trôi theo chính sự quá tải).
- Khi limit có thể tăng lúc nhàn thì chặn trên theo concurrency thực tế (vì limit phình thì phản ứng chậm).

## Liên quan
- [[load-shedding-va-backpressure]]
- [[uber-2023-cinnamon-load-shedder]] (kiến trúc tổng)
