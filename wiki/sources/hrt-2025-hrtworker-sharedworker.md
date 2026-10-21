---
type: "source"
company: "Hudson River Trading"
year: 2025
year_note: "Ngày đăng 2025-11-24 (datePublished trong bản Wayback 2026-01). Ngoài sheet; lấy toàn văn qua Wayback 2026 vì Cloudflare chặn."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://www.hudsonrivertrading.com/hrtbeat/hrtworker-a-sharedworker-framework/"
tags: "SharedWorker, MessageChannel, MessagePort, structured clone, internal ops GUI, dashboard builder, widgets, deduplicated data loading, RPC over postMessage, AsyncGenerator streaming, TypeScript decorators, cancellation"
concepts: ["kien-truc-frontend", "realtime-va-fan-out"]
fulltext: true
---
# HRTWorker: A SharedWorker Framework

**[[hudson-river-trading]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.hudsonrivertrading.com/hrtbeat/hrtworker-a-sharedworker-framework/)

## Bối cảnh
- Đội Fullstack của HRT xây bộ web app nội bộ **"Ops GUIs"** cho đội Run The Day và các đội khác theo dõi, phản ứng với trạng thái giao dịch trong ngày: trạng thái process, reject từ sàn, kết quả health check, cập nhật dưới một giây. Kèm một trình dựng dashboard WYSIWYG gồm các widget tóm tắt dữ liệu của app đầy đủ.
- Người dùng thường mở dashboard riêng cùng vài GUI cố định; mỗi tab nạp và xử lý cùng một lượng dữ liệu lớn.
- Ràng buộc: tránh nạp và xử lý trùng **mà không đại tu frontend stack** (không chuyển sang framework phía server, không bắt hệ giao dịch biết về frontend).

## Thay đổi chính
- Dùng **SharedWorker** (một thread nền dùng chung giữa các tab), nhưng bọc lại vì SharedWorker khó dùng: chỉ nói chuyện qua `MessageChannel` thay vì gọi hàm (càng khó với hàm async hay trả nhiều kết quả), structured clone làm mất prototype, và không phải trình duyệt nào cũng có (fallback dễ sai).
- **HRTWorker:** developer viết logic trong một class duy nhất; class đó khởi tạo ở chế độ **client** trong GUI hoặc **oracle** trong SharedWorker. Ở client, lời gọi được proxy sang instance oracle.
- Ba phần: quản lý kết nối (oracle theo dõi từng `MessagePort`, gán id client để log); giao thức "conversation" trên kênh multiplex (`CALL`, `RESPONSE` nhiều lần cho `AsyncGenerator` để stream, `COMPLETE`, `ERROR`, `CANCEL`); decorator TypeScript `@remoteExecute` biến lời gọi method thành message để không phải viết boilerplate.

## Vì sao
- Dồn việc nạp và xử lý dữ liệu về một chỗ cho mọi tab của một người dùng, trong khi developer vẫn viết code như gọi hàm async bình thường.

## Bài học cho SWE
- Trùng lặp ở phía client (nhiều tab, nhiều widget hỏi cùng dữ liệu) cũng là một dạng fan-out; gom về một worker dùng chung là cách giảm mà không đụng backend.
- API trình duyệt cấp thấp đáng bọc thành mô hình lập trình quen thuộc (RPC, async generator) trước khi cho cả đội dùng.

## Liên quan
- [[optiver-2026-postgres-beyond-storage]] (công ty trading khác, cũng dựng công cụ realtime nội bộ) · [[hrt-2025-heraclesql-alerts]]
- [[kien-truc-frontend]] · [[realtime-va-fan-out]]
