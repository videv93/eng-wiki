---
type: "source"
company: "Mozilla"
year: 2019
year_note: "Bài đăng 7/2019 (theo URL); incident xảy ra đầu 5/2019."
stage: "4. Điều chỉnh"
difficulty: "Dễ"
assessed_by: wiki   # sheet "Roadmap đọc" không có stage/difficulty
roadmap: "3. Vận hành & độ tin cậy"
url: "https://hacks.mozilla.org/2019/07/add-ons-outage-post-mortem-result/"
tags: "Postmortem, Chứng chỉ, Phát hành bản vá"
concepts: ["su-co-va-postmortem", "deploy-va-release-an-toan"]
fulltext: true
---
# Add-Ons Outage Post-Mortem Result

**[[mozilla]] · 2019 · 4. Điều chỉnh · Độ khó: Dễ** — [bài gốc](https://hacks.mozilla.org/2019/07/add-ons-outage-post-mortem-result/)

> Bài tóm tắt kết quả postmortem (do CTO Firefox viết); chi tiết nằm trong hai báo cáo trên wiki của Mozilla. Incident nằm ở phía client (add-on của Firefox bị vô hiệu hoá). Wiki giữ bài này vì bài học về tổ chức và phát hành bản vá.

## Bối cảnh
Đầu 5/2019, **chứng chỉ trung gian** dùng để ký add-on hết hạn, làm add-on trên rất nhiều bản Firefox bị vô hiệu hoá.

## Kết quả postmortem (theo Mozilla)
- **Nguyên nhân gốc không chỉ là "quên gia hạn":**
  - team phụ trách hệ thống ký **biết** chứng chỉ sắp hết hạn, nhưng tin (sai) rằng Firefox bỏ qua ngày hết hạn;
  - hiểu nhầm này đến từ một incident trước đó, khi kiểm tra chứng chỉ end-entity bị tắt, gây lẫn lộn về chứng chỉ trung gian;
  - kế hoạch QA không có kịch bản test chứng chỉ hết hạn.
- **Phát hành bản vá:**
  - kênh nhanh nhất là hệ thống **Studies (Normandy)**, kiểm tra mỗi 6 giờ, nhanh hơn Balrog (12 hoặc 24 giờ, chính họ cũng nhầm con số) và bản dot release;
  - nhưng Studies vốn dành cho thí nghiệm và gắn với Telemetry, nên một số user phải bật Telemetry mới nhận được bản vá, khiến Mozilla thu thừa dữ liệu rồi phải dọn.
- **Bản vá không trọn:** trong vài tuần ra **8 phiên bản system add-on và 6 dot release**: có cái do nền tảng cũ cần bản riêng, có cái do lỗi của chính bản vá trước. Áp lực khẩn cấp cộng thiếu QA điều phối làm test kém kỹ.

## Hành động
- Tài liệu và truyền đạt tốt hơn về các phần này của hệ thống, đưa vào kế hoạch kỹ thuật và QA.
- Một kênh cập nhật nhanh cho mọi user bật tự động cập nhật, **không gắn với Telemetry/Studies**.
- Trong incident, ngoài quản lý, kỹ sư, vận hành thì **phải có QA** để test các bản vá.

## Bài học cho SWE
- Postmortem đi sâu sẽ thấy **hiểu nhầm có hệ thống** (team biết nhưng tin sai), không chỉ "ai đó quên". Một quyết định trong incident cũ có thể gieo hiểu nhầm cho incident mới.
- **Kênh triển khai bản vá khẩn cấp** phải có sẵn trước khi cần, và nhanh ngang kênh nhanh nhất ([[deploy-va-release-an-toan]]).
- Vá vội cũng là một thay đổi rủi ro: cần người test cả trong lúc khẩn cấp, cùng bài học "vá có thể làm tệ hơn" của Cloudflare ([[cloudflare-2025-outage-dashboard-api]]).
- Cùng họ incident chứng chỉ: GoCardless 2020 ([[gocardless-2020-su-co-vault-tls]]).

## Liên quan
- [[su-co-va-postmortem]]
- [[deploy-va-release-an-toan]]
