---
type: "company"
name: "Canva"
years: "2021–2026"
sources: 6
---
# Canva

## Mạch tiến hoá
Báo cáo incident công khai đầu tiên của Canva (2024): một deploy editor thường lệ, network CDN bị packet loss và cơ chế request coalescing của Cloudflare dồn 270.000 request rồi thả cùng lúc, cộng một bug lock trong telemetry, làm API Gateway sập toàn bộ khoảng 50 phút [[canva-2024-su-co-api-gateway]]. Năm 2026 họ dựng Worker Backpressure vào thư viện queue chung: worker tự giảm số message kéo về khi dependency lỗi và tự tăng lại khi hồi; qua hai incident thật DLQ gần như không tăng, không ai bị gọi [[canva-2026-worker-backpressure]]. Cũng năm 2026, danh sách thu hồi session ở gateway được chuyển từ MySQL sang S3 vì mỗi lần deploy hàng trăm pod cùng nạp hơn một triệu bản ghi [[canva-2026-session-revocations]]. Năm 2025, việc thay ảnh hết hạn bản quyền trong template được tự động hoá bằng image-to-image search trên vector DB bên ngoài, sau khi loại các hệ sẵn có [[canva-2025-reverse-image-search]]. Về realtime, năm 2021 Canva dồn mọi luồng vào một WebSocket gateway [[canva-2021-rsocket-gateway]], rồi chuyển con trỏ chuột từ Redis PubSub sang WebRTC (bài 2024) [[canva-2024-con-tro-chuot-realtime]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020→2024 | 3. Quy mô lớn | Con trỏ chuột realtime: Redis PubSub 100.000 cập nhật/giây, rồi WebRTC nối thẳng client. | [[canva-2024-con-tro-chuot-realtime]] |
| 2021 | 3. Quy mô lớn | WebSocket gateway với RSocket: một connection cho mọi tính năng realtime, backpressure theo channel. | [[canva-2021-rsocket-gateway]] |
| 2024 | 3. Quy mô lớn | Incident API Gateway: thundering herd 1,5 triệu req/s, OOM toàn bộ task; chặn ở CDN rồi mở dần. | [[canva-2024-su-co-api-gateway]] |
| 2025 | 3. Quy mô lớn | Reverse image search thay ảnh hết bản quyền trong template: DINOv2 + vector DB bên ngoài trên hơn 150 triệu ảnh, người duyệt ở cuối. | [[canva-2025-reverse-image-search]] |
| 2026 | 3. Quy mô lớn | Worker Backpressure trong thư viện queue: tự lùi theo tỉ lệ lỗi so với set point; DLQ tăng 1 và 22 message trong hai incident. | [[canva-2026-worker-backpressure]] |
| 2026 | 3. Quy mô lớn | Thu hồi session: bỏ nạp từ MySQL khi deploy, khối 30 phút trên S3, mảng 16 byte, PUT/GET có điều kiện. | [[canva-2026-session-revocations]] |

## Concept liên quan
- [[api-gateway-va-bff]]
- [[cache-va-invalidation]]
- [[cdn-va-edge]]
- [[collaborative-editing]]
- [[deploy-va-release-an-toan]]
- [[event-driven-va-message-queue]]
- [[hot-partition-va-thundering-herd]]
- [[load-shedding-va-backpressure]]
- [[realtime-va-fan-out]]
- [[scale-doc-truoc]]
- [[su-co-va-postmortem]]
- [[vector-search-va-index-ann]]
- [[xac-thuc-va-phan-quyen]]
