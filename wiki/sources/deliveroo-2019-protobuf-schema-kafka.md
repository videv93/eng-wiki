---
type: "source"
company: "Deliveroo"
year: 2019
year_note: "Bài đăng 5/2/2019, theo đường dẫn."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://deliveroo.engineering/2019/02/05/improving-stream-data-quality-with-protobuf-schema-validation.html"
tags: "Protobuf, Kafka, Schema registry, Schema evolution, CI"
concepts: ["rpc-va-schema-evolution", "event-driven-va-message-queue"]
fulltext: true
---
# Schema Protobuf cho Kafka: CI giữ tương thích, API chặn message sai topic (Deliveroo, 2019)

**[[deliveroo]] · 2019 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://deliveroo.engineering/2019/02/05/improving-stream-data-quality-with-protobuf-schema-validation.html)

> Theo Deliveroo, 2019.

## Bối cảnh
Deliveroo tách monolith thành microservices, nói với nhau qua Kafka. Trước đó họ gửi JSON, và một thay đổi vô ý ở bên gửi là đủ làm hỏng bên nhận.

Họ xét ba định dạng có schema. Thrift bị loại vì dự án mở ít hoạt động và tài liệu kém. Avro bị loại vì chỉ sinh code cho JVM, trong khi họ còn dùng Go và Ruby. Còn lại Protobuf.

## Luật kiểm trong CI
Protobuf chỉ gửi đi **số** của field, nên đổi nghĩa một con số là đọc sai dữ liệu cũ mà không báo lỗi. Test chạy ở mỗi commit chặn:
- đổi số hoặc đổi kiểu của field;
- xoá field mà không ghi tên và số vào danh sách `reserved`;
- đổi tên field. Protobuf cho phép, nhưng JSON sinh từ schema thì hỏng.

Test so schema trong phạm vi một pull request, không so trực tiếp phiên bản đầu với phiên bản cuối.

## Ràng buộc schema với topic
Biết message này nghĩa là gì chưa đủ; consumer cần tin topic này **chỉ** có loại message đó.
1. Schema khai báo tên topic ngay trong định nghĩa.
2. Mọi service phải ghi qua Producer API; ACL của Kafka chặn đường khác.
3. API đối chiếu khoá của bên gửi, topic và schema. Lệch thì trả 400.

## Đưa schema tới API
Lúc đầu, mỗi lần schema đổi là phải nâng thư viện và deploy lại API, quá chậm. Giờ schema mới được đóng thành một file binary trên S3, và API được gọi để nạp lại mà không ngừng.

## Cái giá
Producer API nằm trên mọi write path. Bài không nêu latency thêm hay chuyện gì xảy ra khi nó hỏng.

## Bài học cho SWE
- Khi nhiều team chung một bộ schema thì để CI giữ luật (vì không ai nhớ hết luật lúc đang sửa tính năng).
- Khi xoá field thì giữ chỗ con số của nó (vì dùng lại sẽ làm message cũ bị hiểu sai).

## Liên quan
- [[rpc-va-schema-evolution]] · [[event-driven-va-message-queue]]
- [[warpstream-2025-schema-linking]] · [[meta-2022-tulip]]
