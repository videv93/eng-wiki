---
type: "source"
company: "Cloudflare"
year: 2025
year_note: "Incident 18/11/2025 (trong URL)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://blog.cloudflare.com/18-november-2025-outage/"
tags: "Outage, Config propagation, ClickHouse, Rust panic, Bot management"
concepts: ["feature-flag-va-dynamic-config", "su-co-va-postmortem"]
fulltext: true
---
# Cloudflare 18/11/2025: một file config to gấp đôi làm sập proxy toàn cầu (Cloudflare, 2025)

**[[cloudflare]] · 2025 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://blog.cloudflare.com/18-november-2025-outage/)

> Theo Cloudflare, 2025. Giờ UTC.

## Bối cảnh
Bot Management dùng một file feature cho model ML, sinh lại mỗi năm phút từ ClickHouse và **đẩy tới mọi server trong thời gian ngắn** để theo kịp bot mới.

## Diễn biến
1. 11:05: đổi quyền trên ClickHouse, để user thấy cả metadata của bảng bên dưới.
2. Query sinh file không lọc theo tên database, nên trả về cột trùng; file to gấp đôi.
3. File lan ra toàn network. Proxy có trần 200 feature để cấp phát bộ nhớ trước, bình thường dùng khoảng 60.
4. Vượt trần, code Rust gọi `unwrap()` trên lỗi và **panic**; proxy trả 5xx.
5. 14:24: dừng sinh file mới. 14:30: đưa bản tốt cũ vào. 17:06: khôi phục hết.

## Vì sao tìm lâu
- ClickHouse được nâng từng phần, nên mỗi năm phút có thể ra file tốt hoặc file xấu. Hệ thống **hồi phục rồi lại sập**, trông giống bị tấn công.
- Trang status, đặt ngoài Cloudflare, tình cờ cũng hỏng cùng lúc.
- Phiên bản proxy cũ không trả lỗi mà cho mọi request điểm bot bằng 0, nên khách chặn theo điểm thì chặn nhầm.

## Ảnh hưởng dây chuyền
Workers KV, Access và Turnstile đi qua cùng proxy nên hỏng theo. Khách không đăng nhập được dashboard vì trang login dùng Turnstile. Hệ thu thập lỗi ngốn CPU, làm CDN chậm thêm.

## Thay đổi sau incident
- Kiểm file config do chính mình sinh ra như kiểm input của người dùng.
- Thêm kill switch toàn cục cho từng tính năng.
- Rà cách hỏng của mọi module trong proxy.

## Bài học cho SWE
- Khi config được sinh tự động thì kiểm kích thước và nội dung trước khi phát, và giữ bản tốt gần nhất ở nơi đọc (vì bên sinh có thể sai mà không ai sửa nó).
- Khi một file tới mọi server trong vài phút thì rollout nó theo bậc như code (vì không có canary thì server đầu tiên hỏng cùng lúc với server cuối).

## Liên quan
- [[feature-flag-va-dynamic-config]] · [[su-co-va-postmortem]]
- [[cloudflare-2025-outage-5-12-killswitch]] (hai tuần sau, cùng đường lan truyền) · [[meta-2010-outage-config-error]]
