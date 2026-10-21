---
type: "source"
company: "Zillow"
year: 2019
year_note: "datePublished 2019-12-19 trong bản Wayback (2020); dự án dọn cookie bắt đầu 2018. Ngoài sheet; tìm qua Wayback CDX của zillow.com/engineering/ và zillow.com/tech/."
stage: "2. Tăng trưởng"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://www.zillow.com/tech/cookie-checker/"
tags: "Cookie consent, Google Tag Manager blocking, AWS Lambda, Selenium, headless Chrome, Chrome SQLite cookie store, DynamoDB state, whitelist, Opsgenie"
concepts: ["bao-mat-ha-tang-va-secret"]
fulltext: true
---
# Preventing Rogue Cookies with the Zillow Cookie Checker

**[[zillow]] · 2019 · 2. Tăng trưởng · Độ khó: Dễ** — [bài gốc](https://www.zillow.com/tech/cookie-checker/)

## Bối cảnh
- Từ 2018 Zillow dọn cookie và nâng banner tuỳ chọn cookie: người dùng tắt cookie quảng cáo/chức năng thì không trang nào được tạo các cookie đó. Cookie đến từ tag trong Google Tag Manager và từ code của Zillow.
- Nhiều team, nhiều trang: rất dễ có cookie mới lọt vào mà không tôn trọng tuỳ chọn. Dịch vụ quét bên ngoài trả bảng hàng nghìn dòng nhưng không nói cookie từ đâu.

## Thay đổi chính
- **Cookie Checker** (thực tập sinh làm, 2019): một **AWS Lambda** chạy vài phút một lần, mỗi lần quét một trang.
- Trạng thái nằm ngoài Lambda trong **DynamoDB**: danh sách URL cần quét, whitelist cookie, kết quả quét, chỉ số trang vừa quét.
- Selenium điều khiển Chrome: xoá cookie, đặt cookie tuỳ chọn (Optanon) mô phỏng lựa chọn của người dùng, tải lại trang.
- Selenium không trả cookie khác domain, nên đọc thẳng **file SQLite cookie của Chrome** trong thư mục profile (phải chờ vài chục giây để Chrome ghi xuống).
- Cookie không có trong whitelist thì báo qua **Opsgenie**.

## Vì sao
- Tuân thủ quyền riêng tư cần kiểm tra liên tục như một bài test production, vì code và tag thay đổi hằng ngày ([[bao-mat-ha-tang-va-secret]]).

## Bài học cho SWE
- Chính sách (tôn trọng tuỳ chọn cookie) cần một công cụ quét tự động và cảnh báo, không chỉ là quy định.
- Lambda không trạng thái vẫn làm được việc tuần tự nếu đưa trạng thái ra một store ngoài.

## Liên quan
- [[zillow-2020-test-clickstream-analytics]] · [[zillow-2024-fair-housing-guardrail-llm]]
- [[bao-mat-ha-tang-va-secret]]
