---
type: "company"
name: "Zillow"
years: "2016–2022"
sources: 3
---
# Zillow

## Mạch tiến hoá
Dữ liệu bất động sản trước nằm trong SQL Server với cache tự làm. Năm 2016 Zillow chuyển sang nghĩ theo event stream: một producer tự viết full extract rồi lấy phần thay đổi mỗi giây, đẩy qua Kinesis Firehose vào data lake S3 [[zillow-2016-streaming-data]]. Năm 2018, sau khi chuyển dữ liệu căn hộ từ MongoDB sang SQL, index tìm kiếm lệch với DB vì job phát trước commit; họ tìm ra bằng event logging có ngữ cảnh [[zillow-2018-event-logging-race-condition]]. Năm 2022, nền tảng AI cho phép người làm model tự deploy model thành service bằng một flow Python, trên Knative/KServe chọn vì ML serving là CPU-bound và tải mỗi request chênh nhau nhiều [[zillow-2022-ml-model-serving]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2016 | 2. Tăng trưởng | Từ bảng SQL Server sang event stream: Kinesis Firehose → S3 data lake, delta có checkpoint trong DynamoDB. | [[zillow-2016-streaming-data]] |
| 2018 | 2. Tăng trưởng | Index Elasticsearch lệch DB: event logging có ngữ cảnh + job đối chiếu tìm ra job chạy trước commit và đọc replica trễ. | [[zillow-2018-event-logging-race-condition]] |
| 2022 | 3. Quy mô lớn | Nền tảng serving ML: online flow cùng cú pháp Metaflow, backend Knative + KServe (autoscale theo concurrency, activator, queue-proxy); latency −20–40% theo Zillow. | [[zillow-2022-ml-model-serving]] |

## Concept liên quan
- [[event-driven-va-message-queue]]
- [[ha-tang-tim-kiem]]
- [[load-shedding-va-backpressure]]
- [[nen-tang-ml]]
- [[observability-va-monitoring]]
- [[pipeline-du-lieu-va-analytics]]
- [[stream-processing]]
