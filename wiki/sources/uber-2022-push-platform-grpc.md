---
type: "source"
company: "Uber"
year: 2022
year_note: "Năm theo queue; bản Wayback sớm nhất 2022-08-16."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.uber.com/us/en/blog/ubers-next-gen-push-platform-on-grpc/"
tags: "gRPC, QUIC, SSE, Bidirectional streaming, Head-of-line blocking, Fallback"
concepts: ["notification-platform", "realtime-va-fan-out", "rpc-va-schema-evolution", "transport-protocol"]
fulltext: true
---
# RAMEN trên gRPC: đổi giao thức push mà giữ nguyên backend (Uber, 2022)

**[[uber]] · 2022 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://www.uber.com/us/en/blog/ubers-next-gen-push-platform-on-grpc/)

> Theo Uber, 2022.

## Bối cảnh
RAMEN giao message qua SSE và nhận ack bằng request riêng mỗi 30 giây. Offer gửi cho tài xế chỉ có hạn 30 giây, nên khi biết message bị mất thì đã quá muộn để gửi lại. Client tự viết cho từng ngôn ngữ cũng ngày càng khó bảo trì.

## Thay đổi chính
- **Stream hai chiều trên gRPC:** ack đi ngay trên cùng stream. Kèm theo đó là đo được RTT của từng message.
- **Chỉ thay mặt ngoài:** lưu trữ, điều phối và sharding theo user giữ nguyên. Uber không dựng backend riêng cho gRPC, vì mỗi user sẽ phải có hai bản cache và mailbox dễ lệch nhau.
- **Proxy gRPC riêng** đọc user ID trong metadata rồi chuyển tới đúng node.
- **Fallback trên app:** gRPC lỗi kết nối thì tự quay về SSE.

Hai phương án bị loại: tự làm trên HTTP/2 (gần như viết lại gRPC) và reactive streams (ít được duy trì, trong khi cả Uber đang chuyển sang gRPC).

Latency kết nối p95 giảm ít nhất 45%; tỉ lệ push thành công tăng ít nhất 1–2% trên mọi app.

## Điều đã hỏng khi rollout
- **Heartbeat timeout vì message lớn:** message trên 1 MB mất 20–50 giây trên kết nối Edge hoặc 3G và chặn heartbeat đứng sau. SSE không gặp lỗi này vì client đọc được từng phần. Bật gzip đưa về 5 giây.
- **Task chạy mãi:** có lúc callback ngắt kết nối không tới, timer heartbeat không bị huỷ và ăn hết CPU, bộ nhớ. Sửa bằng cách kiểm stream còn ghi được trước mỗi lần ghi.
- **Ghi đồng thời vào một stream:** `onNext` không thread-safe, phải tự lock.

## Cái giá
Head-of-line blocking vẫn còn trong một stream; Uber dự định dùng nhiều stream và tự đặt priority ở application layer. Message vẫn là JSON bên trong gRPC.

## Bài học cho SWE
- Khi message có hạn ngắn thì ack phải nhanh hơn hạn đó (vì nếu không, retry không bao giờ kịp).
- Khi heartbeat đi chung stream với dữ liệu thì giới hạn hoặc nén payload (vì message lớn trên kết nối chậm trông giống mất kết nối).
- Khi đổi giao thức ở client thì giữ đường fallback tự động (vì bản app đã phát hành không rollback nhanh được).

## Liên quan
- [[rpc-va-schema-evolution]]
- [[transport-protocol]]
- [[notification-platform]] · [[realtime-va-fan-out]]
- [[uber-2020-ramen-push-platform]] (kiến trúc và lý do ban đầu)
