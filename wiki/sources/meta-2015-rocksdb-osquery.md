---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-04-30 (trong URL); code trong bài theo osquery 1.4.4. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 72, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2015/04/30/security/how-rocksdb-is-used-in-osquery/"
tags: "osquery, RocksDB, Embedded database, Host monitoring, Pub/sub, udev, Polling vs event, Data expiry"
concepts: ["observability-va-monitoring", "event-driven-va-message-queue"]
fulltext: true
---
# How RocksDB is used in osquery (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2015/04/30/security/how-rocksdb-is-used-in-osquery/)

> Theo Facebook, 2015. Phần lớn bài là code minh hoạ; trang này chỉ giữ thiết kế. RocksDB: [[meta-2013-rocksdb]].

## Bối cảnh
- osquery biến hệ điều hành (OS X, Linux) thành một relational database: process, kernel module, kết nối network, phần cứng là các bảng SQL. Daemon `osqueryd` chạy query theo lịch trên cả hạ tầng và log lại thay đổi trạng thái để giám sát security, hiệu năng, cấu hình.
- RocksDB được nhúng làm datastore cục bộ của daemon.

## Thay đổi chính
- **Query theo lịch, ra diff:** mỗi lần chạy, `osqueryd` so kết quả với lần trước đã lưu trong RocksDB và chỉ log các dòng `added`/`removed`.
- **Events (pub/sub trong một máy)** cho những gì polling bỏ sót:
  1. Publisher (ví dụ udev cho phần cứng) phát event kèm event context (metadata của event).
  2. Subscriber đăng ký bằng subscription context để publisher lọc trước những event nó không cần (theo action, subsystem, driver...).
  3. Callback của subscriber tạo một dòng SQL và `add()` vào column family `events` của RocksDB: key là namespace + ID duy nhất, value là dòng đã serialize.
  4. `recordEvent()` ghi thêm index theo thời gian, xếp key vào các bin đã sắp sẵn để đọc theo khoảng thời gian.
  5. Bảng SQL tương ứng sinh tự động từ file schema; khi query, việc lấy index đồng thời gọi `expireIndexes()` xoá event cũ, nên database tự dọn và không đầy đĩa.

## Vì sao
- Polling theo lịch bỏ sót thay đổi xảy ra rồi bị đổi lại giữa hai lần chạy, và hỏi đi hỏi lại một tài nguyên ít khi đổi là lãng phí. Event ghi lại từng thay đổi lúc nó xảy ra; RocksDB cho phép lưu và đọc lại bền, nhanh trên chính máy đó. Bài không nêu số liệu footprint hay throughput.

## Bài học cho SWE
- Khi giám sát trạng thái hay đổi rồi đổi lại trong thời gian ngắn, ghi event lúc thay đổi xảy ra thay vì poll định kỳ, vì poll chỉ thấy trạng thái tại các thời điểm lấy mẫu.
- Khi một agent ghi dữ liệu cục bộ liên tục, gắn việc xoá dữ liệu hết hạn vào chính read path hoặc write path, vì không có cơ chế expire thì database cục bộ sẽ lấp đầy đĩa của máy được giám sát.

## Liên quan
- [[observability-va-monitoring]] · [[event-driven-va-message-queue]]
- [[meta-2013-rocksdb]] · [[meta-2016-myrocks]]
