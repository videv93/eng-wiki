---
type: "company"
name: "Zillow"
years: "2016–2018"
sources: 2
---
# Zillow

## Mạch tiến hoá
Dữ liệu bất động sản trước nằm trong SQL Server với cache tự làm. Năm 2016 Zillow chuyển sang nghĩ theo event stream: một producer tự viết full extract rồi lấy phần thay đổi mỗi giây, đẩy qua Kinesis Firehose vào data lake S3 [[zillow-2016-streaming-data]]. Năm 2018, sau khi chuyển dữ liệu căn hộ từ MongoDB sang SQL, index tìm kiếm lệch với DB vì job phát trước commit; họ tìm ra bằng event logging có ngữ cảnh [[zillow-2018-event-logging-race-condition]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2016 | 2. Tăng trưởng | Từ bảng SQL Server sang event stream: Kinesis Firehose → S3 data lake, delta có checkpoint trong DynamoDB. | [[zillow-2016-streaming-data]] |
| 2018 | 2. Tăng trưởng | Index Elasticsearch lệch DB: event logging có ngữ cảnh + job đối chiếu tìm ra job chạy trước commit và đọc replica trễ. | [[zillow-2018-event-logging-race-condition]] |

## Concept liên quan
- [[event-driven-va-message-queue]]
- [[ha-tang-tim-kiem]]
- [[observability-va-monitoring]]
- [[pipeline-du-lieu-va-analytics]]
