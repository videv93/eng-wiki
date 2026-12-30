---
type: "source"
company: "Redpanda"
year: 2026
year_note: "Ngày đăng 2026-06-25 (trên trang)."
stage: "4. Điều chỉnh"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.redpanda.com/blog/kafka-log-compaction-bug-fix-streaming"
tags: "Log compaction, Tombstone, Kafka transaction, Replica divergence"
concepts: ["hardware-failure-va-data-corruption", "event-driven-va-message-queue", "storage-engine"]
fulltext: true
---
# Compaction xoá quá sớm: replica quay lại mang theo dữ liệu đã xoá (Redpanda, 2026)

**[[redpanda]] · 2026 · 4. Điều chỉnh · Độ khó: Nâng cao** — [bài gốc](https://www.redpanda.com/blog/kafka-log-compaction-bug-fix-streaming)

> Theo Redpanda, đối thủ của Kafka. Lỗi tái hiện bằng script công khai trên Kafka 3.9–4.2; bài không kể ca nào ở production.

## Bối cảnh
Topic compacted chỉ giữ giá trị mới nhất của mỗi key. Muốn xoá key thì ghi một **tombstone**. Transaction cũng để lại một marker COMMIT hoặc ABORT. Kafka dọn cả hai loại sau một khoảng chờ, mặc định 24 giờ.

## Chuỗi hỏng
1. Broker 2 tắt lâu hơn khoảng chờ.
2. Broker 1 và 3 nhận tombstone, compaction xoá giá trị cũ, rồi xoá luôn tombstone.
3. Broker 2 quay lại. Leader không còn tombstone để gửi, nên broker 2 giữ nguyên giá trị cũ.
4. Broker 2 lên làm leader, và consumer thấy lại dữ liệu đã xoá.

Mất marker của transaction còn tệ hơn. Broker 2 gặp marker kế tiếp của cùng producer và áp nhầm cho transaction trước:
- dữ liệu đã **abort** được giao như đã commit;
- dữ liệu đã **commit** biến mất;
- hoặc partition đứng yên với consumer chỉ đọc dữ liệu đã commit.

## Vì sao
Mỗi broker tự compact log của mình, và điều kiện an toàn dựa trên **thời gian**. Khoảng chờ chỉ đoán rằng mọi replica đã kịp nhận, không hỏi lại.

## Thay đổi chính
Redpanda thay phép đoán bằng một phép hỏi. Mỗi replica báo mình đã compact sạch tới offset nào. Leader lấy giá trị **nhỏ nhất**, tính cả replica đang tắt theo số cuối cùng biết được, rồi gửi lại cho mọi replica. Tombstone chỉ được xoá dưới mốc đó, và mốc không bao giờ lùi. Marker của transaction có một mốc riêng tương tự.

## Cái giá
Một replica tắt lâu thì mốc đứng yên, tombstone và marker tích lại trên cả cluster. Redpanda chọn vậy: đúng là bắt buộc, dọn dẹp chỉ là cố gắng.

## Bài học cho SWE
- Khi xoá dấu vết của một lần xoá thì chờ mọi replica xác nhận (vì hết giờ không chứng minh ai đã nhận).
- Khi đưa một replica tắt lâu trở lại thì so thời gian tắt với hạn giữ tombstone (vì quá hạn thì nó có thể mang dữ liệu cũ về).

## Liên quan
- [[storage-engine]]
- [[hardware-failure-va-data-corruption]] · [[event-driven-va-message-queue]]
- [[allegro-2024-couchbase-ttl-replication-lag]] (cũng là dữ liệu đã xoá sống lại)
