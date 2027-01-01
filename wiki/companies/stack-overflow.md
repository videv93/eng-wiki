---
type: "company"
name: "Stack Overflow"
years: "2009–2026"
sources: 19
---
# Stack Overflow

## Mạch tiến hoá
Phản ví dụ nên đọc sớm cho niềm tin "lớn thì phải scale out". Năm 2009, với 16 triệu page view mỗi tháng, Stack Overflow chạy hai web server và một SQL Server, chạm giới hạn thì nâng RAM; theo Jeff Atwood, phần cứng rẻ còn lập trình viên đắt [[stackoverflow-2009-architecture]]. Theo một bài nhìn lại năm 2021, license của stack Microsoft tính theo server cũng đẩy họ tối ưu code để cần ít máy [[stackoverflow-2021-best-practices-cham]]. Tháng 11/2013, 148 triệu request/ngày chạy trên 11 web server và 4 SQL Server, nhưng theo Nick Craver chỉ *cần* 2 web và 2 SQL, web dùng 5–15% CPU [[stackoverflow-2013-what-it-takes-to-run]]. Series năm 2016 của ông là bức ảnh đầy đủ nhất: monolith .NET multi-tenant (mọi site trong một process, chọn theo header Host), SQL Server là source of truth, cache 2 tầng, tag engine riêng, 500K websocket, mọi máy có cặp dư thừa và một data center DR [[stackoverflow-2016-architecture]] [[stackoverflow-2016-hardware]]. Code lên production 5–10 lần/ngày bằng rolling deploy qua HAProxy, migration chạy trước code trên hàng trăm DB [[stackoverflow-2016-deployment]]. Hệ quan sát gồm log HAProxy kèm thời gian từng dependency trong SQL columnstore, MiniProfiler trên mọi trang và công cụ tự viết (Bosun, Opserver) [[stackoverflow-2018-monitoring]]. Năm 2019 cache 2 tầng được kể chi tiết: trả giá trị cũ trong khi refresh, xoá bản trong RAM qua pub/sub, và bỏ output cache vì hit rate thấp [[stackoverflow-2019-app-caching]]. Điểm yếu của một data center là latency tới user ở xa: dự án HTTPS (2013→2017) đưa site ra sau CDN (Cloudflare rồi Fastly), đo bằng traffic thật trước khi chuyển [[stackoverflow-2017-https]]. Tầng rìa và app cũng là nơi chống lạm dụng: rate limit, SpamRam, cờ của cộng đồng [[stackoverflow-2020-chong-spam]]; DDoS năm 2022 buộc chặn botnet ở CDN và tự động hoá blocklist [[stackoverflow-2022-ddos]]. Năm 2019, một kẻ tấn công đi từ tầng dev qua build server tới lộ mã nguồn và nâng quyền trên production; sau đó build và source control được đưa ra sau firewall, secret chuyển sang kho lúc chạy, build tách khỏi deploy [[stackoverflow-2021-su-co-bao-mat-2019]]. Năm 2020, tính năng Articles được ánh xạ vào Posts và tag sẵn có để tránh rebuild index search trên mọi site [[stackoverflow-2020-tinh-nang-articles]]. Blog năm 2021 có một bài quan điểm về continuous deployment, không mô tả hệ thống của họ [[stackoverflow-2021-ci-cd]]. Giai đoạn điều chỉnh bắt đầu khi ưu tiên đổi: theo Stack Overflow, năm 2021 .NET đã đủ nhanh và có khách trả tiền, nên khả năng test quan trọng hơn hiệu năng thô [[stackoverflow-2021-best-practices-cham]]. Sản phẩm SaaS Teams lên Azure vì tuân thủ (SOC 2) và vận hành; kế hoạch chỉ chuyển một tier thất bại, họ đổi sang chuyển tất cả theo năm pha đảo ngược được [[stackoverflow-2023-teams-len-azure]], tách hạ tầng bằng kịch bản tập dượt, lift-and-shift rồi phải ép failover SQL vì latency, tổng cộng gần hai năm [[stackoverflow-2023-teams-len-azure-phan-2]]. Site public theo sau khi data center New Jersey đóng cửa: chọn GCP và Kubernetes, SQL Server vẫn trên VM với 1,5 TB RAM, load test để gỡ các giả định latency dưới 30 ms [[stackoverflow-2025-site-public-len-cloud]]. Ngày 2/7/2025 khoảng 50 server bị tháo và tiêu huỷ, DR ở Colorado đã ngừng trước đó [[stackoverflow-2025-great-unracking]]. Năm 2026, khi Ingress-NGINX bị khai tử, họ đánh giá và chọn Istio làm Gateway API cho các cluster Kubernetes [[stackoverflow-2026-thay-ingress-nginx]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2009 | 1. Khởi đầu | Hai tầng, hai web server và một SQL Server 48 GB RAM cho 16 triệu page view/tháng; scale up thay vì scale out (qua HighScalability). | [[stackoverflow-2009-architecture]] |
| 2013 | 3. Quy mô lớn | Mốc so sánh: 148 triệu request/ngày, 757 giờ xử lý ASP.Net/ngày. | [[stackoverflow-2016-architecture]] |
| 2013 | 3. Quy mô lớn | 148 triệu request/ngày (11/2013) trên 11 web + 4 SQL, chỉ cần 2 + 2; web 5–15% CPU; question page 28 ms; đĩa DB đọc/ghi 40:60. | [[stackoverflow-2013-what-it-takes-to-run]] |
| 2013→2017 | 3. Quy mô lớn | HTTPS mặc định (5/2017) sau 4 năm: chứng chỉ gộp, đổi domain meta, Universal Login, CDN Cloudflare → Fastly đo bằng client timings, `.internal` cho API nội bộ. | [[stackoverflow-2017-https]] |
| 2016 | 3. Quy mô lớn | 209 triệu request/ngày; 11 web server (chỉ cần 1), 4 SQL Server, 2 Redis; 500K websocket; DR ở Colorado. | [[stackoverflow-2016-architecture]] |
| 2016 | 3. Quy mô lớn | Phụ lục phần cứng: SQL 384–768 GB RAM + NVMe, 11 web 64 GB, Redis 256 GB, HAProxy tách CDN/trực tiếp; log mọi HTTP hit vào columnstore. | [[stackoverflow-2016-hardware]] |
| 2016 | 3. Quy mô lớn | Deploy 5–10 lần/ngày, dưới 9 phút: rolling qua HAProxy DRAIN, migration idempotent chạy trước code trên mọi DB, gần như không rollback. | [[stackoverflow-2016-deployment]] |
| 2018 | 3. Quy mô lớn | Monitoring: log HAProxy kèm thời gian từng dependency, Bosun + OpenTSDB, MiniProfiler mọi trang, Opserver, health check là trang chủ. | [[stackoverflow-2018-monitoring]] |
| 2019 | 3. Quy mô lớn | Incident bảo mật: dev tier + credential cũ + TeamCity admin mặc định + SSH key plaintext → lộ mã nguồn, SQL nâng quyền trên production (bài 2021). | [[stackoverflow-2021-su-co-bao-mat-2019]] |
| 2019 | 3. Quy mô lớn | App caching: Global/Site/Local cache, pub/sub xoá L1, GetSet phục vụ dữ liệu cũ + khoá theo key; bỏ output cache vì hit thấp. | [[stackoverflow-2019-app-caching]] |
| 2020 | 3. Quy mô lớn | Articles cho Teams: một loại Post, loại article là tag đặc biệt để không phải đổi index search (reindex mọi site). | [[stackoverflow-2020-tinh-nang-articles]] |
| 2020 | 3. Quy mô lớn | Chống spam nhiều lớp: 429 và chặn IP, SpamRam, 6 cờ cộng đồng, bot SmokeDetector autoflag. | [[stackoverflow-2020-chong-spam]] |
| 2021 | 4. Điều chỉnh | Kế hoạch chỉ đưa tier Business của Teams lên Azure thất bại; đổi sang chuyển cả ba tier, 5 pha. | [[stackoverflow-2023-teams-len-azure]] |
| 2021 | 2. Tăng trưởng | Bài quan điểm: CI/CD thật là mỗi merge tự deploy trong khoảng 15 phút; đo lead time tới production. | [[stackoverflow-2021-ci-cd]] |
| 2021 | 4. Điều chỉnh | Nhìn lại: static, service locator, ít allocation đổi lấy hiệu năng làm code khó test; nay ưu tiên testability. | [[stackoverflow-2021-best-practices-cham]] |
| 2022 | 4. Điều chỉnh | Pha 1 xong (12/2022): Teams sang domain stackoverflowteams.com bằng site cha mới, dời được hai chiều. | [[stackoverflow-2023-teams-len-azure]] |
| 2022 | 3. Quy mô lớn | DDoS nhiều tháng: query đắt từ botnet (rate limit IP vô dụng), chặn ở Fastly, script tự đưa IP vào blocklist, runbook. | [[stackoverflow-2022-ddos]] |
| 2023 | 4. Điều chỉnh | Teams pha 2–5: kịch bản 27 bước tách hạ tầng (11/3/2023), lift-and-shift VMSS + Packer, AG mở rộng sang Azure rồi ép failover. | [[stackoverflow-2023-teams-len-azure-phan-2]] |
| 2025 | 4. Điều chỉnh | Ingress-NGINX bị khai tử (11/2025): đánh giá ba Gateway API bằng test từ cấu hình production, chọn Istio (bài 5/2026). | [[stackoverflow-2026-thay-ingress-nginx]] |
| 2025 | 4. Điều chỉnh | Site public lên GCP trước hạn 31/7/2025: Kubernetes (cả Windows), SQL Server VM 1,5 TB RAM, Memorystore, Cloudflare + Snowflake, load test trước. | [[stackoverflow-2025-site-public-len-cloud]] |
| 2025 | 4. Điều chỉnh | Tháo khoảng 50 máy ở New Jersey (2/7/2025), tiêu huỷ toàn bộ; DR Colorado đã ngừng 6/2025. | [[stackoverflow-2025-great-unracking]] |

## Concept liên quan
- [[audit-log-va-compliance]]
- [[bao-mat-ha-tang-va-secret]]
- [[cache-va-invalidation]]
- [[cdn-va-edge]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[ci-va-build-quy-mo-lon]]
- [[cloud-migration]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[failover-va-replica]]
- [[ha-tang-tim-kiem]]
- [[hot-partition-va-thundering-herd]]
- [[load-shedding-va-backpressure]]
- [[load-test-va-capacity]]
- [[migration-khong-downtime]]
- [[monolith-va-microservices]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[realtime-va-fan-out]]
- [[scale-doc-truoc]]
- [[sharding-va-tach-database]]
- [[su-co-va-postmortem]]
- [[transport-protocol]]
- [[xu-ly-su-co-va-on-call]]
