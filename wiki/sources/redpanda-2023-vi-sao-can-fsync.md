---
type: "source"
company: "Redpanda"
year: 2023
year_note: "Năm theo queue; bản trích không có ngày đăng."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.redpanda.com/blog/why-fsync-is-needed-for-data-safety-in-kafka-or-non-byzantine-protocols"
tags: "fsync, Raft, Kafka, Replication, Byzantine fault"
concepts: ["failover-va-replica"]
fulltext: true
---
# Replication không thay được fsync: một node mất dữ liệu là đủ để cả cluster mất (Redpanda, 2023)

**[[redpanda]] · 2023 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://www.redpanda.com/blog/why-fsync-is-needed-for-data-safety-in-kafka-or-non-byzantine-protocols)

> Theo Redpanda, đối thủ cạnh tranh của Kafka. Thí nghiệm cắt log bằng tay, không phải incident thật.

## Bối cảnh
Hệ điều hành nhận lệnh ghi rồi báo xong trước khi dữ liệu xuống đĩa. Mất điện lúc đó là mất phần vừa ghi. `fsync` chờ tới khi xuống đĩa thật, nên chậm hơn.

Nhiều người lập luận rằng có ba replica ở ba zone thì không cần `fsync`, vì khó mất điện cả ba cùng lúc. Bài này phản bác lập luận đó.

## Vì sao một node là đủ
Raft, Paxos và ISR đều giả định node chết rồi sống lại **với đúng dữ liệu trước khi chết**. Bỏ `fsync` là phá giả định đó: node quay lại mà đã quên điều nó từng xác nhận.

Ba node A, B, C:
1. A bị cô lập. Client ghi 1 tới 5; B và C xác nhận.
2. B bị cô lập. C mất điện, sống lại chỉ còn 1 tới 3.
3. A nối lại với C. Hai trên ba node là đa số, nên cluster chạy tiếp.
4. Không ai trong hai node biết từng có 4 và 5. **Bản ghi đã xác nhận biến mất.**

Không lúc nào có quá một node mất dữ liệu. Muốn an toàn thì A và C phải từ chối phục vụ, tức là mất availability mà protocol đã hứa.

## Thử trên Kafka
Kafka mặc định không `fsync`. Họ dựng ba broker 3.4.0, ghi mười bản ghi với `acks=all`, dừng các node theo kịch bản trên và cắt 10 byte cuối file log. Sau khi hồi phục, bản ghi mới nhận offset 9, đúng chỗ của bản ghi thứ mười đã mất.

## Các lựa chọn
- **`fsync` trước khi xác nhận:** Redpanda chọn cách này cho `acks=all`.
- **Protocol chịu lỗi Byzantine:** cần 3n+1 node, phức tạp và chưa đủ chín. Chỉ tăng replication factor lên bốn thì không giúp gì.

## Cái giá
`fsync` làm giảm throughput và tăng latency. Bài không đo mức giảm.

## Bài học cho SWE
- Khi dùng hệ có replication thì kiểm nó xác nhận trước hay sau `fsync` (vì số replica không nói lên điều đó).

## Liên quan
- [[failover-va-replica]]
- [[jepsen-2025-nats-2-12-1]] (Jepsen kiểm một hệ dùng Raft khi file trên node hỏng)
