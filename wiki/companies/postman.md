---
type: "company"
name: "Postman"
years: "2019–2020"
sources: 2
---
# Postman

## Mạch tiến hoá
Service Sync (một trong những service đầu tiên) ôm cả WebSocket lẫn giao dịch DB, phình thành monolith nhiều team cùng sửa; năm 2019, gần 1 triệu kết nối đồng thời, mỗi lần deploy là một đợt kết nối lại mất 6–8 giờ mới hồi. Họ tách gateway Bifrost (giữ kết nối, ít deploy) khỏi API (logic), chuyển dần qua service bootstrap mà không phát hành client mới [[postman-2020-trieu-ket-noi-dong-thoi]]. Về bảo mật, năm 2019 Postman tổ chức IAM theo team và service rồi tự động hoá việc audit vốn mất 3 ngày làm tay [[postman-2019-audit-aws-iam]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 3. Quy mô lớn | Sync gần 1 triệu WebSocket; deploy gây kết nối lại hàng loạt 6–8 giờ; tách gateway Bifrost (Fastify + Redis) và API; chuyển dần qua Godserver (2019–2020). | [[postman-2020-trieu-ket-noi-dong-thoi]] |
| 2019 | 2. Tăng trưởng | IAM theo sơ đồ tổ chức; audit IAM từ tay (3 ngày) sang chạy theo lịch, kết quả vào Slack. | [[postman-2019-audit-aws-iam]] |

## Concept liên quan
- [[audit-log-va-compliance]]
- [[bao-mat-ha-tang-va-secret]]
- [[hot-partition-va-thundering-herd]]
- [[migration-khong-downtime]]
- [[monolith-va-microservices]]
- [[realtime-va-fan-out]]
- [[xac-thuc-va-phan-quyen]]
