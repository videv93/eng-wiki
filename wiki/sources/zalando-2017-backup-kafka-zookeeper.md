---
type: "source"
company: "Zalando"
year: 2017
year_note: "Tháng 12/2017 theo URL."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://engineering.zalando.com/posts/2017/12/backing-up-kafka-zookeeper.html"
tags: "Kafka, ZooKeeper, Backup, Restore, S3"
concepts: ["failover-va-replica", "backup-va-restore"]
fulltext: true
---
# Backup Kafka và ZooKeeper, và cái bẫy nằm ở thứ tự restore (Zalando, 2017)

**[[zalando]] · 2017 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineering.zalando.com/posts/2017/12/backing-up-kafka-zookeeper.html)

> Theo Zalando, 2017, kinh nghiệm của một team ba người. Phần Kafka là hướng dẫn trên máy local; phần ZooKeeper có thử thật.

## Bối cảnh
Kafka đã có replication giữa các broker, nhưng replication không cứu được khi người dùng làm sai. Team còn phải giữ cả ZooKeeper, nơi lưu partition nào ở broker nào. Mất phần đó thì dữ liệu vẫn trên đĩa mà không đọc được.

## Kafka
Kafka Connect chép topic sang S3 và chép ngược lại khi cần. Backup xong khi consumer group của nó hết lag.

## ZooKeeper: lần thử đầu thất bại
Exhibitor, công cụ quản lý ZooKeeper, có sẵn tính năng backup. Team thử tắt cả stack rồi dựng lại với cùng cấu hình. File backup **vẫn còn trên S3, nhưng bản mới không nhận ra**. Tìm hiểu thì đó là hành vi đúng thiết kế, và cách được gợi ý là đọc file rồi áp bằng tay.

Họ chuyển sang Burry, chụp toàn bộ cây znode mỗi ngày. Một ngày một lần là đủ vì topic hiếm khi thay đổi.

## Thứ tự restore
Burry chụp cả znode tạm, tức là thông tin broker của cluster cũ. Restore trước rồi mới bật Kafka thì ID broker mới đụng ID cũ, và broker không khởi động được. Cách đúng:
1. Dựng ZooKeeper mới và Kafka mới, để broker tự tạo znode tạm.
2. Chạy restore. Burry không ghi đè znode đã có, chỉ thêm lại topic và partition.
3. Khởi động lại broker; chúng khớp lại với dữ liệu trên đĩa.

Bài không nêu dung lượng dữ liệu, thời gian restore hay một lần dùng thật khi mất dữ liệu.

## Bài học cho SWE
- Khi dùng tính năng backup có sẵn thì xoá hẳn hệ thống thử và dựng lại từ nó (vì có file backup chưa chắc đã restore được).
- Khi backup kho trạng thái thì tách thứ bền khỏi thứ tạm (vì trạng thái tạm của cluster cũ có thể chặn cluster mới).

## Liên quan
- [[failover-va-replica]]
- [[backup-va-restore]]
- [[quora-2016-chiu-tham-hoa]] (thứ tự restore cũng là thứ chỉ lộ ra khi diễn tập)
