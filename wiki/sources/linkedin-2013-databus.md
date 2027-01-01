---
type: "source"
company: "LinkedIn"
year: 2013
year_note: "Ngày đăng 2013-02-26 (ghi trong bài); Databus có từ 2005, bản hiện tại chạy production từ 2011. Bài ngoài sheet, lấy ở đợt 55."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.linkedin.com/data-replication/open-sourcing-databus-linkedins-low-latency-change-data-capture-system"
tags: "CDC, Databus, Relay, Bootstrap service, Infinite lookback, Transactional ordering, Derived data, Search index, Read replica"
concepts: ["event-driven-va-message-queue", "pipeline-du-lieu-va-analytics", "cache-va-invalidation", "cdc-va-lakehouse"]
fulltext: true
---
# Open sourcing Databus: LinkedIn's low latency change data capture system

**[[linkedin]] · 2013 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineering.linkedin.com/data-replication/open-sourcing-databus-linkedins-low-latency-change-data-capture-system)

## Bối cảnh
- LinkedIn có nhiều hệ lưu trữ chuyên biệt: DB OLTP nhận ghi; search index, cache, read replica phục vụ đọc. Các hệ dẫn xuất này phải theo kịp DB chính một cách đáng tin cậy và giữ thứ tự transaction.

## Thay đổi chính
- **Databus** (có từ 2005, bản hiện tại production từ 2011, open source 2/2013): CDC latency mili giây, hàng nghìn sự kiện/giây mỗi server; nguồn Oracle và MySQL.
- **Relay** kéo thay đổi đã commit từ DB vào log store hiệu năng cao; **Bootstrap service** giữ snapshot trượt bằng cách áp dần stream thay đổi; **client library** gọi callback của consumer.
- Giao theo **thứ tự commit, nhóm theo transaction**; lọc phía server theo partition.
- **Infinite lookback:** consumer tụt quá xa (dữ liệu đã ra khỏi log của relay) nhận snapshot hợp nhất các thay đổi từ điểm nó dừng; consumer mới nhận snapshot nhất quán từ bootstrap rồi bắt kịp từ relay, không đè thêm tải lên DB chính.
- Consumer điển hình: search index, read replica của profile.

## Bài học cho SWE
- Dựng lại một hệ dẫn xuất (index mới) mà không đụng DB chính cần một snapshot nằm ngoài DB chính; tách "theo dõi thay đổi" và "bắt đầu từ đầu" thành hai đường.

## Liên quan
- [[cdc-va-lakehouse]]
- [[linkedin-2015-brief-history-scaling]] (replica đọc qua Databus) · [[linkedin-2015-espresso]] · [[linkedin-2019-brooklin]] (thay Databus) · [[linkedin-2013-the-log]]
- [[event-driven-va-message-queue]] · [[pipeline-du-lieu-va-analytics]] · [[cache-va-invalidation]]
