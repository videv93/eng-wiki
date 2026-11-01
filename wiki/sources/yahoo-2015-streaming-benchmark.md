---
type: "source"
company: "Yahoo"
year: 2015
year_note: "Sheet không ghi năm. Bài có ghi chú cập nhật ngày 17 và 18/12/2015; bản Wayback sớm nhất 2015-12-20. Tải qua Wayback (yahooeng.tumblr.com không còn)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://yahooeng.tumblr.com/post/135321837876/benchmarking-streaming-computation-engines-at"
tags: "Apache Storm, Apache Flink, Spark Streaming, Micro-batch, Kafka, Redis, Benchmark, Latency vs throughput, Backpressure, Acking"
concepts: ["pipeline-du-lieu-va-analytics", "batching-va-round-trip", "load-shedding-va-backpressure", "stream-processing"]
fulltext: true
---
# Benchmarking Streaming Computation Engines at Yahoo!

**[[yahoo]] · 2015 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://yahooeng.tumblr.com/post/135321837876/benchmarking-streaming-computation-engines-at)

## Bối cảnh
- Yahoo dùng **Apache Storm** cho streaming từ 2012 (thay S4 tự làm); cuối 2015 có khoảng **2.300 node Storm**. Thị trường đã có Flink, Spark Streaming, Samza, Apex, Dataflow, và các benchmark có sẵn không giống tải thật.
- Team Storm của Yahoo tự viết benchmark (open source) để biết Storm mạnh, yếu ở đâu so với Flink 0.10.1 và Spark Streaming 1.5.1.

## Thiết kế benchmark
- Ứng dụng quảng cáo đơn giản: đọc event JSON từ **Kafka** → giải mã → lọc theo `event_type` → chiếu `ad_id`, `event_time` → join `ad_id` với `campaign_id` trong **Redis** → đếm theo cửa sổ 10 giây mỗi campaign, ghi cửa sổ vào Redis kèm thời điểm cập nhật cuối; phải xử lý event đến trễ.
- SLA 1 giây: Storm và Flink ghi Redis mỗi giây. Latency của một cửa sổ = (lần cập nhật cuối − thời điểm cửa sổ) − độ dài cửa sổ. 100 campaign × 10 quảng cáo; cluster 40 node, 20–25 node dùng cho benchmark; mỗi producer Kafka tụt lại ở khoảng 17.000 event/giây nên chạy nhiều producer. Mỗi lần chạy 30 phút.

## Kết quả
- **Storm và Flink** phản ứng gần tuyến tính, latency dưới giây ở throughput khá cao; Storm có p99 thấp nhất. Flink ổn định từ 50.000 tới 170.000 event/giây, latency tăng vọt sau p99.
- **Spark Streaming** (micro-batch) có hình bậc thang: latency cao hơn nhiều, đổi lại kỳ vọng chịu được throughput cao hơn. Ở 100.000 message/giây latency tăng mạnh. Có hai nút chỉnh: **độ dài batch** (dài thì ít overhead, throughput cao, latency cao; tìm giá trị tối ưu tốn thời gian vì mỗi lần thử 30 phút) và **song song** (phải reshuffle như MapReduce). Ba vùng hoạt động: batch đủ dài (hầu hết event xử lý trong batch hiện tại); batch ngắn sát ngưỡng (event xử lý trong 3–4 batch sau, latency tốt hơn); tụt lại (spill ra đĩa, có thể hết đĩa).
- Tính năng **back pressure** mới của Spark 1.5: vùng một không có tác dụng; vùng hai làm latency **dài hơn**; vùng ba tác động xấu nhất, đổi độ dài batch nhưng vẫn không theo kịp.
- **Storm 0.10.0** không chịu được trên 135.000 event/giây. Storm 0.11.0 thêm bộ điều khiển back pressure đơn giản, cho phép **tắt acking** (vốn chỉ dùng để điều tiết luồng chứ không để bảo đảm xử lý); tắt acking thì Storm thắng cả Flink về latency ở throughput cao, bật acking thì tệ ở 150.000/giây.
- Mọi engine chạy cấu hình mặc định; Flink và Spark tự gộp operator, Storm (không Trident) thì không, nên event đi qua nhiều bước hơn. Ghi chú ngày 17–18/12/2015: data Artisans chỉ ra code Flink công bố có debug, sau xác nhận code chạy thật không có, số liệu giữ nguyên.

## Vì sao
- Theo Yahoo, kết luận là Storm "làm tốt" và không có người thắng rõ; hiệu năng chỉ là một yếu tố bên cạnh bảo mật và tích hợp. Đây là benchmark do chính team phát triển Storm làm, nên nên đọc như vậy.

## Bài học cho SWE
- Micro-batch đổi latency lấy throughput; độ dài batch là nút chỉnh trực tiếp của đánh đổi đó, và tối ưu nó tốn công đo ([[batching-va-round-trip]]).
- Backpressure không tạo thêm năng lực: khi hệ không theo kịp, nó chỉ đổi chỗ tồn đọng, có khi làm latency xấu hơn ([[load-shedding-va-backpressure]]).
- Benchmark streaming phải gần tải thật (join với kho ngoài, cửa sổ, event trễ) và đo latency đầu-cuối ở percentile cao, không chỉ throughput ([[pipeline-du-lieu-va-analytics]]).

## Liên quan
- [[yahoo-2015-bookkeeper]]
- [[stream-processing]]
- [[pipeline-du-lieu-va-analytics]] · [[batching-va-round-trip]] · [[load-shedding-va-backpressure]]
