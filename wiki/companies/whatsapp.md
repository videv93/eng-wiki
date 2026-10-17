---
type: "company"
name: "WhatsApp"
years: "2012–2012"
sources: 1
---
# WhatsApp

## Mạch tiến hoá
Hiện mới có 1 nguồn, và nguồn này chủ yếu là số liệu. Một server FreeBSD + Erlang giữ 2,28 triệu kết nối TCP mà vẫn dư CPU, nhờ nâng giới hạn kernel [[whatsapp-2012-2-trieu-ket-noi]]. Cần nguồn về kiến trúc tổng thể của WhatsApp.

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2011 | 2. Tăng trưởng | 1 triệu kết nối TCP trên một máy (được nhắc lại trong bài 2012). | [[whatsapp-2012-2-trieu-ket-noi]] |
| 2012 | 2. Tăng trưởng | 2,28 triệu kết nối/máy (FreeBSD 8.2, Erlang R14B03, 24 luồng, ~96GB RAM). | [[whatsapp-2012-2-trieu-ket-noi]] |

## Concept liên quan
- [[doi-ngon-ngu-va-runtime]]
- [[realtime-va-fan-out]]
- [[scale-doc-truoc]]
