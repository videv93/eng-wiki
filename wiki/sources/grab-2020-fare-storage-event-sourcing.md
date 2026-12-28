---
type: "source"
company: "Grab"
year: 2020
year_note: "Ngày đăng 2020-11-23 (datePublished)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.grab.com/democratising-fare-storage-at-scale-using-event-sourcing"
tags: "Event sourcing, CQRS, DynamoDB, Optimistic locking, Idempotency"
concepts: ["event-sourcing-va-cqrs", "mo-hinh-hoa-du-lieu", "giao-dich-phan-tan"]
fulltext: true
---
# Fare Storage của Grab: giá cước là một chuỗi event (Grab, 2020)

**[[grab]] · 2020 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.grab.com/democratising-fare-storage-at-scale-using-event-sourcing)

> Theo Grab, 2020.

## Bối cảnh
Grab lưu booking và fare chung một bảng quan hệ. Mỗi loại phí mới lại phải sửa hệ booking, bảng phình ra trong khi có hàng triệu booking mỗi ngày, và bảng chỉ giữ giá cuối nên khó tìm vì sao giá thay đổi.

## Thay đổi chính
Fare tách thành service riêng, lưu **chuỗi event** (cộng, trừ, đặt lại) cho mỗi booking trên DynamoDB, có cache cho các lượt đọc eventually consistent. Event ghi xong được đẩy ra message queue để lưu trữ và làm biên lai.

Cập nhật một fare:
1. Client đọc fare cùng version hiện tại, tự tính giá mới.
2. SDK gửi event kèm version đã đọc và một `transactionID` (UUID).
3. Service từ chối nếu version lệch; client đọc lại, tính lại, gửi lại.
4. Service báo trùng nếu `transactionID` đã có, nếu không thì ghi event.

**Metadata là bytes với service:** SDK serialize theo proto ở phía client, nên team thêm field mà không phải deploy storage service.

## Vì sao
- **Thứ tự quan trọng:** ở một số nơi, phí cầu đường không được giảm giá, nên event sau phụ thuộc event trước.
- **Optimistic locking:** xung đột hiếm (dưới 1% booking có yêu cầu đổi thanh toán giữa chuyến) và các booking độc lập với nhau.
- **Để client xử lý xung đột:** cách tính lại phụ thuộc business logic của từng loại phí, storage không nên biết.
- **Cần thêm `transactionID`:** retry với version cũ sẽ bị từ chối, nhưng client không biết do lần trước đã thành công hay do người khác vừa ghi.

## Cái giá
Mọi client phải qua SDK và tự viết logic tính lại. Bài không nêu latency đạt được, độ dài chuỗi event hay việc có dùng snapshot.

## Bài học cho SWE
- Khi nhiều service cùng sửa một giá trị thì lưu event kèm version thay vì ghi đè (vì vừa phát hiện được xung đột vừa có audit trail).
- Khi dùng optimistic locking có retry thì thêm idempotency key (vì lỗi version không cho biết lần ghi trước đã thành công hay chưa).

## Liên quan
- [[event-sourcing-va-cqrs]] · [[mo-hinh-hoa-du-lieu]] · [[giao-dich-phan-tan]]
- [[uber-2026-payments-platform-10-nam]] (cũng giữ changelog thay vì chỉ giá trị cuối)
