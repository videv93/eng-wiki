---
type: "source"
company: "Dropbox"
year: 2019
year_note: "Đăng 2019-01-30 theo metadata trang. Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://dropbox.tech/infrastructure/finding-kafkas-throughput-limit-in-dropbox-infrastructure"
tags: "Kafka, Jetstream, capacity planning, Spark sinh tải, binary search, IO thread idle, ISR shrink, 60 MB/s mỗi broker, consumer group"
concepts: ["load-test-va-capacity", "event-driven-va-message-queue"]
fulltext: true
---
# Finding Kafka's throughput limit in Dropbox infrastructure

**[[dropbox]] · 2019 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://dropbox.tech/infrastructure/finding-kafkas-throughput-limit-in-dropbox-infrastructure)

## Bối cảnh
- Kafka ở Dropbox phục vụ analytics, ML, monitoring, search, stream processing (Cape); đội Jetstream vận hành và cần biết giới hạn throughput để cấp cluster.

## Thay đổi chính
- **Nền tảng test tự động:** client Kafka chạy trên Spark để sinh tải tuỳ ý; ba cluster kích thước khác nhau; topic có số partition gấp 10 lần số broker (mỗi broker lead đúng 10 partition) để tránh tranh chấp ghi.
- Rút không gian tham số về hai chiều chính: số message/giây và byte/message. Tăng tải bằng **số producer** cùng tốc độ thay vì chỉnh tốc độ một producer (batching làm khó điều khiển).
- **Chỉ báo quá tải** lấy luôn từ monitoring production: IO thread idle dưới 20%, ISR thay đổi trên 50% thời gian.
- Tìm biên bằng **binary search** trên số producer cho từng kích thước message, ghép thành đường biên vùng an toàn.
- Kết quả: khoảng **60 MB/s mỗi broker** (message ngẫu nhiên để nén không giúp; message lặp ký tự cho giới hạn cao hơn nhiều). Giữ được tới 5 consumer group; nhiều hơn thì network nghẽn, trong khi tỉ lệ đọc/ghi thật thấp hơn 5.
- Quy tắc cấp phát: cho phép 20% broker offline thì mỗi broker an toàn khoảng 60 × 0,8 ≈ 50 MB/s.

## Vì sao
- Chạy lại cùng bộ test khi đổi phần cứng, network, phiên bản Kafka; dùng làm bàn thử tái hiện incident.

## Bài học cho SWE
- Dùng chính metric cảnh báo của production làm định nghĩa "quá tải" trong load test.
- Con số capacity phải kèm điều kiện (độ nén, số consumer group, phần cứng); Dropbox nhấn mạnh số của họ có thể không áp cho nơi khác.

## Liên quan
- [[load-test-va-capacity]] · [[event-driven-va-message-queue]]
