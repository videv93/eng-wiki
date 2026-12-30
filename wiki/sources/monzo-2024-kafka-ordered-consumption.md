---
type: "source"
company: "Monzo"
year: 2024
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://monzo.com/blog/vertically-scaling-ordered-consumption-using-kafka"
tags: "Kafka, Ordering, Partition key, Dead letter"
concepts: ["event-driven-va-message-queue"]
fulltext: true
---
# Giữ thứ tự theo key mà vẫn xử lý song song trong partition Kafka (Monzo, 2024)

**[[monzo]] · 2024 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://monzo.com/blog/vertically-scaling-ordered-consumption-using-kafka)

> Theo Monzo, 2024.

## Bối cảnh
Phần lớn consumer ở Monzo không cần thứ tự nên dùng chế độ "unordered concurrent". Nhưng một số batch lớn về thanh toán cần thứ tự (tiền lương vào phải xử lý trước lệnh trừ tiền) hoặc loại trừ lẫn nhau theo key. Chúng chỉ còn hai cách: đọc tuần tự và thêm partition, hoặc chạy song song rồi lấy distributed lock cho từng key, rất đắt.

## Vì sao không thêm partition
- Khi thêm partition, nếu consumer chưa rebalance xong mà producer đã ghi vào partition mới thì consumer nhảy tới offset mới nhất và bỏ qua message.
- Partition tốn metadata và CPU, rebalance đắt hơn, và không gỡ bớt được.
- Buộc chạy nhiều pod nhỏ.
- Không giúp gì cho backlog đã nằm sẵn trong topic.

## Thay đổi chính
1. Producer đặt partition key là thứ cần giữ thứ tự.
2. Consumer giữ một distributed lock sống lâu trên mỗi partition, vì sau rebalance consumer đời cũ có thể vẫn đang đọc song song.
3. Trong process, một message chỉ được đưa vào xử lý khi không có message cùng key đang chạy (local lock), theo đúng thứ tự trong log.
4. Offset chỉ tiến khi mọi message trước đã xong; goroutine không chạy quá xa offset đã commit.

## Cái giá
- Gặp message có key đang bị giữ thì mọi goroutine đứng chờ, không lấy việc khác. Monzo cố ý làm đơn giản vì ít khi cùng key đến sát nhau.
- Bắt buộc có dead letter: khi lỗi, chấp nhận mất thứ tự cho message đó thay vì chặn cả queue chờ người xử lý.

Bài không nêu số đo throughput trước và sau.

## Bài học cho SWE
- Khi cần thứ tự chỉ trong từng key thì song song giữa các key trong một partition (vì thêm partition là đường một chiều).
- Khi thứ tự và tiến độ xung đột thì quyết trước message lỗi đi đâu (vì mặc định là cả partition đứng lại).

## Liên quan
- [[event-driven-va-message-queue]]
- [[monzo-2024-queue-tren-kafka]] (thư viện queue nền)
