---
type: "source"
company: "LinkedIn"
year: 2022
year_note: "Ngày đăng 2022-11-29 (trên trang gốc)."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.linkedin.com/blog/engineering/infrastructure/topicgc_how-linkedin-cleans-up-unused-metadata-for-its-kafka-clu"
tags: "Kafka, Metadata, Garbage collection, State machine"
concepts: ["event-driven-va-message-queue"]
fulltext: true
---
# TopicGC: xoá topic Kafka bỏ hoang mà không mất dữ liệu (LinkedIn, 2022)

**[[linkedin]] · 2022 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://www.linkedin.com/blog/engineering/infrastructure/topicgc_how-linkedin-cleans-up-unused-metadata-for-its-kafka-clu)

> Theo LinkedIn, 2022.

## Bối cảnh
Kafka không tự xoá topic không dùng. Retention xoá dữ liệu nhưng topic rỗng vẫn gây tải: metadata nằm ở ZooKeeper và mọi broker, follower vẫn fetch liên tục, controller mới phải nạp nhiều hơn khi failover. Ở một cluster lớn, response của ZooKeeper đã 0,75 MB, gần mốc 1 MB.

## Thay đổi chính
TopicGC chạy một state machine cho từng topic:
1. Tìm topic rỗng, không có bytes vào ra, không có truy cập đọc ghi 60 ngày và không mới tạo trong 60 ngày.
2. Gửi email cho chủ topic và đợi.
3. Chặn quyền truy cập topic.
4. Tắt mirroring của Brooklin và báo các service đọc mọi topic.
5. Xoá theo lô, tối đa ba topic cùng lúc.

Trước mỗi bước thay đổi, nó kiểm lại usage; thấy có người dùng thì đánh dấu `INCOMPLETE` và khôi phục.

## Vì sao
- Dữ liệu ghi vào ngay trước lúc xoá sẽ mất; chặn ghi trước đóng cửa sổ đó (Kafka không có thao tác "niêm phong" topic nên LinkedIn dùng hệ phân quyền nội bộ).
- Topic trống có thể chỉ đang nghỉ tạm, nên phải hỏi chủ.
- Xoá topic cũng tạo tải nên giới hạn đồng thời.

## Kết quả và cái giá
Ở một data pipeline lớn, số topic giảm gần 20%, CPU của Kafka giảm khoảng 30%, latency một số request giảm tới 40% (2022). Đổi lại là thêm một service phải biết mọi phụ thuộc của topic: mirroring, consumer đọc tất cả, quyền truy cập.

## Bài học cho SWE
- Khi tự động xoá tài nguyên thì chặn write path trước, xoá sau (vì kiểm usage một lần không đóng được race).
- Khi hạ tầng dùng chung cho tạo tài nguyên tự do thì xây đường thu hồi (vì tài nguyên rỗng vẫn tốn metadata và replication).

## Liên quan
- [[event-driven-va-message-queue]]
