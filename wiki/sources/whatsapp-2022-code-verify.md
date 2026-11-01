---
type: "source"
company: "WhatsApp"
year: 2022
year_note: "Ngày đăng gốc 2022-03-10 (ghi trong bài); cập nhật 8/2022 (Messenger) và 6/2023 (Instagram Web). Bài ngoài sheet."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://engineering.fb.com/2022/03/10/security/code-verify/"
tags: "Code Verify, WhatsApp Web, Subresource Integrity, Cloudflare, Hash source of truth, Browser extension, Open source, Third-party verification"
concepts: ["ma-hoa-dau-cuoi-va-quyen-rieng-tu", "kien-truc-frontend"]
fulltext: true
---
# Code Verify: verifying code authenticity on WhatsApp Web

**[[whatsapp]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2022/03/10/security/code-verify/)

## Bối cảnh
- Sau multi-device ([[whatsapp-2021-multi-device]]), nhiều người dùng WhatsApp thẳng trên trình duyệt.
- Tin nhắn mã hoá đầu cuối khi truyền, nhưng web app được server phục vụ trực tiếp mỗi lần tải trang, không có bên thứ ba duyệt như app store duyệt từng bản cập nhật mobile; thêm rủi ro từ extension trình duyệt. Server bị xâm nhập (hoặc bị ép) có thể phục vụ JavaScript khác cho một người.

## Thay đổi chính
- **Code Verify:** extension open source tự kiểm mã JavaScript của WhatsApp Web đang chạy có đúng bản đã công bố không. Mở rộng ý của subresource integrity (vốn chỉ kiểm từng file) ra toàn trang.
- **Bên thứ ba giữ source of truth:** WhatsApp đưa hash mật mã của mã WhatsApp Web cho Cloudflare; extension so mã đang chạy với hash trên Cloudflare. Mỗi lần WhatsApp Web cập nhật, hash và extension tự cập nhật theo.
- Báo hiệu kiểu đèn giao thông: xanh (đã xác minh), cam (cần tải lại hoặc extension khác can thiệp), đỏ (có thể có vấn đề bảo mật).
- Extension không log gì, không gửi gì về WhatsApp hay Cloudflare; WhatsApp không biết ai đã cài.
- Mở rộng sang Messenger (8/2022) và Instagram Web (6/2023).

## Vì sao
- Theo WhatsApp: để web có mức bảo đảm gần với app mobile, và để người có nguy cơ cao yên tâm. Open source để chính extension cũng được cộng đồng kiểm.

## Bài học cho SWE
- Với web app, "mã nào đang chạy" là một phần của threat model; mỗi lần deploy cần tạo ra một bằng chứng kiểm được (hash) do bên thứ ba lưu.
- Muốn chống chính mình (nhà vận hành), source of truth phải nằm ngoài hạ tầng của mình.

## Liên quan
- [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]]
- [[kien-truc-frontend]]
