---
type: "company"
name: "Anthropic"
years: "2025–2025"
sources: 1
---
# Anthropic

## Mạch tiến hoá
Nguồn duy nhất của Anthropic trong wiki là một postmortem về hạ tầng phục vụ model: tháng 8–9/2025, ba lỗi hạ tầng độc lập (định tuyến sai pool context, cấu hình sai trên TPU, lỗi compiler XLA bị một workaround cũ che) cùng làm giảm chất lượng câu trả lời; một thay đổi load balancing thường lệ khuếch đại lỗi định tuyến từ 0,8% lên 16% request. Theo Anthropic, phát hiện chậm vì eval không bắt được và triệu chứng khác nhau theo nền tảng [[anthropic-2025-postmortem-ba-su-co]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2025 | 3. Quy mô lớn | Postmortem ba lỗi hạ tầng (8–9/2025): routing sticky sai pool, cấu hình TPU, lỗi XLA approximate top-k; thêm eval chất lượng liên tục trên production. | [[anthropic-2025-postmortem-ba-su-co]] |

## Concept liên quan
- [[deploy-va-release-an-toan]]
- [[observability-va-monitoring]]
- [[su-co-va-postmortem]]
