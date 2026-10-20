---
type: "company"
name: "PayPal"
years: "2021–2021"
sources: 2
---
# PayPal

## Mạch tiến hoá
Nguồn đầu tiên của PayPal trong wiki là về tổ chức: các team sản phẩm tự chủ cao, không có cơ quan trung tâm quy định quy trình. Từ cuối 2019 một nhóm tình nguyện liên phòng ban định nghĩa thế nào là sự cố, mức nghiêm trọng, phân loại, và lập cổng báo cáo chung tự đăng lên kênh Slack công khai để thấy mẫu lặp giữa các sự cố [[paypal-2021-incident-process]]. Về kiến trúc, model chống gian lận được tách khỏi lịch phát hành của code và qua một pool shadow nhận traffic thật trước khi tham gia quyết định (2021) [[paypal-2021-ml-model-ci-cd-shadow]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 3. Quy mô lớn | Quy trình sự cố chung cho các team tự chủ: định nghĩa sự cố và mức nghiêm trọng, cổng báo cáo, kênh Slack công khai. | [[paypal-2021-incident-process]] |
| 2021 | 3. Quy mô lớn | Quokka: CI/CD cho model chống gian lận + audit pool shadow trên traffic production lấy mẫu; không còn rollback do model lỗi (theo PayPal). | [[paypal-2021-ml-model-ci-cd-shadow]] |

## Concept liên quan
- [[deploy-va-release-an-toan]]
- [[nen-tang-ml]]
- [[su-co-va-postmortem]]
- [[xu-ly-su-co-va-on-call]]
