---
type: concept
name: Kiến trúc frontend
sources: [meta-2020-facebook-com-tech-stack, wix-2021-hieu-nang-website-ha-tang, yelp-2026-webpack-sang-rspack, railway-2026-frontend-bo-nextjs, allegro-2026-micro-frontend-deploy-doc-lap]
---
# Kiến trúc frontend

## Bài toán
Frontend bắt đầu là vài trang render ở server; lớn lên thành ứng dụng có trạng thái, nhiều team cùng sửa, và mỗi tính năng thêm vào là thêm byte phải tải. Ba trục lặp lại trong các nguồn: **render ở đâu** (server, client, hay lai), **tài nguyên gửi đi bao nhiêu và lúc nào** (kích thước bundle, round-trip, cache), và **nhiều team deploy độc lập thế nào** khi tất cả cùng nằm trong một trang.

Trang này giữ phần kiến trúc và hạ tầng phía frontend. Công cụ build và CI ở [[ci-va-build-quy-mo-lon]]; đổi ngôn ngữ kiểu (Flow → TypeScript) ở [[quan-ly-fleet-va-migrate-code]].

## Diễn tiến theo thời gian
- **2004→2020 · Facebook (Meta):** từ PHP render ở server, lớp công nghệ chồng lên dần làm site chậm và khó bảo trì; viết lại thành app React phía client. CSS nguyên tử sinh lúc build (CSS trang chủ −80%), JS chia ba tầng theo thời điểm cần, code cho A/B test và loại dữ liệu chỉ gửi khi cần, ngân sách JS theo team, server chuẩn bị dữ liệu ngay khi nhận request (Relay), `@stream`/`@defer`, prefetch theo route map. [[meta-2020-facebook-com-tech-stack]]
- **2016→2026 · Allegro:** hơn 120 team, hơn 1.200 component trong một service render (Opbox); release train thủ công hai lần mỗi ngày thành nút thắt. Thử component dạng FaaS (bỏ vì chi phí mạng), rồi registry phiên bản: phiên bản mới mặc định tắt, team tự bật theo môi trường (0% → 5% → 95%), service vẫn tự deploy ba lần mỗi ngày qua canary; khoảng 240 ngày công tiết kiệm mỗi tháng. [[allegro-2026-micro-frontend-deploy-doc-lap]]
- **2021 · Wix:** từ render ở client (rẻ cho backend) sang SSR (tốt cho SEO, nhưng mỗi request sinh HTML riêng); tách dữ liệu riêng của khách khỏi HTML để cache được ở trình duyệt và CDN; Brotli, HTTP/2, CDN động. [[wix-2021-hieu-nang-website-ha-tang]]
- **2026 · Railway:** app chủ yếu chạy phía client nên bỏ Next.js (build hơn 10 phút, layout chắp vá trên Pages Router) sang Vite + TanStack; hai PR: gỡ phụ thuộc framework trước rồi đổi framework; build dưới 2 phút; chunk băm theo nội dung, phần lớn traffic phục vụ từ edge. [[railway-2026-frontend-bo-nextjs]]
- **2026 · Yelp:** đổi bundler Webpack → Rspack bằng cấu hình adapter, bật dần theo trang; build tích hợp −52%. [[yelp-2026-webpack-sang-rspack]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Render ở server (PHP, SSR) | Hiển thị sớm, SEO | Mỗi request tốn server; HTML riêng khó cache | [[wix-2021-hieu-nang-website-ha-tang]] |
| App phía client | Tương tác phong phú | Bundle lớn, khởi động chậm nếu không chia tầng | [[meta-2020-facebook-com-tech-stack]], [[railway-2026-frontend-bo-nextjs]] |
| HTML giống nhau cho mọi khách + endpoint dữ liệu riêng | Cache ở trình duyệt, CDN | Thêm một round-trip cho phần cá nhân | [[wix-2021-hieu-nang-website-ha-tang]] |
| Một service render gom mọi component | Tập trung giám sát, hiệu năng | Deploy thành nút thắt chung | [[allegro-2026-micro-frontend-deploy-doc-lap]] |
| Registry phiên bản, team tự bật | Deploy độc lập, lùi tức thì | Cần hệ phân phối phiên bản, alert theo chủ | [[allegro-2026-micro-frontend-deploy-doc-lap]] |
| Framework server-first (Next.js App Router) | SSR, tối ưu sẵn | Không hợp app client-first; build chậm | [[railway-2026-frontend-bo-nextjs]] |

## Quy tắc rút ra
1. **Tài nguyên frontend chỉ tăng nếu không có ngân sách:** đo kích thước theo team và cảnh báo trên mỗi merge request. [[meta-2020-facebook-com-tech-stack]]
2. **Khai báo phụ thuộc tĩnh (dữ liệu, code) để gửi sớm và song song,** thay vì phát hiện dần khi chạy (round-trip nối tiếp). [[meta-2020-facebook-com-tech-stack]] Xem [[batching-va-round-trip]].
3. **Tách phần riêng của từng người khỏi phần dùng chung để cache được.** [[wix-2021-hieu-nang-website-ha-tang]]
4. **Chọn kiến trúc render theo hình dạng sản phẩm,** không theo mặc định của hệ sinh thái. [[railway-2026-frontend-bo-nextjs]]
5. **Tách "deploy code" khỏi "bật phiên bản"** khi nhiều team chia nhau một trang. [[allegro-2026-micro-frontend-deploy-doc-lap]] Xem [[deploy-va-release-an-toan]].

## Câu hỏi mở
- Chưa có nguồn đo chi phí server của SSR so với CSR theo quy mô.
- Micro-frontend kiểu Allegro (một service render, nhiều phiên bản trong bộ nhớ) và kiểu ghép ở trình duyệt (module federation): chưa có nguồn so sánh.
- Liên hệ: [[ci-va-build-quy-mo-lon]] (bundler, cache build), [[cache-va-invalidation]] (cache HTML ở CDN), [[migration-khong-downtime]] (đổi framework).
