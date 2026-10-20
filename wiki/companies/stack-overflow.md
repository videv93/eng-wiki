---
type: "company"
name: "Stack Overflow"
years: "2009–2026"
sources: 7
---
# Stack Overflow

## Mạch tiến hoá
Phản ví dụ nên đọc sớm: monolith .NET multi-tenant + SQL Server + cache 2 tầng, 209 triệu request/ngày, thực tế chỉ cần 1 web server, mọi thứ đều dư thừa [[stackoverflow-2016-architecture]]. Bảy năm sau site public vẫn on-prem, nhưng sản phẩm SaaS Teams lên Azure vì tuân thủ (SOC 2) và vận hành. Kế hoạch chỉ chuyển một tier thất bại, họ đổi sang chuyển tất cả theo nhiều bước đảo ngược được [[stackoverflow-2023-teams-len-azure]]. Ảnh chụp sớm hơn bảy năm cho thấy lựa chọn này có từ đầu: năm 2009, với 16 triệu page view mỗi tháng, Stack Overflow chạy hai web server và một SQL Server, khi chạm giới hạn thì nâng RAM; theo Jeff Atwood, phần cứng rẻ còn lập trình viên đắt [[stackoverflow-2009-architecture]]. Năm 2026, khi Ingress-NGINX bị khai tử, họ đánh giá và chọn Istio làm Gateway API cho các cụm Kubernetes [[stackoverflow-2026-thay-ingress-nginx]]. Blog của Stack Overflow năm 2021 có một bài quan điểm về continuous deployment, không mô tả hệ thống của họ [[stackoverflow-2021-ci-cd]]. Năm 2019, một kẻ tấn công đi từ tầng dev qua build server tới lộ mã nguồn và nâng quyền trên production; sau đó build và source control được đưa ra sau firewall, secret chuyển sang kho lúc chạy, build tách khỏi deploy [[stackoverflow-2021-su-co-bao-mat-2019]]. Năm 2020, tính năng Articles được ánh xạ vào Posts và tag sẵn có để tránh rebuild index search trên mọi site [[stackoverflow-2020-tinh-nang-articles]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2009 | 1. Khởi đầu | Hai tầng, hai web server và một SQL Server 48 GB RAM cho 16 triệu page view/tháng; scale up thay vì scale out (qua HighScalability). | [[stackoverflow-2009-architecture]] |
| 2013 | 3. Quy mô lớn | Mốc so sánh: 148 triệu request/ngày, 757 giờ xử lý ASP.Net/ngày. | [[stackoverflow-2016-architecture]] |
| 2016 | 3. Quy mô lớn | 209 triệu request/ngày; 11 web server (chỉ cần 1), 4 SQL Server, 2 Redis; 500K websocket; DR ở Colorado. | [[stackoverflow-2016-architecture]] |
| 2019 | 3. Quy mô lớn | Sự cố bảo mật: dev tier + credential cũ + TeamCity admin mặc định + SSH key plaintext → lộ mã nguồn, SQL nâng quyền trên production (bài 2021). | [[stackoverflow-2021-su-co-bao-mat-2019]] |
| 2020 | 3. Quy mô lớn | Articles cho Teams: một loại Post, loại article là tag đặc biệt để không phải đổi index search (reindex mọi site). | [[stackoverflow-2020-tinh-nang-articles]] |
| 2021 | 4. Điều chỉnh | Kế hoạch chỉ đưa tier Business của Teams lên Azure thất bại; đổi sang chuyển cả ba tier, 5 pha. | [[stackoverflow-2023-teams-len-azure]] |
| 2021 | 2. Tăng trưởng | Bài quan điểm: CI/CD thật là mỗi merge tự deploy trong khoảng 15 phút; đo lead time tới production. | [[stackoverflow-2021-ci-cd]] |
| 2022 | 4. Điều chỉnh | Pha 1 xong (12/2022): Teams sang domain stackoverflowteams.com bằng site cha mới, dời được hai chiều. | [[stackoverflow-2023-teams-len-azure]] |
| 2025 | 4. Điều chỉnh | Ingress-NGINX bị khai tử (11/2025): đánh giá ba Gateway API bằng test từ cấu hình production, chọn Istio (bài 5/2026). | [[stackoverflow-2026-thay-ingress-nginx]] |

## Concept liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[ci-va-build-quy-mo-lon]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[ha-tang-tim-kiem]]
- [[migration-khong-downtime]]
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
- [[realtime-va-fan-out]]
- [[scale-doc-truoc]]
- [[sharding-va-tach-database]]
- [[su-co-va-postmortem]]
