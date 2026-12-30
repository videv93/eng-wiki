---
type: "source"
company: "Slack"
year: 2023
year_note: "Năm 2023 theo danh sách nguồn."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://slack.engineering/tracing-notifications/"
tags: "Span link, Notification, Sampling, Funnel, Data warehouse"
concepts: ["tracing-phan-tan", "notification-platform"]
fulltext: true
---
# Mỗi thông báo là một trace riêng: giữ 100% mà không nổ số span (Slack, 2023)

**[[slack]] · 2023 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://slack.engineering/tracing-notifications/)

> Số liệu là theo Slack, 2023.

## Bối cảnh
Một thông báo đi qua webapp, job queue, push service, bên thứ ba rồi mới tới máy khách. Mỗi chỗ log một kiểu, nên tìm một thông báo bị mất có khi tốn vài ngày của nhiều team. Đây là loại ticket xử lý lâu nhất của Slack.

## Hai ràng buộc chọi nhau
Team hỗ trợ cần trả lời **mọi** khiếu nại, nên không được lấy mẫu. Nhưng một tin `@channel` có thể tới hàng trăm nghìn người trên nhiều thiết bị. Nếu gộp chung vào trace của tin nhắn thì một trace có thể lên tới hàng tỉ span, và cả pipeline phải trace mọi tin nhắn.

## Cách tách
1. Request gửi tin có trace riêng, vẫn lấy mẫu 1%.
2. Mỗi thông báo nhận một `notification_id`, dùng luôn làm trace ID.
3. Span link nối trace của người gửi với từng thông báo.
4. Các bước gửi, nhận, mở và đọc là span trong trace đó, cùng tên trên iOS, Android và desktop.

Nhờ vậy trace nhỏ, dễ lưu, và giữ được 100%. Làm được điều này vì thư viện của Slack không buộc trace context vào request context.

## Kết quả
- Thời gian phân loại ticket thông báo của team hỗ trợ giảm 30%, và họ ít phải chuyển cho kỹ sư.
- Dữ liệu đã gom sẵn theo thông báo và có ID duy nhất, nên bỏ được job dedup và gom session.
- Data scientist dùng lại để dựng funnel mở thông báo, thay vì phải có pipeline analytics riêng.

## Cái giá
Dự án kéo dài nhiều quý, qua nhiều team. Phần khó là thống nhất tên và ý nghĩa từng event giữa các nền tảng. Bài không nêu lượng dữ liệu hay chi phí của việc giữ 100%.

## Bài học cho SWE
- Khi một luồng fan-out lớn thì cho mỗi nhánh một trace và nối bằng span link (vì chọn được tỉ lệ mẫu riêng cho từng phía).
- Khi luồng có nhiều bước trên nhiều nền tảng thì chốt spec event trước khi viết code (vì tên lệch nhau thì không query chung được).

## Liên quan
- [[tracing-phan-tan]] · [[notification-platform]]
- [[slack-2020-causal-graph-tracing]] (nền tảng bên dưới) · [[discord-2026-tracing-elixir]] (fan-out lớn, chọn giảm mẫu theo số người nhận)
