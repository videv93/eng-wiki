---
type: "source"
company: "Monzo"
year: 2019
year_note: "Trang không hiện ngày; HTML có datePublished 2019-06-12 (các mốc 2020-05-11 là ngày cập nhật). Nằm giữa bài on-call 2018 và bài scaling on-call 2022."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://monzo.com/blog/how-weve-evolved-on-call-at-monzo"
tags: "On-call, Primary, Shadow, Specialist rota, Escalation, Alert routing, PagerDuty, Response (Django), Paid on-call"
concepts: ["xu-ly-su-co-va-on-call"]
fulltext: true
---
# How we've evolved on-call

**[[monzo]] · 2019 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://monzo.com/blog/how-weve-evolved-on-call-at-monzo)

> Bài giữa trong chuỗi on-call của Monzo; bài sau là [[monzo-2022-scaling-on-call]].

## Bối cảnh
- Từ bài 2018, Monzo đã có tuyến một gồm **primary** (kỹ sư kinh nghiệm, biết incident commander) và **shadow** (người mới học bằng cách quan sát), đều là tình nguyện viên có trả tiền. Khi hệ thống lớn nhanh, primary khó có ngữ cảnh về mọi phần.

## Thay đổi chính
- **Hai lịch on-call:** trong giờ (10h–18h, ngày thường, do team Platform trực, việc chính là tìm đúng team) và ngoài giờ. Primary và shadow mỗi lịch 8 người; phải xác nhận page trong 15 phút, theo dữ liệu PagerDuty thực tế mọi page được xác nhận dưới 5 phút.
- **Trả tiền theo tuần, không theo incident** (để không khuyến khích sai chỉ số): primary và shadow £500/tuần.
- **Tuyến hai: specialist** theo từng mảng (ví dụ payments, Cassandra), do chính team đó trực, tuần từ 18h thứ Sáu; xác nhận trong 1 giờ; £300/tuần vì ít bị gọi hơn. Primary gọi specialist khi quá tầm; primary/shadow giữ vai trò chỉ huy và liên lạc, specialist tập trung khắc phục. Công cụ **Response** (Django, tích hợp Slack, open source) điều phối việc gọi.
- **Định tuyến thẳng tới specialist** khi alert có chủ rõ ràng (ví dụ cron đặt thẻ ghi nợ lỗi lúc 3h sáng thì gọi thẳng on-call engineer payments).
- **Đích dài hạn:** đảo vai: gần như mọi thứ đi thẳng tới team sở hữu, tuyến một chỉ là lưới an toàn cho alert không xác định được chủ. Còn vướng: specialist phải học incident commander; đội vận hành khách hàng phải biết gọi đúng team; hệ thống chưa đủ trưởng thành để biết team nào khi alert bắn (một microservice hỏng có thể làm alert bắn ở tầng cao hơn trong call graph).
- Kết quả theo bài: lịch on-call được ưa tới mức có danh sách chờ; lần mở shadow gần nhất có số người đăng ký gấp đôi số chỗ.

## Vì sao
- Một tuyến trực chung không thể biết hết hệ thống đang lớn; tách vai chỉ huy khỏi vai chuyên môn giữ được cả hai ([[xu-ly-su-co-va-on-call]]).

## Bài học cho SWE
- Trả tiền trực theo thời gian, không theo số incident.
- Shadow rota là đường vào an toàn cho người mới.
- Muốn gọi thẳng team sở hữu thì cần metadata sở hữu gắn vào alert, và khả năng biết alert ở tầng nào là triệu chứng của tầng nào.

## Liên quan
- [[monzo-2022-scaling-on-call]] · [[nubank-2019-on-call-dung-chung]] · [[soundcloud-2019-alert-theo-slo]]
- [[xu-ly-su-co-va-on-call]]
