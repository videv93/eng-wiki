---
type: "source"
company: "WarpStream"
year: 2023
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "2. Tăng trưởng"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.warpstream.com/blog/unlocking-idempotency-with-retroactive-tombstones"
tags: "Kafka, Idempotent producer, Metadata store, Object storage, Property testing"
concepts: ["idempotency-va-dedup", "tach-compute-va-storage", "event-driven-va-message-queue"]
fulltext: true
---
# Ghi trùng cứ để đó, lúc commit metadata mới bỏ (WarpStream, 2023)

**[[warpstream]] · 2023 · 2. Tăng trưởng · Độ khó: Nâng cao** — [bài gốc](https://www.warpstream.com/blog/unlocking-idempotency-with-retroactive-tombstones)

> Bài của nhà cung cấp, kể cách làm sản phẩm của họ; không có số đo latency.

## Bối cảnh
Trong Kafka, producer gửi kèm ID và số thứ tự tăng dần cho mỗi batch. Broker làm leader của partition nhớ các số đó, nên nhận ra batch gửi lại.

WarpStream không có leader. Agent nào cũng nhận được ghi, gom batch của nhiều client chừng 100 ms thành một file rồi đưa lên object storage. Lúc ghi file, Agent **không biết** batch nào là trùng.

## Phương án bị loại
Hỏi metadata store trước khi ghi. Cách này thêm một round-trip, và Agent phải giữ lock cho các batch chưa trùng. Agent chết thì producer phải chờ lock hết hạn.

## Thay đổi chính
1. Agent ghi file lên object storage, kể cả batch trùng.
2. Agent xin metadata store commit file.
3. Metadata store so số thứ tự với 5 batch gần nhất đã commit, và bỏ batch trùng khỏi danh sách.
4. Khi đọc, Agent luôn hỏi metadata store phải đọc batch nào, nên batch bị bỏ không bao giờ được trả ra.
5. Compaction về sau mới xoá thật.

Làm được vậy vì thứ tự trong log vốn do metadata store quyết định lúc commit, không theo vị trí trong file.

## Vấn đề lộ ra khi đo
Bật tính năng này thì latency xấu đi rõ. Bình thường Agent gộp các batch nhỏ ngay lúc ghi. Giờ thì không được, vì batch đã gộp thì không bỏ riêng một phần. Một file có thể chứa hơn 40 batch cho một partition, và Agent xin cache từng batch bằng một RPC. Sửa bằng cách xin cả nhóm trong một RPC.

Họ bắt được sớm vì benchmark cố ý dùng client cấu hình tệ.

## Kiểm chứng
Test tự bơm lỗi với bốn thư viện Kafka, hỏng ngay khi thấy một bản trùng.

## Cái giá
Batch trùng chiếm chỗ tới lần compaction sau. Đây cũng không phải exactly-once từ đầu tới cuối.

## Bài học cho SWE
- Khi mọi lượt đọc đều đi qua metadata thì đặt dedup ở lúc commit (vì dữ liệu ghi thừa mà không ai thấy thì vô hại).
- Khi benchmark thì thêm client cấu hình xấu (vì batch nhỏ mới làm lộ số RPC).

## Liên quan
- [[idempotency-va-dedup]] · [[tach-compute-va-storage]] · [[event-driven-va-message-queue]]
- [[jepsen-2022-redpanda-21-10-1]] · [[mixpanel-2019-dedup-luc-doc]] (cùng ý: không xoá, chỉ không đọc)
