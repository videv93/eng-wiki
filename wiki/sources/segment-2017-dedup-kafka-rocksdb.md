---
type: "source"
company: "Segment"
year: 2017
year_note: "Trang gốc không ghi ngày; bản sao trên blog Twilio ghi 29/6/2017."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://segment.com/blog/exactly-once-delivery/"
tags: "Kafka, RocksDB, Deduplication, Bloom filter, Exactly-once"
concepts: ["idempotency-va-dedup", "event-driven-va-message-queue"]
fulltext: true
---
# Bỏ event trùng trong cửa sổ bốn tuần, với 60 tỉ khoá trên đĩa (Segment, 2017)

**[[segment]] · 2017 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://segment.com/blog/exactly-once-delivery/)

> Số liệu là theo Segment, sau ba tháng chạy production.

## Bối cảnh
App trên điện thoại gửi event rồi mất network trước khi nhận trả lời. Nó gửi lại, và Segment nhận hai lần. Khoảng **0,6%** event trong bốn tuần là bản trùng, đủ làm lệch số doanh thu của khách.

Bản cũ giữ mọi ID trong Memcached. Tốn RAM, và phải chọn giữa chịu lỗi thỉnh thoảng hoặc trả gấp đôi cho replica dự phòng.

## Đường đi của một event
1. API gắn `messageId` nếu client chưa có, rồi ghi vào Kafka, **chia partition theo ID đó**.
2. Mỗi worker đọc các partition của mình. Bản trùng luôn tới đúng worker cũ, nên không cần database chung.
3. Worker hỏi RocksDB trên đĩa EBS của mình xem ID đã có chưa.
4. Chưa có thì ghi ID và đẩy event sang topic đầu ra. Có rồi thì bỏ qua.

Hầu hết ID là mới, đúng trường hợp bloom filter giỏi nhất: trả lời "chắc chắn chưa có" mà không đọc đĩa.

## Worker chết giữa chừng thì sao
Ghi RocksDB, đẩy ra Kafka và xác nhận đầu vào là ba việc, không có transaction chung. Segment chọn **topic đầu ra làm source of truth**: khi khởi động lại, worker đọc nó trước rồi sửa RocksDB cho khớp.

## Xoá theo dung lượng, không theo thời gian
Đặt trần cho mỗi RocksDB và xoá ID cũ nhất trước. Tải tăng vọt thì cửa sổ dedup ngắn lại thay vì hệ thống sập; ngắn dưới 24 giờ thì gọi on-call.

## Kết quả
1,5 TB khoá, khoảng 60 tỉ ID, 200 tỉ message đã đi qua.

## Cái giá
Chỉ chặn được bản trùng trong cửa sổ. Bản tới muộn hơn vẫn lọt, và khi tải cao thì cửa sổ co lại.

## Bài học cho SWE
- Khi dedup ở quy mô lớn thì chia partition theo chính ID (vì mỗi worker chỉ cần nhớ phần của mình).
- Khi phải bỏ bớt thì chọn trước thứ nào co lại (vì ở đây cửa sổ ngắn hơn vẫn tốt hơn hết bộ nhớ).

## Liên quan
- [[idempotency-va-dedup]] · [[event-driven-va-message-queue]]
- [[segment-2018-centrifuge]] · [[mixpanel-2019-dedup-luc-doc]] (chọn ngược lại: dedup lúc đọc)
