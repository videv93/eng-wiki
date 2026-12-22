---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-12-10 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 82, bài mới sau khi dựng queue)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "5. Bảo mật & quyền riêng tư"
url: "https://engineering.fb.com/2026/12/10/security/oblivious-http-ohttp-raising-the-bar-for-privacy-at-meta/"
tags: "OHTTP, HPKE, Relay, Anonymous credentials, Non-targetability, Chunked OHTTP"
concepts: ["ma-hoa-dau-cuoi-va-quyen-rieng-tu"]
fulltext: true
---
# Oblivious HTTP cho WhatsApp và Messenger (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2026/12/10/security/oblivious-http-ohttp-raising-the-bar-for-privacy-at-meta/)

> Theo Meta, 2026. Bài không nêu số đo latency.

## Bối cảnh
IP address có thể định danh lại người dùng dù đã bỏ identifier khác. Với tính năng như Private Processing, Meta còn muốn non-targetability: không nhắm được riêng một người mà không tấn công cả hệ thống.

## Thay đổi chính
1. Client lấy key config của OHTTP và anonymous credential từ endpoint bên thứ ba, kiểm chữ ký của Meta.
2. Client xin credential từ Anonymous Credential Service qua kết nối có xác thực.
3. Client mã hoá request bằng HPKE, gửi qua relay bên thứ ba: relay thấy IP nhưng không đọc được nội dung.
4. Gateway của Meta thấy nội dung nhưng chỉ thấy IP của relay, giải mã và kiểm credential.

Triển khai dùng một public endpoint duy nhất để relay khó đoán tính năng đang dùng, và Chunked OHTTP để stream response.

## Vì sao
Không bên nào một mình có cả danh tính lẫn nội dung. Key lấy từ bên thứ ba nên Meta khó phát cho riêng một người một key để đánh dấu.

## Cái giá
Thêm network hop ảnh hưởng latency và reliability; Meta làm việc với provider (GeoFeed, internet peering) để giảm RTT. Relay vẫn thấy kích thước và thời điểm của message.

## Bài học cho SWE
- Khi server không cần biết ai gửi thì tách danh tính khỏi nội dung bằng relay (vì bỏ identifier trong payload không che được IP).
- Khi cần chống nhắm mục tiêu thì để client lấy config từ bên ngoài và verify (vì config riêng cho từng người là một identifier).

## Liên quan
- [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]]
- [[meta-2022-anonymous-credential-service]] · [[meta-2026-how-advanced-browsing-protection-works-in-messenger]]
