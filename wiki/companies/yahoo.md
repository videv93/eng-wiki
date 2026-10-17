---
type: "company"
name: "Yahoo"
years: "2015–2015"
sources: 1
---
# Yahoo

## Mạch tiến hoá
Yahoo tạo BookKeeper năm 2009 làm WAL cho HDFS: một kho log tuần tự nhân bản theo quorum trên phần cứng phổ thông, metadata trong ZooKeeper. Đến 2015 nó là lớp lưu bền cho Cloud Messaging Service đa tenant (hơn 60 ứng dụng, khoảng 10 tỷ message/ngày, hơn 10 data center) [[yahoo-2015-bookkeeper]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2009 | 2. Tăng trưởng | BookKeeper: log nhân bản theo quorum, ban đầu làm WAL cho HDFS. | [[yahoo-2015-bookkeeper]] |
| 2015 | 3. Quy mô lớn | Cloud Messaging Service trên BookKeeper: 10 tỷ message/ngày, 250+ server, 25.000 queue. | [[yahoo-2015-bookkeeper]] |

## Concept liên quan
- [[event-driven-va-message-queue]]
- [[nen-tang-noi-bo-cho-service]]
