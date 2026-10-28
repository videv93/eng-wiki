---
type: "source"
company: "Clear Street"
year: 2020
year_note: "Đăng khoảng 10/2020 (ví dụ trong bài có timestamp 2020-09-27; bài nói đã chạy production \"khoảng hai năm\" từ 2018). Bài ngoài sheet, lấy để trả lời câu hỏi mở về outbox ở production."
stage: "1. Khởi đầu"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://clearstreet.io/news/blog/transactional-outboxes"
tags: "Transactional outbox, CDC, Debezium, PostgreSQL WAL, Kafka, Avro, Schema Registry, Single Message Transform, Encapsulation, 2PC"
concepts: ["event-driven-va-message-queue", "giao-dich-phan-tan"]
fulltext: true
---
# Designing Clear Street's First Transactional Outbox Pattern

**[[clearstreet]] · 2020 · 1. Khởi đầu · Độ khó: Trung bình** — [bài gốc](https://clearstreet.io/news/blog/transactional-outboxes)

> Bài ngoài sheet. Clear Street là công ty hạ tầng môi giới chứng khoán (thành lập 2018). Bài hứa có phần sau kể các vấn đề gặp phải, nhưng wiki chưa tìm thấy (kiểm 2026-10-19).

## Bối cảnh
- Từ khi bắt đầu năm 2018, mỗi microservice có hai API: gRPC cho CRUD, và một **API streaming qua Kafka** phát lại chính các thay đổi đó để service phía sau khỏi phải poll.
- Bài toán: thao tác CRUD nằm trong một giao dịch PostgreSQL, còn publish lên Kafka là **tác dụng phụ**; làm sao để Kafka không lệch với DB khi có lỗi. Theo Clear Street, 2PC giải được về nguyên tắc nhưng chậm và phức tạp.

## Thay đổi chính
- **CDC bằng Debezium:** đọc WAL của Postgres và đẩy thay đổi lên Kafka; giao dịch commit thì thay đổi chắc chắn được phát, không phải tự xử lý các ca lỗi.
- **Nhưng không phát thẳng bảng nội bộ:** CDC thô đưa nguyên mô hình lưu trữ của service lên Kafka, phá đóng gói và trói API streaming vào schema DB. Họ thêm một lớp **outbox**:
  - Debezium chỉ nghe các bảng có hậu tố `events`.
  - Mọi event là message **Avro**; người viết service tự dựng message và ghi nó vào bảng `…-events` **trong cùng giao dịch** với thay đổi dữ liệu, kèm `schema_id` của Schema Registry và số `partition` Kafka đích.
  - Hai transformer tự viết cho Kafka Connect (`EventConverter`, `EventRouter`) bóc message Avro khỏi dòng được chèn và đẩy vào đúng partition.
- Đã chạy ở production khoảng hai năm (2018–2020). Phần lớn công sức tuỳ biến là để API streaming không dính vào DB, nên phải mã hoá/giải mã Avro trong đường đi của Debezium.

## Vì sao
- Outbox giữ được hai thứ cùng lúc: tính nguyên tử (event được ghi trong cùng giao dịch với dữ liệu) và đóng gói (người viết service chọn rõ khi nào phát, phát trường nào).

## Bài học cho SWE
- CDC thô là cách nhanh nhất để có event, nhưng biến schema DB thành hợp đồng công khai; outbox là lớp đệm rẻ.
- Đặt quy ước (hậu tố bảng, schema chuẩn) để công cụ chung xử lý mọi service giống nhau.
- Bài chưa kể incident hay chi phí vận hành (bảng outbox phình, connector lỗi, đổi schema); đó vẫn là phần thiếu.

## Liên quan
- [[neon-2025-postgres-as-platform]] (outbox trong Postgres, ví dụ giả định) · [[grammarly-2023-billing-platform]] (outbox chỉ được liệt kê)
- [[event-driven-va-message-queue]] · [[giao-dich-phan-tan]]
