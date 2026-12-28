---
type: "source"
company: "Meta"
year: 2017
year_note: "Ngày đăng 2017-08-31 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 60)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2017/08/31/core-infra/logdevice-a-distributed-data-store-for-logs/"
tags: "LogDevice, Distributed log, Sequencer, Epoch, Node set, Non-deterministic placement, Rebuilding, LogsDB, RocksDB"
concepts: ["event-driven-va-message-queue", "failover-va-replica", "data-retention-va-xoa-du-lieu"]
fulltext: true
---
# LogDevice: a distributed data store for logs (2017)

**[[meta]] · 2017 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2017/08/31/core-infra/logdevice-a-distributed-data-store-for-logs/)

> Số liệu là "theo Facebook", năm 2017.

## Bối cảnh
- Log (chuỗi record bất biến có thứ tự) nối các stage pipeline, giữ index đồng nhất với database, làm write-ahead log. Hai lời hứa khó giữ ở quy mô lớn: lưu bền, high availability, và một thứ tự toàn phần đọc lặp lại được. Workload đa dạng: ghi phải luôn sẵn sàng (logger không có chỗ gửi tạm), vài log có thể spike gấp 10 lần, và thỉnh thoảng có backfill đọc lại hàng giờ hay hàng ngày dữ liệu khi hệ phía sau hỏng.

## Thay đổi chính
- **Mô hình dữ liệu nới lỏng:** log theo record, chỉ append, cắt đuôi theo thời gian hoặc dung lượng; số thứ tự (LSN) có thể có khoảng trống. Không theo POSIX nên có điểm cân bằng tốt hơn giữa availability, độ bền và performance.
- **Tách sequencing khỏi storage:** mỗi log một sequencer chỉ phát số tăng dần; bản sao record (thường 2–3) đặt được trên bất kỳ node nào trong node set của log, không cần name node. Reader kết nối mọi node trong node set, client library sắp xếp lại và bỏ trùng; copy set trong header để chỉ một node gửi mỗi record.
- **LSN = (epoch, offset):** sequencer mới nhận epoch mới từ epoch store (ZooKeeper), nên số mới luôn lớn hơn mà không cần đọc dữ liệu đã lưu.
- **Rebuilding nhiều-nhiều:** mọi node vừa cho vừa nhận bản sao, khôi phục replication factor ở 5–10 GB/giây, điều phối qua một event log nội bộ.
- **LogsDB:** trên RocksDB, mỗi partition là một column family; mọi ghi vào partition mới nhất nên I/O gần như tuần tự, chạy tốt cả trên HDD. Đủ số file thì mở partition mới thay vì compaction; xoá partition cũ để lấy chỗ.

## Vì sao
- Nhiều lựa chọn đặt bản sao giúp vẫn ghi được khi nhiều node chết hoặc chậm và chịu spike trên một log. Dùng cho Scribe (theo Facebook hơn 1 TB/giây lúc cao điểm), index phụ của TAO (latency khoảng 10 ms) và pipeline ML.

## Bài học cho SWE
- Tách ai quyết định thứ tự khỏi nơi lưu dữ liệu để vừa giữ thứ tự vừa linh hoạt chỗ đặt.

## Liên quan
- [[data-retention-va-xoa-du-lieu]]
- [[event-driven-va-message-queue]] · [[failover-va-replica]]
- [[meta-2019-scribe]] · [[meta-2019-delos]] · [[meta-2013-rocksdb]] · [[meta-2013-tao]]
