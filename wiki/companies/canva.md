---
type: "company"
name: "Canva"
years: "2024–2026"
sources: 3
---
# Canva

## Mạch tiến hoá
Báo cáo sự cố công khai đầu tiên của Canva (2024): một deploy editor thường lệ, mạng CDN mất gói và cơ chế gộp request của Cloudflare dồn 270.000 request rồi thả cùng lúc, cộng một bug lock trong telemetry, làm API Gateway sập toàn bộ khoảng 50 phút [[canva-2024-su-co-api-gateway]]. Năm 2026 họ dựng Worker Backpressure vào thư viện queue chung: worker tự giảm số message kéo về khi dependency lỗi và tự tăng lại khi hồi; qua hai sự cố thật DLQ gần như không tăng, không ai bị gọi [[canva-2026-worker-backpressure]]. Cũng năm 2026, danh sách thu hồi session ở gateway được chuyển từ MySQL sang S3 vì mỗi lần deploy hàng trăm pod cùng nạp hơn một triệu bản ghi [[canva-2026-session-revocations]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2024 | 3. Quy mô lớn | Sự cố API Gateway: thundering herd 1,5 triệu req/s, OOM toàn bộ task; chặn ở CDN rồi mở dần. | [[canva-2024-su-co-api-gateway]] |
| 2026 | 3. Quy mô lớn | Worker Backpressure trong thư viện queue: tự lùi theo tỉ lệ lỗi so với set point; DLQ tăng 1 và 22 message trong hai sự cố. | [[canva-2026-worker-backpressure]] |
| 2026 | 3. Quy mô lớn | Thu hồi session: bỏ nạp từ MySQL khi deploy, khối 30 phút trên S3, mảng 16 byte, PUT/GET có điều kiện. | [[canva-2026-session-revocations]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[deploy-va-release-an-toan]]
- [[event-driven-va-message-queue]]
- [[hot-partition-va-thundering-herd]]
- [[load-shedding-va-backpressure]]
- [[scale-doc-truoc]]
- [[su-co-va-postmortem]]
- [[xac-thuc-va-phan-quyen]]
