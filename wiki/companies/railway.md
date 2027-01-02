---
type: "company"
name: "Railway"
years: "2022–2026"
sources: 8
---
# Railway

## Mạch tiến hoá
Nền tảng PaaS tự vận hành datacenter, mỗi site nối ít nhất ba nhà mạng Tier 1. Incident 2/7/2026: ngắt một nhà mạng hỏng làm một site thế hệ đầu (nhận default route từ nhà mạng) mất internet 20 phút; sau đó kết nối storage kẹt trên network quản trị chậm và hàng nghìn tunnel giữ địa chỉ sai dù network đã lành, kéo suy giảm thành khoảng 2 giờ [[railway-2026-su-co-us-east]]. Trước đó (2022), log của hơn 500.000 deployment chuyển từ polling Docker sang một log service tập trung [[railway-2022-logs-v2]]. Tháng 3/2026, một thay đổi cấu hình CDN làm response của user này bị trả cho user khác trong 52 phút [[railway-2026-su-co-cache-du-lieu-user]]. Ở giữa hai mốc đó, năm 2023 Railway thêm scale ngang: orchestrator riêng trên Temporal và control plane network đẩy endpoint mới tới proxy và DNS trong vài mili giây [[railway-2023-horizontal-scaling]]. Năm 2025, builder cho khách được viết lại từ Nixpacks sang Railpack trên BuildKit vì phiên bản gắn commit nixpkgs và cache bị deployment ID phá [[railway-2025-railpack-bo-nix]]. Frontend cũng được chuyển khỏi Next.js bằng hai PR [[railway-2026-frontend-bo-nextjs]]. Tháng 5/2026, Google Cloud khoá tài khoản và Railway bắt đầu bỏ phụ thuộc của data plane vào một nhà cung cấp [[railway-2026-gcp-khoa-tai-khoan]]. Giữa năm 2026, Railway thay CDN mua ngoài bằng CDN tự xây [[railway-2026-cdn-rust-wasm]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2022 | 2. Tăng trưởng | Logs V2: bỏ polling Docker mỗi 2 giây; Vector + GCS, gRPC stream tới frontend. | [[railway-2022-logs-v2]] |
| 2023 | 2. Tăng trưởng | Replica cho service: deployment instance, orchestrator trên Temporal, control plane network theo sự kiện (bài ra mắt tính năng). | [[railway-2023-horizontal-scaling]] |
| 2025 | 3. Quy mô lớn | Nixpacks → Railpack: BuildKit LLB, khoá phụ thuộc, cache theo hash biến đã dùng; image nhỏ hơn 38–77%. | [[railway-2025-railpack-bo-nix]] |
| 2026 | 3. Quy mô lớn | Incident US East: mất default route 20 phút; kết nối storage và tunnel kẹt trạng thái sai; chuyển site cũ sang tự sinh default route. | [[railway-2026-su-co-us-east]] |
| 2026 | 3. Quy mô lớn | Cấu hình CDN sai bật cache cho domain đã tắt CDN, lộ dữ liệu giữa user 52 phút; rollout CDN chia shard. | [[railway-2026-su-co-cache-du-lieu-user]] |
| 2026 | 2. Tăng trưởng | Frontend bỏ Next.js sang Vite + TanStack bằng hai PR; build từ hơn 10 phút xuống dưới 2 phút. | [[railway-2026-frontend-bo-nextjs]] |
| 2026 | 3. Quy mô lớn | GCP khoá tài khoản; cache định tuyến hết hạn làm mọi region mất traffic, khoảng 8 giờ. | [[railway-2026-gcp-khoa-tai-khoan]] |
| 2026 | 3. Quy mô lớn | Hikari: CDN tự xây, luật ở edge chạy bằng WASM. | [[railway-2026-cdn-rust-wasm]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[cdn-va-edge]]
- [[chi-phi-ha-tang]]
- [[ci-va-build-quy-mo-lon]]
- [[deploy-va-release-an-toan]]
- [[dns-va-network]]
- [[do-tin-cay-va-multi-region]]
- [[kien-truc-frontend]]
- [[migration-khong-downtime]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[realtime-va-fan-out]]
- [[su-co-va-postmortem]]
