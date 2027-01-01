---
type: "source"
company: "Zalando"
year: 2025
year_note: "Tháng 12/2025 theo đường dẫn của bài."
stage: "4. Điều chỉnh"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://engineering.zalando.com/posts/2025/12/contributing-to-debezium.html"
tags: "Debezium, PostgreSQL, Logical replication, WAL, Replication slot"
concepts: ["cdc-va-lakehouse", "failover-va-replica"]
fulltext: true
---
# Hai nơi cùng nhớ vị trí đọc: bản sửa WAL của Zalando làm người khác phải sync lại (Zalando, 2025)

**[[zalando]] · 2025 · 4. Điều chỉnh · Độ khó: Nâng cao** — [bài gốc](https://engineering.zalando.com/posts/2025/12/contributing-to-debezium.html)

> Theo Zalando, 2025.

## Bối cảnh
Zalando chạy hàng trăm stream đọc thay đổi từ Postgres bằng Debezium. Postgres giữ WAL cho tới khi **replication slot** tiến lên. Bảng được theo dõi mà không đổi gì thì slot đứng yên, trong khi việc khác vẫn sinh WAL, và đĩa đầy dần. Đây từng là vấn đề vận hành lớn nhất của họ.

Họ đã sửa ở driver JDBC: khi không còn thay đổi nào chờ, driver tự đẩy slot tới vị trí Postgres vừa báo. Chạy gần hai năm, không thấy mất dữ liệu.

Rồi bản Debezium mới **tắt cứng** tính năng đó. Zalando không nâng cấp được.

## Vì sao người khác gặp lỗi
Vị trí đọc được nhớ ở hai nơi: slot trong Postgres, và offset do Debezium lưu.

1. Driver đẩy slot qua đoạn WAL không liên quan.
2. Connector chưa lưu offset mới, vì còn chờ thay đổi kế tiếp.
3. Connector khởi động lại.
4. Offset **tụt lại** so với slot. Debezium coi như có thể mất dữ liệu và không chạy, dù chẳng mất gì.

Người dùng phải sync lại cả database. Zalando không gặp vì chỉ lưu offset trong bộ nhớ, khởi động lại là theo slot. Họ dám tin slot vì từ 2018 đã lo cho slot sống qua failover.

## Thay đổi chính
Hai tuỳ chọn mới, có từ Debezium 3.4.0:

- **`lsn.flush.mode`:** ai được đẩy slot. Mặc định chỉ connector; `connector_and_driver` bật lại bản sửa.
- **`offset.mismatch.strategy`:** lệch thì tin ai.

| Giá trị | Khi lệch |
|---|---|
| `no_validation` (mặc định) | Không kiểm; WAL đã xoá thì Postgres báo lỗi |
| `trust_offset` | Offset tụt lại so với slot thì dừng và báo lỗi |
| `trust_slot` | Theo slot |
| `trust_greater_lsn` | Theo bên tiến xa hơn |

Cấu hình cũ tự đổi sang giá trị tương ứng, nên không ai bị gãy.

## Cái giá
Tin slot nghĩa là bỏ qua đoạn giữa offset và slot. Ai cần phát hiện slot bị đổi ngoài ý muốn thì phải chọn `trust_offset`.

## Bài học cho SWE
- Khi một vị trí được lưu ở hai nơi thì nói rõ bên nào thắng (vì sớm muộn chúng sẽ lệch).
- Khi bản sửa chạy tốt ở chỗ mình mà hỏng ở chỗ khác thì tìm giả định riêng của mình (vì ở đây đó là việc tin slot).

## Liên quan
- [[cdc-va-lakehouse]] · [[failover-va-replica]]
- [[planetscale-2025-postgres-ha-cdc]] (replication slot và failover) · [[zalando-2022-transactional-outbox-dynamodb]]
