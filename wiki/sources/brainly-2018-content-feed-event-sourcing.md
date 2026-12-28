---
type: "source"
company: "Brainly"
year: 2018
year_note: "Năm theo bản Wayback sớm nhất (2018-08-06); toàn văn lấy từ bản Wayback 2026 của Medium."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://medium.com/engineering-brainly/scalable-content-feed-using-event-sourcing-and-cqrs-patterns-e09df98bf977"
tags: "Event sourcing, CQRS, PostgreSQL, At-least-once, Optimistic locking"
concepts: ["event-sourcing-va-cqrs", "event-driven-va-message-queue"]
fulltext: true
---
# Feed câu hỏi của Brainly bằng event sourcing và CQRS (Brainly, 2018)

**[[brainly]] · 2018 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://medium.com/engineering-brainly/scalable-content-feed-using-event-sourcing-and-cqrs-patterns-e09df98bf977)

> Theo Brainly, 2018.

## Bối cảnh
Service Feed của Brainly hiện các câu hỏi mới nhất, dựng từ event của nhiều microservice khác. Queue chỉ bảo đảm at-least-once và không bảo đảm thứ tự. Nếu `QuestionDeleted` đến trước `QuestionCreated`, cách làm đơn giản sẽ giữ câu hỏi đã xoá mãi mãi.

## Thay đổi chính
Mỗi event mang UUID và timestamp. Feed lưu event trước, tính state sau:
1. Consumer ghi event vào bảng `events` trên PostgreSQL; UUID là unique nên bản trùng bị loại.
2. Consumer đọc mọi event của câu hỏi đó, sắp theo timestamp và áp lần lượt để dựng `Question`.
3. Consumer tạo `ReadQuestion` gọn hơn và upsert vào bảng `read_questions`, chỉ khi version mới lớn hơn version đang có.
4. Ghi thua version thì trả lỗi và event được giao lại.

Event lỗi được retry với exponential backoff, quá mức thì vào dead letter queue có alert.

## Vì sao
- **Event store:** thứ tự đến không còn quan trọng, vì state luôn được dựng lại từ chuỗi đã sắp.
- **CQRS:** feed có hàng trăm triệu câu hỏi; dựng lại từ event cho mỗi lần đọc thì không kịp vài mili giây.
- **Version:** hai instance xử lý hai event của cùng câu hỏi có thể ghi read model ngược thứ tự. Version là số event đã áp, nên bản thiếu event không đè được bản đủ.
- **Timestamp thay cho counter chung trên Redis:** counter chính xác hơn, nhưng nếu dùng chung cho mọi service thì Redis thành single point of failure và bottleneck.

## Cái giá
Đồng hồ các host lệch nhau và timestamp có thể trùng, nên vẫn có một số ít event sai thứ tự; Brainly chấp nhận. Bài không nêu số event trên mỗi câu hỏi hay cách rút gọn event store.

## Bài học cho SWE
- Khi queue không bảo đảm thứ tự thì lưu event rồi dựng lại state, đừng áp thẳng lên bảng đọc (vì delete đến trước create sẽ mất tác dụng).
- Khi nhiều instance ghi cùng một read model thì gắn version và kiểm ngay trong câu lệnh ghi (vì đọc rồi mới ghi vẫn còn race condition).

## Liên quan
- [[event-sourcing-va-cqrs]] · [[event-driven-va-message-queue]]
- [[grab-2020-fare-storage-event-sourcing]] · [[mercari-2025-tich-hop-san-pham-b2c]] (chống trùng và sai thứ tự theo cách khác)
