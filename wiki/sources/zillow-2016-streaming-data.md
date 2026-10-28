---
type: "source"
company: "Zillow"
year: 2016
year_note: "Trang ghi \"Written by Zillow on September 24, 2016\"."
stage: "2. Tăng trưởng"
difficulty: "Cơ bản"
assessed_by: wiki
roadmap: "1. Bức tranh tổng thể"
url: "https://www.zillow.com/news/streaming-data-architecture/"
tags: "Streaming, Kinesis, Data lake, CDC, Event stream"
concepts: ["event-driven-va-message-queue", "pipeline-du-lieu-va-analytics", "stream-processing"]
fulltext: true
---
# Zillow Transitions to Streaming Data Architecture

**[[zillow]] · 2016 · 2. Tăng trưởng · Độ khó: Cơ bản** — [bài gốc](https://www.zillow.com/news/streaming-data-architecture/)

> Bài ngắn, mô tả hướng đi lúc bắt đầu chuyển; không có số liệu.

## Bối cảnh
- Team data science & engineering của Zillow nhận dữ liệu bất động sản liên tục từ hồ sơ công, feed của user/agent, Multiple Listing Services. Trước đây dữ liệu nằm trong **SQL Server** và xử lý bằng kỹ thuật cache tự làm.
- Nhu cầu mới (Zestimate realtime, BI, cá nhân hoá) cần xử lý khối lượng lớn theo thời gian thực.

## Thay đổi chính
- **Đổi cách nghĩ từ bảng sang event stream:** bán một căn nhà là một event giao dịch; có stream giao dịch, tin rao bán, tin cho thuê, tịch biên, khoản vay...
- **Amazon Kinesis Firehose** (managed) đổ stream vào **S3**, làm "Zillow Data Lake" giữ toàn bộ lịch sử cho Spark và cho các thương hiệu khác trong tập đoàn (Trulia, StreetEasy...).
- **Kinesis Producer** tự viết: chạy liên tục, gọi stored procedure trên DB để lấy bản ghi theo từng stream, gắn timestamp duy nhất, kiểm Avro schema, đổi sang JSON rồi publish. Có thể sinh bản ghi trùng; **khử trùng ở downstream**.
- **Chuyển từ bảng sang stream:** lưu trạng thái hiện tại của các queue DB vào DynamoDB, chạy full extract các bảng, rồi mỗi giây chỉ lấy **phần thay đổi** (mới, sửa, xoá) kể từ checkpoint cuối, lưu checkpoint vào DynamoDB.

## Vì sao (theo Zillow)
Cần một kiến trúc scale được, high availability, chịu lỗi, xử lý dữ liệu đa dạng theo thời gian thực; Firehose được chọn vì là dịch vụ tự quản lý.

## Bài học cho SWE
- Hệ cũ không sinh event thì vẫn có thể biến nó thành stream: **full extract + delta có checkpoint**, một dạng CDC tự làm ở mức ứng dụng ([[event-driven-va-message-queue]]).
- Chấp nhận at-least-once ở producer và khử trùng ở consumer thường đơn giản hơn cố đạt exactly-once ở nguồn.
- Data lake trên object storage làm "nguồn lịch sử" chung cho nhiều team.

## Liên quan
- [[event-driven-va-message-queue]]
- [[pipeline-du-lieu-va-analytics]]
- [[stream-processing]]
