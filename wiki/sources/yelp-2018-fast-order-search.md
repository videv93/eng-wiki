---
type: "source"
company: "Yelp"
year: 2018
year_note: "Ngày đăng 2018-06-01 (hiện trong bài)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineeringblog.yelp.com/2018/06/fast-order-search.html"
tags: "Elasticsearch, CDC, Flink, Kafka, Denormalization, Audit"
concepts: ["mo-hinh-hoa-du-lieu", "event-driven-va-message-queue", "ha-tang-tim-kiem", "stream-processing", "order-inventory-va-reservation"]
fulltext: true
---
# Order search ở Yelp: document denormalize dựng từ binlog (Yelp, 2018)

**[[yelp]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineeringblog.yelp.com/2018/06/fast-order-search.html)

> Theo Yelp, 2018.

## Bối cảnh
Nền tảng giao dịch của Yelp có hàng chục triệu order. MySQL vừa giữ state machine của order vừa phục vụ trang lịch sử, trang này phải join bốn bảng và với một số user mất vài giây. Index hay materialized view chỉ giải được một trang, không giải được nhu cầu search chung.

## Thay đổi chính
MySQL giữ phần ghi; **Elasticsearch** giữ một document order đã denormalize từ hơn 15 bảng.
1. Data pipeline đọc binlog của MySQL và đẩy thay đổi của từng bảng vào Kafka.
2. Order Assembler chỉ nghe bảng `Order`, bỏ qua state trung gian; gặp state cuối thì đọc MySQL để dựng document.
3. Document vào một topic trung gian có log compaction, retention vô hạn.
4. Elasticpipe (Flink) ghi topic đó vào Elasticsearch bằng upsert theo message key.
5. Auditor chạy hằng đêm, dùng binary search trên khoảng ID để tìm document thiếu với `O(log n)` query.

## Vì sao
- **Chỉ nghe một bảng:** ghép từng stream riêng có thể tạo ra document chưa từng tồn tại trong MySQL, vì một transaction sửa hai bảng sẽ hiện thành hai bước. Mọi thay đổi của order đều chạm bảng `Order`, nên bảng này đủ làm tín hiệu.
- **Topic trung gian:** ghi lại index từ đây mất vài giờ, còn dựng lại từ đầu mất vài ngày.
- **Không ghi thẳng khi xử lý order:** Elasticsearch lỗi thì hoặc chặn order, hoặc mất dữ liệu.

## Cái giá
- Mỗi order xong tốn thêm lượt đọc MySQL, và cách này hỏng nếu có thay đổi không chạm bảng `Order`.
- Dữ liệu trễ 10–20 giây. App gửi kèm ID order gần nhất; Elasticsearch chưa có thì backend đọc MySQL.
- Auditor không phát hiện nội dung document bị sai.

## Bài học cho SWE
- Khi dựng read model từ nhiều bảng thì chọn một bảng làm tín hiệu rồi đọc lại toàn bộ (vì ghép từng stream tạo ra trạng thái chưa từng có).
- Khi thêm field vào document denormalize thì tính cả giá: schema dễ vỡ hơn và pipeline thêm một lần join.
- Khi index là bản dẫn xuất thì giữ một log đã ghép sẵn để dựng lại, và kiểm thiếu hụt định kỳ (vì mất document không tự báo lỗi).

## Liên quan
- [[order-inventory-va-reservation]]
- [[mo-hinh-hoa-du-lieu]] · [[event-driven-va-message-queue]] · [[ha-tang-tim-kiem]] · [[stream-processing]]
- [[grab-2022-orders-oltp-olap]] (cũng tách kho order theo cách đọc)
