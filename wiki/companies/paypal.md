---
type: "company"
name: "PayPal"
years: "2019–2021"
sources: 4
---
# PayPal

## Mạch tiến hoá
Nguồn đầu tiên của PayPal trong wiki là về tổ chức: các team sản phẩm tự chủ cao, không có cơ quan trung tâm quy định quy trình. Từ cuối 2019 một nhóm tình nguyện liên phòng ban định nghĩa thế nào là incident, mức nghiêm trọng, phân loại, và lập cổng báo cáo chung tự đăng lên kênh Slack công khai để thấy mẫu lặp giữa các incident [[paypal-2021-incident-process]]. Về kiến trúc, model chống gian lận được tách khỏi lịch phát hành của code và qua một pool shadow nhận traffic thật trước khi tham gia quyết định (2021) [[paypal-2021-ml-model-ci-cd-shadow]]. Feature cho các model đó phần lớn đến từ một graph database real-time tự xây, vì vendor không đạt yêu cầu scale và latency (12/2021) [[paypal-2021-graph-database-chong-gian-lan]]. Năm 2019, GraphQL lan ra 50 sản phẩm, và phần khó nhất là ghép thành một graph [[paypal-2019-scaling-graphql]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 3. Quy mô lớn | Quy trình incident chung cho các team tự chủ: định nghĩa incident và mức nghiêm trọng, cổng báo cáo, kênh Slack công khai. | [[paypal-2021-incident-process]] |
| 2019 | 3. Quy mô lớn | GraphQL lan ra 50 sản phẩm, thay các BFF tự viết. | [[paypal-2019-scaling-graphql]] |
| 2021 | 3. Quy mô lớn | Quokka: CI/CD cho model chống gian lận + audit pool shadow trên traffic production lấy mẫu; không còn rollback do model lỗi (theo PayPal). | [[paypal-2021-ml-model-ci-cd-shadow]] |
| 2021 | 3. Quy mô lớn | Graph DB real-time tự xây (Gremlin trên Aerospike, khoảng 1 triệu QPS, 2 bước nhảy ~10 ms), nạp bằng event + batch; ba tầng real-time/interactive/analytics (bài 12/2021). | [[paypal-2021-graph-database-chong-gian-lan]] |

## Concept liên quan
- [[api-design-va-graphql]]
- [[api-gateway-va-bff]]
- [[chon-database-theo-workload]]
- [[deploy-va-release-an-toan]]
- [[mo-hinh-hoa-du-lieu]]
- [[nen-tang-ml]]
- [[su-co-va-postmortem]]
- [[xu-ly-su-co-va-on-call]]
