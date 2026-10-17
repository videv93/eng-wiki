---
type: "company"
name: "Zig Software Foundation"
years: "2024–2025"
sources: 2
---
# Zig Software Foundation

## Mạch tiến hoá
Chiều ngược với câu chuyện quen thuộc: năm 2024 ziglang.org rời S3 + CloudFront về một máy Hetzner 36 €/tháng, chấp nhận 99% uptime và dựa vào chữ ký + mirror cộng đồng [[zig-2024-aws-sang-tu-host]]. Năm 2025, sự cố đầu tiên (một bot crawl điên cuồng) là lần đầu kiểm chứng thiết kế mirror cộng đồng: chạy được, nhưng mirror thử lại quá lâu nên phải thêm giới hạn timeout [[zig-2025-first-outage]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2024 | 4. Điều chỉnh | AWS → một máy tự host; chấp nhận SLA thấp, artifact ký bằng public key để dùng mirror. | [[zig-2024-aws-sang-tu-host]] |
| 2025 | 4. Điều chỉnh | Sự cố đầu tiên: bot tải một tarball hơn 1 triệu lần; chặn bot, dựa vào mirror cộng đồng, thêm giới hạn timeout. | [[zig-2025-first-outage]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[su-co-va-postmortem]]
