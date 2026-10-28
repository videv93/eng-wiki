---
type: "source"
company: "Booking.com"
year: 2017
year_note: "datePublished 2017-12-04 trong metadata Medium của bản Wayback 2017-12-06; Medium chặn crawler nên toàn văn lấy từ Wayback. Sheet không ghi năm."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://medium.com/booking-com-infrastructure/incidents-fixes-and-the-day-after-c5d9aeae28c3"
tags: "Incident response, Escalation, Incident Leader, Postmortem, Blameless"
concepts: ["su-co-va-postmortem", "xu-ly-su-co-va-on-call"]
fulltext: true
---
# Incidents, fixes, and the day after

**[[booking]] · 2017 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://medium.com/booking-com-infrastructure/incidents-fixes-and-the-day-after-c5d9aeae28c3)

## Bối cảnh
- Kỹ sư Booking.com được tự deploy thẳng lên production 24/7. Năm 2012 bộ phận còn nhỏ, vài trang wiki là đủ; đến 2017 bộ phận có gần **2.000 người** trên toàn cầu, nên làm lại hướng dẫn xử lý incident.

## Thay đổi chính
- **Nguyên tắc dẫn đường: "Escalations are cheap"**: ai không chắc vấn đề đã được kiểm soát thì cứ escalate để gọi nhóm phản ứng nhanh (**firefighters**). Chống quá tải bằng giao tiếp và **"tự do rời đi"**: ai thấy mình không giúp được hoặc tình hình đã ổn thì rời.
- Vòng đời: bắt đầu escalate → tập hợp → **khôi phục cho khách trước** → đóng escalation → làm giải pháp lâu dài → postmortem.
- Vai trò: **Incident Leader** chỉ điều phối và giao mọi việc, kể cả việc nhỏ nhất; **Comms** lo cập nhật bên liên quan và mang phản hồi bên ngoài vào, để người xử lý không phải viết email.
- Cạm bẫy lớn nhất (theo Booking): lao vào tìm nguyên nhân gốc ngay. Ổn định bệnh nhân trước, chữa vết thương sau.
- Incident chỉ xong khi hệ "về bình thường": giải pháp tạm phải được thay bằng bản sửa ổn định; nếu lâu thì team sở hữu làm như việc ưu tiên rồi mới đóng.
- **Postmortem** giao cho team sở hữu vùng nghi là nguyên nhân (coi là ghi nhận chuyên môn, không phải phạt). Văn bản **RFO** (Reason For Outage): không đổ lỗi, **không tên người, không cả tên team**; người ít bối cảnh đọc hiểu được; follow-up đã có người nhận; timeline vừa đủ; nêu rõ ảnh hưởng.

## Bài học cho SWE
- Khi tổ chức lớn, **hạ chi phí của việc báo động** quan trọng hơn tránh báo động thừa; cân lại bằng quyền rời đi ([[su-co-va-postmortem]]).
- Tách người chỉ huy, người liên lạc và người sửa là mẫu chung (so với IMOC/TLOC/BMOC của Dropbox).

## Liên quan
- [[booking-2014-crash-safe-replication]] · [[dropbox-2021-incident-management]] · [[shopify-2018-chatops-incident]]
- [[su-co-va-postmortem]] · [[xu-ly-su-co-va-on-call]]
