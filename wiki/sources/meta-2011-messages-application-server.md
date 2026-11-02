---
type: "source"
company: "Meta"
year: 2011
year_note: "Ngày đăng 2011-04-28 (trong URL); phần tiếp của bài Messages back end (3/2011). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 62)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2011/04/28/core-infra/inside-facebook-messages-application-server/"
tags: "Facebook Messages, Application server, HBase, Action log, Secondary index, Denormalized schema, User affinity, Lucene, Dark launch"
concepts: ["chon-database-theo-workload", "migration-khong-downtime", "cache-va-invalidation"]
fulltext: true
---
# Inside Facebook Messages' Application Server (2011)

**[[meta]] · 2011 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2011/04/28/core-infra/inside-facebook-messages-application-server/)

> Phần tiếp của [[meta-2011-messages-back-end]]. Số liệu là "theo Facebook", năm 2011.

## Bối cảnh
- Messages mới gộp email, SMS, Chat và Inbox; metadata, search index và body nhỏ nằm trong HBase, attachment và body lớn được MTA Proxy tách sang Haystack. Application server là lớp viết mới, che các service phía sau và cho client một API đơn giản: tạo, đọc, xoá, cập nhật tin và Inbox.

## Thay đổi chính
- **Mỗi user một row HBase**, không chia sẻ dữ liệu giữa user. Thread nhóm theo mô hình phòng chat; schema denormalize: mỗi người nhận có bản sao metadata và tin riêng, server broadcast sự kiện subscribe/unsubscribe để sync metadata của thread. Xoá chỉ đánh dấu, job offline xoá nội dung sau.
- **Index ở application layer:** HBase không có secondary index hay join, nên index lưu thành cặp key/value ở column riêng; một request đọc có thể cần nhiều query HBase.
- **Cache metadata hay dùng** (active metadata) trong LRU trên app server: chỉ cache 5–10% user nhưng hit rate khoảng 95%. Số tin chưa đọc nằm ở memcache chung, bị xoá khi có tin mới.
- **Một user, một app server tại một thời điểm:** HBase hạn chế về transaction isolation, nên app server là điểm sync cho mọi request của user đó.
- **Action log:** mọi thay đổi được append theo thứ tự thời gian vào một column family. Replay log dựng lại mailbox; ID log cuối là version của metadata, load mailbox thì so version để cập nhật. Nhờ đó đổi schema bằng replay (MapReduce offline hoặc online), ghi HBase lớn theo lô async, backup qua Scribe, và migration Inbox cũ thành action log.
- **Search:** Lucene tách tin thành (keyword, message ID, vị trí), ghi incremental vào HBase, mỗi keyword một column, index real-time.
- **Dark launch:** robot stress test cho kết quả phụ thuộc quá nhiều giả định, nên mirror traffic thật của Chat và Inbox cho khoảng 10% user vào cluster thử.

## Vì sao
- HBase tối ưu cho ghi, còn hành vi user có locality tốt; cache và preload bù phần đọc. Giữ log ở application layer làm schema, backup và migration đều thành "replay log".

## Bài học cho SWE
- Khi storage thiếu index, join hay isolation, application layer phải gánh, và cần một nơi duy nhất xử lý mỗi user.
- Log thay đổi do ứng dụng giữ là nguồn để dựng lại mọi view.
- Load test bằng traffic thật mirror sang tin cậy hơn traffic giả.

## Liên quan
- [[chon-database-theo-workload]] · [[migration-khong-downtime]] · [[cache-va-invalidation]]
- [[meta-2011-messages-back-end]] · [[meta-2014-hydrabase]] · [[meta-2009-haystack-luu-tru-anh]]
