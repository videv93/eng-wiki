---
type: "source"
company: "Uber"
year: 2020
year_note: "Ngày trên trang: 2020-01-23."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.uber.com/us/en/blog/kappa-architecture-data-stream-processing/"
tags: "Kappa, Spark Streaming, Hive, Backfill, Watermark, Event time"
concepts: ["stream-processing", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Kappa trong production: cho job streaming đọc thẳng từ Hive khi cần backfill (Uber, 2020)

**[[uber]] · 2020 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.uber.com/us/en/blog/kappa-architecture-data-stream-processing/)

> Số liệu là theo Uber, 2020.

## Bối cảnh
Pipeline gom hành động của khách thành session được viết cho giá động, cần kết quả trong vài giây. Về sau người phân tích cũng dùng nó để so theo tháng, và họ cần đủ dữ liệu. Event tới trễ, ví dụ khách chấm điểm tài xế ở lần mở app sau, bị watermark bỏ qua. Vì vậy phải có đường backfill.

Viết riêng một job batch là lambda: hai code cho cùng một logic, dễ lệch nhau.

## Hai cách đã thử
| Cách | Được | Vướng |
|---|---|---|
| Đổ lại từ Hive vào Kafka | code giữ nguyên | phải giữ gần đúng thứ tự gốc; đổ nhiều ngày một lúc làm quá tải Kafka; phải tạo topic riêng |
| Chạy code streaming ở batch mode trên Hive | dùng lại code | xử lý nhiều ngày trong một job, tốn máy; đẩy kết quả dồn dập xuống hệ phía sau |

## Cách được chọn
Viết một connector biến bảng Hive thành **nguồn streaming** của Spark:
1. Mỗi lần trigger, job đọc một khoảng thời gian từ Hive thay vì từ Kafka.
2. Các cửa sổ được tính lần lượt theo event time, giống production.
3. Xong một khoảng mới đọc khoảng tiếp.

Khi backfill, họ nới khoảng đọc từ 10 giây lên **2 giờ**, vì hỏi Hive mỗi 10 giây thì quá phí. Ngoài connector và các tham số cửa sổ, code không đổi.

## Vì sao hợp hơn
Đọc lần lượt từng cửa sổ tự nó đã là rate limiting. Job không cần thêm máy, hệ phía sau không bị dồn, và luật event time vẫn đúng như khi chạy thật.

Job production dùng 75 core và 1,2 TB RAM. Cùng cấu hình đó backfill được khoảng 9 ngày dữ liệu, tức khoảng 10 TB.

## Cái giá
Vẫn phải chỉnh riêng cửa sổ và watermark cho backfill. Kết quả đầy đủ chỉ có sau vài ngày. Bài không nêu kết quả backfill lệch bao nhiêu so với bản streaming.

## Bài học cho SWE
- Khi cần cả nhanh lẫn đủ thì giữ một code và đổi nguồn đọc (vì logic viết hai lần sẽ lệch).
- Khi backfill thì đi theo từng cửa sổ thời gian (vì cách đó vừa giữ đúng thứ tự vừa không dồn tải xuống phía sau).

## Liên quan
- [[stream-processing]] · [[pipeline-du-lieu-va-analytics]]
- [[linkedin-2014-questioning-lambda]] (bài đề xuất kappa) · [[linkedin-2026-celeborn-shuffle]] (gộp streaming và backfill trên Flink)
