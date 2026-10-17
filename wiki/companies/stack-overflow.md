---
type: "company"
name: "Stack Overflow"
years: "2016–2023"
sources: 2
---
# Stack Overflow

## Mạch tiến hoá
Phản ví dụ nên đọc sớm: monolith .NET multi-tenant + SQL Server + cache 2 tầng, 209 triệu request/ngày, thực tế chỉ cần 1 web server, mọi thứ đều dư thừa [[stackoverflow-2016-architecture]]. Bảy năm sau site public vẫn on-prem, nhưng sản phẩm SaaS Teams lên Azure vì tuân thủ (SOC 2) và vận hành. Kế hoạch chỉ chuyển một tier thất bại, họ đổi sang chuyển tất cả theo nhiều bước đảo ngược được [[stackoverflow-2023-teams-len-azure]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2013 | 3. Quy mô lớn | Mốc so sánh: 148 triệu request/ngày, 757 giờ xử lý ASP.Net/ngày. | [[stackoverflow-2016-architecture]] |
| 2016 | 3. Quy mô lớn | 209 triệu request/ngày; 11 web server (chỉ cần 1), 4 SQL Server, 2 Redis; 500K websocket; DR ở Colorado. | [[stackoverflow-2016-architecture]] |
| 2021 | 4. Điều chỉnh | Kế hoạch chỉ đưa tier Business của Teams lên Azure thất bại; đổi sang chuyển cả ba tier, 5 pha. | [[stackoverflow-2023-teams-len-azure]] |
| 2022 | 4. Điều chỉnh | Pha 1 xong (12/2022): Teams sang domain stackoverflowteams.com bằng site cha mới, dời được hai chiều. | [[stackoverflow-2023-teams-len-azure]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[do-tin-cay-va-multi-region]]
- [[migration-khong-downtime]]
- [[monolith-va-microservices]]
- [[realtime-va-fan-out]]
- [[scale-doc-truoc]]
