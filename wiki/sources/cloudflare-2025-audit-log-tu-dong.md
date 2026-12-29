---
type: "source"
company: "Cloudflare"
year: 2025
year_note: "`article:published_time` 2025-02-13; bản beta."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://blog.cloudflare.com/introducing-automatic-audit-logs/"
tags: "Audit log, API Gateway, OpenAPI, Redaction, Workers, Read-through cache"
concepts: ["audit-log-va-compliance", "api-gateway-va-bff"]
fulltext: true
---
# Cloudflare chuyển việc ghi audit log từ từng team sang API Gateway (Cloudflare, 2025)

**[[cloudflare]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://blog.cloudflare.com/introducing-automatic-audit-logs/)

> Theo Cloudflare, 2025, bài ra mắt bản beta. Bài không nói gì xảy ra khi pipeline bị nghẽn hay mất log.

## Bối cảnh
Trước đây mỗi team sản phẩm tự gửi audit log. Có team quên, có team ghi khác kiểu. Kết quả là 62 sản phẩm có log, phủ khoảng 75% theo cách tính của Cloudflare.

## Luồng một request
1. API Gateway nhận mọi thao tác từ dashboard và API công khai, rồi stream request cùng response sang một Worker qua RPC.
2. Worker này tra **OpenAPI schema** để biết request thuộc API nào, và xoá mọi trường không được đánh dấu là `auditable`.
3. Dữ liệu đã sạch đi qua pipeline log và nằm chờ trong buffer.
4. Ingestor đọc buffer, đổi từng request thành bản ghi theo một schema cố định.
5. Ingestor bổ sung người làm, cách xác thực, tên account. Phần phải hỏi service khác đi qua read-through cache.
6. Bản ghi được ghi vào database theo batch.

Gateway nhận hàng chục nghìn request mỗi giây, nên Ingestor xử lý nhiều request cùng lúc.

## Kết quả
Số sản phẩm có log tăng từ **62 lên 111**, độ phủ từ **75% lên 95%**. Log mới có cả GET và thao tác thất bại. Với GET chỉ ghi hành động và tài nguyên, không ghi nội dung trả về.

## Vì sao
Phần lớn thao tác đi qua gateway, nên ghi ở đó thì không phải trông vào từng team. Việc xoá nằm ngay bước đầu và chỉ giữ trường được đánh dấu, nên dữ liệu nhạy cảm không đi vào pipeline, còn log vẫn đủ để xem cái gì đã đổi.

## Cái giá
- Team sản phẩm vẫn phải đánh dấu trường trong schema.
- GraphQL chưa được ghi. Việc do hệ thống tự làm và event đăng nhập còn nằm trong kế hoạch.
- Bản beta giữ log 30 ngày; mục tiêu là 18 tháng.

## Bài học cho SWE
- Khi độ phủ của log phụ thuộc vào trí nhớ của từng team thì dời việc ghi xuống nơi mọi request đi qua (vì mỗi team tự gửi thì sinh khoảng trống và lệch kiểu).
- Khi ghi request vào log thì dùng danh sách trường được phép, không dùng danh sách trường cấm (vì mọi thứ chưa được xét đều bị bỏ).

## Liên quan
- [[audit-log-va-compliance]] · [[api-gateway-va-bff]]
- [[coinbase-2026-control-center-van-hanh-noi-bo]] (audit nằm trong chuỗi kiểm tra chung, handler không quên được)
