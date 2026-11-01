---
type: "source"
company: "LinkedIn"
year: 2017
year_note: "Năm theo URL (/blog/2017/06/). Mốc hè 2015 (bắt đầu Iris) theo bài. Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.linkedin.com/blog/2017/06/open-sourcing-iris-and-oncall"
tags: "Iris, Oncall, incident escalation, escalation plan, NOC, priority-based contact modes, Twilio, Slack, roles (team/oncall/manager), alert storm, batching, follow-the-sun"
concepts: ["xu-ly-su-co-va-on-call", "observability-va-monitoring"]
fulltext: true
---
# Open Sourcing Iris and Oncall

**[[linkedin]] · 2017 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://engineering.linkedin.com/blog/2017/06/open-sourcing-iris-and-oncall)

## Bối cảnh
- Trước 2015, kỹ sư **NOC** escalate incident bằng tay: không rõ ai là người liên hệ thứ hai và liên hệ bằng gì; số alert tăng nhanh hơn nhiều so với số người ở NOC. Đường escalate cũ lấy theo quản lý trong LDAP nên incident của kỹ sư cấp cao nhảy thẳng lên director, VP.

## Thay đổi chính
- **Iris (hè 2015):** hệ escalation tự động. Ứng dụng tạo incident qua REST API; Iris gửi tin theo **escalation plan** gồm nhiều bước (gửi song song cho team và on-call engineer, lặp lại có giãn cách, sang bước sau nếu không ai nhận) cho tới khi có người claim.
- Plan chỉ ghi **mức ưu tiên**, mỗi người tự map ưu tiên sang kênh (Slack, SMS, gọi). Gửi qua nhà cung cấp (Twilio, Slack). **Role** (team, on-call, manager) tra động từ nguồn khác.
- **Oncall:** lịch on-call tách riêng (xoay ca, follow-the-sun, đổi ca), là source of truth cho role on-call của Iris; nhiều team IT chỉ dùng Oncall mà không cần escalation.
- **Bão alert:** escalate tay vô tình gộp alert (NOC chỉ gọi một cuộc); tự động hoá làm mất lớp gộp đó. Họ thêm batching và tự hạ ưu tiên khi một người nhận quá nhiều tin, nhưng theo bài cách thật sự là **gom và chỉnh lại alert**: Iris chỉ làm lộ vấn đề đã có.
- **Giữ Iris đơn giản:** chỉ lo việc incident được nhận; gửi tin và sinh alert nằm ngoài. Lần thử đầu gắn chặt vào pipeline metric quá giòn. Trong khoảng 1,5 năm chỉ có một incident lớn; xử lý hàng trăm incident mỗi ngày.

## Vì sao
- Escalation phải mở rộng theo số alert chứ không theo số người NOC; tách lịch on-call khỏi escalation cho phép mỗi phần có người dùng riêng.

## Bài học cho SWE
- Hệ báo động càng ít phụ thuộc càng tin được, vì nó phải chạy đúng lúc mọi thứ khác hỏng.
- Tự động hoá một quy trình tay có thể bỏ mất một chức năng ngầm (gộp alert); kiểm tra trước khi thay.

## Liên quan
- [[linkedin-2018-project-star-on-call]] (lịch on-call sinh tự động) · [[linkedin-2019-thirdeye-smart-alerts]] (gửi alert qua Iris)
- [[xu-ly-su-co-va-on-call]] · [[observability-va-monitoring]]
