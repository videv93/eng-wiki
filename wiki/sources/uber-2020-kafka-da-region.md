---
type: "source"
company: "Uber"
year: 2020
year_note: "Năm theo queue; trang tải được không có ngày đăng."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://eng.uber.com/kafka/"
tags: "Kafka, uReplicator, Offset mapping, Active/active, Active/passive"
concepts: ["event-driven-va-message-queue", "do-tin-cay-va-multi-region"]
fulltext: true
---
# Kafka đa region: chuyển consumer sang region khác thì đọc tiếp từ offset nào (Uber, 2020)

**[[uber]] · 2020 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://eng.uber.com/kafka/)

> Theo Uber, 2020. Bài không nêu thời gian failover hay số message bị đọc lại.

## Bối cảnh
Kafka ở Uber chuyển hàng nghìn tỉ message mỗi ngày, và nhiều service dựa vào nó khi phải đổi region. Mỗi region có hai loại cluster:
- **Regional:** producer ghi vào đây. Cluster hỏng thì producer ghi sang region khác.
- **Aggregate:** gom message từ mọi region, do uReplicator copy async sang.

## Hai kiểu đọc
**Active/active:** mỗi region tự đọc cluster aggregate của mình và tự tính. Giá động chạy theo kiểu này: job Flink ở cả hai region cùng tính, nhưng chỉ region chính ghi kết quả. State của job quá lớn để sync giữa các region, nên tính hai lần rẻ hơn copy. Region chính hỏng thì đổi vai.

**Active/passive:** mỗi lúc chỉ một region đọc, dành cho thanh toán và audit. Khi chuyển, consumer phải biết đọc tiếp từ đâu.

## Vì sao offset không dùng lại được
Message từ region gần tới cluster aggregate trước message từ region xa. Vì vậy cùng một bộ message nằm **khác thứ tự** ở hai cluster, và offset 6 bên này không phải offset 6 bên kia. Đọc từ cuối thì mất message, đọc từ đầu thì tồn đọng quá nhiều.

## Dịch offset
1. Trong lúc copy, uReplicator định kỳ ghi lại cặp offset nguồn và đích.
2. Các cặp này nằm trong một database active/active.
3. Với vị trí hiện tại của consumer, service tìm cặp gần nhất cho **từng** region nguồn.
4. Mỗi cặp được dịch sang offset ở cluster aggregate bên kia.
5. Lấy offset **nhỏ nhất** trong số đó.
6. Một job định kỳ sync kết quả sang region kia, nên lúc failover đã có sẵn.

Lấy số nhỏ nhất vì không được bỏ sót message của nguồn nào.

## Cái giá
Consumer sẽ đọc lại một số message đã xử lý. Active/active thì tốn gấp đôi phần tính toán. Failover cũng mới ở mức cả region; mất riêng một cluster thì họ chưa giải xong.

## Bài học cho SWE
- Khi consumer có thể đổi cluster thì lưu ánh xạ offset ngay lúc replicate (vì sau đó không suy ra được từ con số offset).
- Khi state quá lớn để copy giữa các region thì tính nó ở cả hai nơi từ cùng một input (vì input đã được replicate sẵn).

## Liên quan
- [[event-driven-va-message-queue]] · [[do-tin-cay-va-multi-region]]
- [[ebay-2020-kafka-dr]] (cùng năm, bốn phương án và chỗ mất thứ tự) · [[uber-2021-exactly-once-quang-cao]]
