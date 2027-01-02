---
type: "source"
company: "Neon"
year: 2023
year_note: "Ngày đăng 2023-03-28 (article:published_time)."
stage: "2. Tăng trưởng"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://neon.com/blog/quicker-serverless-postgres"
tags: "PostgreSQL, WebSocket, TLS 1.3, Pipelining, Serverless, Nagle"
concepts: ["connection-pooling-va-database-proxy", "batching-va-round-trip", "transport-protocol"]
fulltext: true
---
# Kết nối Postgres từ serverless: chín round-trip xuống bốn (Neon, 2023)

**[[neon]] · 2023 · 2. Tăng trưởng · Độ khó: Khó** — [bài gốc](https://neon.com/blog/quicker-serverless-postgres)

> Theo Neon, 2023 (nhà cung cấp). Vài tối ưu chỉ an toàn vì Neon tự sinh mật khẩu và tự vận hành proxy.

## Bối cảnh
Serverless function thường không giữ state giữa hai request, nên client không pool được: mỗi request mở một connection mới. Driver của Neon chạy giao thức Postgres trên WebSocket và lúc đầu cần **chín round-trip** mới có kết quả query đầu. Với round-trip 100 mili giây từ châu Âu sang bờ tây Mỹ, đó là gần một giây.

## Thay đổi chính

| Bước | Round-trip còn lại |
|---|---|
| Ban đầu | 9 |
| TLS 1.2 lên TLS 1.3 | 8 |
| Bỏ câu hỏi "server có hỗ trợ TLS không" | 7 |
| Đổi xác thực SCRAM sang mật khẩu qua TLS | 6 |
| Gửi gộp startup, mật khẩu và query | 4 |

## Vì sao
- **Bỏ câu hỏi TLS** được vì Neon biết proxy của mình luôn hỗ trợ; mặc định mã hoá nằm ở WebSocket.
- **Bỏ SCRAM:** nó được thiết kế để tốn khoảng 100 mili giây CPU nhằm chống dò mật khẩu yếu, trong khi Cloudflare Workers bản miễn phí chỉ cho 10 mili giây. Neon chỉ cho mật khẩu ngẫu nhiên, nên tăng độ dài thay cho làm chậm.
- **Gửi gộp:** hai bước đầu không cần chờ server trả lời mới gửi bước sau.

## Điều bất ngờ
Khi test cùng region với database, gửi gộp lại **chậm hơn**: có khoảng dừng tới 50 mili giây giữa hai response. Nguyên nhân là thuật toán Nagle trong thư viện WebSocket của proxy; bật `TCP_NODELAY` thì hết.

## Cái giá
Gộp câu hỏi TLS với bước kế tiếp làm Postgres gốc và PgBouncer bị treo, nên chỉ bật mặc định cho host của Neon. Bốn round-trip vẫn là chi phí của mỗi request mới.

## Bài học cho SWE
- Khi client không pool được thì đếm round-trip của bước kết nối trước khi tối ưu query (vì phần lớn thời gian là chờ network).
- Khi gộp nhiều message nhỏ thì đo cả ở khoảng cách gần (vì latency lớn che mất khoảng dừng do Nagle).

## Liên quan
- [[transport-protocol]]
- [[connection-pooling-va-database-proxy]] · [[batching-va-round-trip]]
- [[tigerbeetle-2024-transaction-processing]] (cũng bớt round-trip bằng cách gửi gộp)
