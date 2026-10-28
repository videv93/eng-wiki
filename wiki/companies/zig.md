---
type: "company"
name: "Zig Software Foundation"
years: "2024–2025"
sources: 3
---
# Zig Software Foundation

## Mạch tiến hoá
Chiều ngược với câu chuyện quen thuộc: năm 2024 ziglang.org rời S3 + CloudFront về một máy Hetzner 36 €/tháng, chấp nhận 99% uptime và dựa vào chữ ký + mirror cộng đồng [[zig-2024-aws-sang-tu-host]]. Năm 2025, incident đầu tiên (một bot crawl điên cuồng) là lần đầu kiểm chứng thiết kế mirror cộng đồng: chạy được, nhưng mirror retry quá lâu nên phải thêm giới hạn timeout [[zig-2025-first-outage]]. Cuối 2025, Zig rời nốt GitHub sang Codeberg, theo Zig vì GitHub Actions làm CI tắc; issue cũ để nguyên ở GitHub, issue mới đánh số từ 30000 [[zig-2025-github-sang-codeberg]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2024 | 4. Điều chỉnh | AWS → một máy tự host; chấp nhận SLA thấp, artifact ký bằng public key để dùng mirror. | [[zig-2024-aws-sang-tu-host]] |
| 2025 | 4. Điều chỉnh | Incident đầu tiên: bot tải một tarball hơn 1 triệu lần; chặn bot, dựa vào mirror cộng đồng, thêm giới hạn timeout. | [[zig-2025-first-outage]] |
| 2025 | 4. Điều chỉnh | Chuyển git hosting từ GitHub sang Codeberg vì CI tắc; repo cũ read-only, issue mới đánh số từ 30000. | [[zig-2025-github-sang-codeberg]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[migration-khong-downtime]]
- [[su-co-va-postmortem]]
