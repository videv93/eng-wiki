---
type: "source"
company: "WarpStream"
year: 2024
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.warpstream.com/blog/kafka-kv-store"
tags: "Kafka, Compacted topic, Log compaction, Object storage, GET request"
concepts: ["idempotency-va-dedup", "storage-engine", "tach-compute-va-storage"]
fulltext: true
---
# Compacted topic trên object storage: đọc hai lượt mà chỉ trả hai lần GET (WarpStream, 2024)

**[[warpstream]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://www.warpstream.com/blog/kafka-kv-store)

> Bài của nhà cung cấp; ví dụ là bài toán giả định, không phải số đo.

## Bối cảnh
Compacted topic của Kafka chỉ cần giữ bản ghi mới nhất cho mỗi key. Consumer offset, Schema Registry và Kafka Streams đều dựa vào nó.

Nghe đơn giản, nhưng tài liệu Kafka không hứa sẽ xoá hết bản cũ. Lý do là bộ nhớ: muốn chắc chắn thì phải nhớ mọi key, hoặc sort ngoài đĩa.

## Ví dụ để thấy bộ nhớ đi đâu
Một tỉ bản ghi 1.000 byte, một triệu key khác nhau, mỗi lần compaction được dùng 128 MB RAM.

| Cách | Số key nhớ được với 128 MB |
|---|---|
| Giữ cả bản ghi trong RAM | khoảng 129.000 |
| Đọc hai lượt, chỉ nhớ key và offset | gần 3 triệu |
| Đọc hai lượt, nhớ hash 16 byte và offset (Kafka) | hơn 5 triệu, key dài bao nhiêu cũng được |

Lượt đầu ghi lại offset mới nhất của mỗi key, lượt hai chỉ chép bản ghi có đúng offset đó.

## Vì sao WarpStream không chép nguyên cách này
Kafka có file trên đĩa cục bộ, nên quay về đầu file là miễn phí. WarpStream đọc thẳng từ object storage, mỗi lần quay lại là một GET phải trả tiền. File của họ còn trộn hàng nghìn partition, nên số GET nhân theo số partition.

## Thay đổi chính
1. Agent mở mỗi file đầu vào thành **hai stream** đọc từ đầu.
2. Stream thứ nhất chạy trước qua một partition và dựng bảng hash → offset.
3. Stream thứ hai chạy qua cùng partition, tra bảng, chép bản ghi còn sống.
4. Hai con trỏ gặp nhau ở đầu partition kế, rồi lặp lại.

Mỗi file tốn đúng hai GET, dù có bao nhiêu partition.

## Cái giá
Vẫn đọc và giải mã dữ liệu hai lần. Bộ nhớ vẫn tăng theo số key, và compaction để lại lỗ trong dãy offset nên phải đổi cả định dạng file.

## Bài học cho SWE
- Khi đưa một thuật toán từ đĩa lên object storage thì đếm số request trước (vì seek vốn miễn phí nay có giá).
- Khi dedup trong RAM có hạn thì nhớ hash và vị trí thay vì dữ liệu (vì số key nhớ được tăng hàng chục lần).

## Liên quan
- [[idempotency-va-dedup]] · [[storage-engine]] · [[tach-compute-va-storage]]
- [[warpstream-2025-don-rac-object-storage]] · [[redpanda-2026-kafka-compaction-lech-replica]]
