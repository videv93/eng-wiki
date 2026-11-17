---
type: "source"
company: "Meta"
year: 2012
year_note: "Ngày đăng 2012-02-01 (trong URL); Facebook bắt đầu làm DMARC từ 2010 và publish DMARC record đầu tiên khoảng đầu 2011. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 70, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2012/02/01/security/dmarc-building-open-source-email-authentication-technologies/"
tags: "DMARC, Email authentication, DKIM, SPF, Phishing, Aggregate report, Percentage rollout, Open specification"
concepts: ["xac-thuc-va-phan-quyen", "deploy-va-release-an-toan"]
fulltext: true
---
# DMARC: Building Open-Source Email Authentication Technologies (2012)

**[[meta]] · 2012 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2012/02/01/security/dmarc-building-open-source-email-authentication-technologies/)

> Theo Facebook, 2012. DMARC là spec mở do nhóm nhiều công ty viết; bài nói phần Facebook tham gia và triển khai.

## Bối cảnh
- Facebook gửi rất nhiều email nên là mục tiêu phishing lớn. Email không có security model scale được; các cách trước đó hoặc nhiều false positive, hoặc dựa vào thoả thuận riêng giữa các công ty.

## Thay đổi chính
1. **Domain owner** publish DMARC record trong DNS.
2. **Mailbox provider** gửi về aggregate report ẩn danh về email mang domain đó, cho thấy mức phishing và chỗ DKIM/SPF triển khai sai trong hạ tầng của chính mình.
3. **Domain owner**, khi chắc mọi email thật đã được xác thực, yêu cầu provider không giao email chưa xác thực.
- **Rollout từng phần:** policy áp cho một phần trăm traffic cấu hình được thay vì bật/tắt; tuỳ chọn cho phép domain khớp theo subdomain (cho subdomain xử lý bounce).
- Facebook publish DMARC record đầu tiên trên internet khi v1 sẵn sàng (khoảng đầu 2011), lúc chỉ Gmail áp dụng DMARC.

## Vì sao
- Theo tác giả, aggregate report là chìa khoá vì trước đó audit hạ tầng email rất tốn kém.
- Policy layer mới trên hệ sinh thái email đa dạng dễ gây friction (false positive, forwarding tự động), nên rollout theo phần trăm để giới hạn thiệt hại.
- Cái giá theo bài: lỗi khi publish record có thể làm mất một phần hoặc toàn bộ email gửi tới Gmail.

## Bài học cho SWE
- Khi bật một policy chặn trên hệ thống nhiều bên, chạy chế độ báo cáo trước rồi áp theo phần trăm traffic, vì phải thấy email thật nào sẽ bị chặn trước khi chặn.

## Liên quan
- [[xac-thuc-va-phan-quyen]] · [[deploy-va-release-an-toan]]
- [[meta-2012-fighting-spam]]
