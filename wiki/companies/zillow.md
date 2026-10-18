---
type: "company"
name: "Zillow"
years: "2016–2016"
sources: 1
---
# Zillow

## Mạch tiến hoá
Dữ liệu bất động sản trước nằm trong SQL Server với cache tự làm. Năm 2016 Zillow chuyển sang nghĩ theo event stream: một producer tự viết full extract rồi lấy phần thay đổi mỗi giây, đẩy qua Kinesis Firehose vào data lake S3 [[zillow-2016-streaming-data]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2016 | 2. Tăng trưởng | Từ bảng SQL Server sang event stream: Kinesis Firehose → S3 data lake, delta có checkpoint trong DynamoDB. | [[zillow-2016-streaming-data]] |

## Concept liên quan
- [[event-driven-va-message-queue]]
- [[pipeline-du-lieu-va-analytics]]
