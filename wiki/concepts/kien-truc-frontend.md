---
type: concept
name: Kiến trúc frontend
sources: [meta-2020-facebook-com-tech-stack, wix-2021-hieu-nang-website-ha-tang, yelp-2026-webpack-sang-rspack, railway-2026-frontend-bo-nextjs, allegro-2026-micro-frontend-deploy-doc-lap, inngest-2026-bo-nextjs-sang-tanstack-start, cloudflare-2026-vinext-nextjs-bang-ai, tinder-2019-phoenix-experimentation-phan-2, shopify-2026-helix-native-migration, yelp-2026-server-driven-ui-nhat-quan, zerodha-2022-native-react-native-flutter, github-2020-javascript-sdk-48k-dong, etsy-2017-giam-kich-thuoc-anh, discord-2025-app-mobile-nhanh-hon, doximity-2026-newsfeed-ios-sang-swiftui, bumble-2020-error-tracking-client]
---
# Kiến trúc frontend

## Bài toán
Frontend bắt đầu là vài trang render ở server; lớn lên thành ứng dụng có trạng thái, nhiều team cùng sửa, và mỗi tính năng thêm vào là thêm byte phải tải. Ba trục lặp lại trong các nguồn: **render ở đâu** (server, client, hay lai), **tài nguyên gửi đi bao nhiêu và lúc nào** (kích thước bundle, round-trip, cache), và **nhiều team deploy độc lập thế nào** khi tất cả cùng nằm trong một trang.

Trang này giữ phần kiến trúc và hạ tầng phía frontend. Công cụ build và CI ở [[ci-va-build-quy-mo-lon]]; đổi ngôn ngữ kiểu (Flow → TypeScript, strict null checks) ở [[quan-ly-fleet-va-migrate-code]]. App mobile (React Native, Flutter, SwiftUI, server-driven UI) cũng nằm ở đây vì gặp cùng ba trục, cộng thêm ràng buộc của thiết bị yếu và phiên bản client sống lâu.

## Diễn tiến theo thời gian
- **2004→2020 · Facebook (Meta):** từ PHP render ở server, lớp công nghệ chồng lên dần làm site chậm và khó bảo trì; viết lại thành app React phía client. CSS nguyên tử sinh lúc build (CSS trang chủ −80%), JS chia ba tầng theo thời điểm cần, code cho A/B test và loại dữ liệu chỉ gửi khi cần, ngân sách JS theo team, server chuẩn bị dữ liệu ngay khi nhận request (Relay), `@stream`/`@defer`, prefetch theo route map. [[meta-2020-facebook-com-tech-stack]]
- **2015→2019 · Zerodha:** app giao dịch Kite: Android native (2015) và iOS chỉ là webview → React Native cho iOS (2017); trên Android tầm trung, tick giá qua `setState` không mượt và thư viện navigation lỗi nên vẫn phải giữ hai codebase → viết lại bằng Flutter khi còn alpha (2018, ngang tính năng sau khoảng 3 tháng nhờ codegen), thay app Android đầu 2019, iOS sáu tháng sau. Đội mobile hai người. [[zerodha-2022-native-react-native-flutter]]
- **2016→2026 · Allegro:** hơn 120 team, hơn 1.200 component trong một service render (Opbox); release train thủ công hai lần mỗi ngày thành nút thắt. Thử component dạng FaaS (bỏ vì chi phí mạng), rồi registry phiên bản: phiên bản mới mặc định tắt, team tự bật theo môi trường (0% → 5% → 95%), service vẫn tự deploy ba lần mỗi ngày qua canary; khoảng 240 ngày công tiết kiệm mỗi tháng. [[allegro-2026-micro-frontend-deploy-doc-lap]]
- **2017→2020 · GitHub:** SDK `@octokit/rest`: định nghĩa endpoint sinh mỗi đêm từ tài liệu API thay vì viết tay; tách thành core + plugin để người dùng trình duyệt chọn phần cần (kích thước bundle); TypeScript thay plugin kiểm tham số lúc chạy; v17 còn 10 dòng ghép core với ba plugin, chạy test của v16 trên v17 làm lưới an toàn. [[github-2020-javascript-sdk-48k-dong]]
- **2017 · Etsy:** chất lượng JPEG chọn theo từng ảnh thay hằng số 85 (tìm nhị phân theo điểm SSIM lúc upload, thêm khoảng 500 ms): chất lượng trung bình khoảng 73, dung lượng ảnh −25–30%. Sau khi js/css/font đã cache, khoảng 92% byte của trang listing là ảnh. [[etsy-2017-giam-kich-thuoc-anh]]
- **2018 · Bumble:** lỗi client của web và app Badoo/Bumble (web phát hành 1–2 lần/ngày, app một lần/tuần) gom về một hệ tự host; bản tổng hợp lỗi theo phiên bản là một bước của mỗi lần phát hành, so hai phiên bản để thấy lỗi mới và hồi quy. Lỗi client đến theo cơn (SDK Facebook iOS 10/7/2020 làm nhiều app sập) nên API nhận chỉ kiểm định dạng rồi đẩy vào hàng đợi. Bài 12/2020. [[bumble-2020-error-tracking-client]]
- **2019 · Tinder:** remote config (Levers) cho iOS, Android, Web: client khai báo manifest mọi Lever và kiểu, bỏ giá trị sai kiểu, có giá trị dự phòng khi backend đã bỏ Lever, chính sách khoá theo session; mỗi lần đọc Lever tự ghi metric. Client không revert được như server nên cấu hình từ xa là cơ chế rollback chính. [[tinder-2019-phoenix-experimentation-phan-2]]
- **2021 · Wix:** từ render ở client (rẻ cho backend) sang SSR (tốt cho SEO, nhưng mỗi request sinh HTML riêng); tách dữ liệu riêng của khách khỏi HTML để cache được ở trình duyệt và CDN; Brotli, HTTP/2, CDN động. [[wix-2021-hieu-nang-website-ha-tang]]
- **2022→2025 · Discord:** Android sang React Native (2022), rồi tối ưu theo power user: ảo hoá danh sách server (−14% bộ nhớ lúc khởi động với hơn 100 server), recycle trong chat list (tới −60% frame chậm), emoji picker Android viết lại native (chấp nhận hai codebase cho một màn hình), bỏ FlashList quay về list tự viết, FastestList trên RecyclerView với placeholder do phía native vẽ. [[discord-2025-app-mobile-nhanh-hon]]
- **2026 · Railway:** app chủ yếu chạy phía client nên bỏ Next.js (build hơn 10 phút, layout chắp vá trên Pages Router) sang Vite + TanStack; hai PR: gỡ phụ thuộc framework trước rồi đổi framework; build dưới 2 phút; chunk băm theo nội dung, phần lớn traffic phục vụ từ edge. [[railway-2026-frontend-bo-nextjs]]
- **2026 · Yelp:** đổi bundler Webpack → Rspack bằng cấu hình adapter, bật dần theo trang; build tích hợp −52%. [[yelp-2026-webpack-sang-rspack]]
- **2026 · Inngest:** đội nhỏ kiêm nhiều việc thấy Next.js App Router/RSC quá nặng về nhận thức; lùi khỏi RSC, nâng cấp, thử Turbopack hai lần vẫn load trang dev 10–12 giây. Prototype ba framework, chọn TanStack Start, chuyển một lần (Dev Server khoảng một tuần, Dashboard vài tuần của một engineer có AI chép mẫu); load trang dev còn 2–3 giây; bù PR khổng lồ bằng UAT, một lần rollback. [[inngest-2026-bo-nextjs-sang-tanstack-start]]
- **2026 · Cloudflare (nhà cung cấp):** viết lại bề mặt API Next.js trên Vite (vinext) thay vì dịch ngược output build như OpenNext, trong chưa tới một tuần bởi một người điều khiển AI (khoảng 1.100 USD token), với test chuyển từ repo Next.js làm đặc tả; build nhanh 1,6–4,4 lần, bundle nhỏ hơn khoảng 57% trên app thử 33 route. Pre-render theo traffic thật: chỉ render trước các trang chiếm 90% lượt xem. [[cloudflare-2026-vinext-nextjs-bang-ai]]
- **2026 · Shopify:** chuyển app Shopify (hơn 300 màn hình) từ React Native về native bằng công cụ agent Helix: checkpoint nhỏ với code cũ làm đặc tả, so ảnh bản mới với bản cũ ở cùng trạng thái bằng một model làm reviewer thiết kế (so pixel không dùng được giữa hai framework), review theo tài liệu kiến trúc. [[shopify-2026-helix-native-migration]]
- **2026 · Yelp, 4/2026:** server-driven UI dùng chung design system: một định nghĩa JSON mỗi component sinh thư viện Python, Kotlin, Swift, TypeScript; client gửi spec + version (`android@23.0`), backend chọn version component gửi được và gọi hàm `migrate` để backport khi có breaking change. [[yelp-2026-server-driven-ui-nhat-quan]]
- **2026 · Doximity, 9/2026:** newsfeed iOS từ UIKit sang SwiftUI không có ngày chuyển: section (lá) chuyển trước, nằm trong cell UIKit (`UIHostingConfiguration`); rồi đảo cầu nối để SwiftUI giữ phần cuộn, section UIKit còn lại được bọc; bật cho một phần nhỏ người dùng, gỡ giàn giáo khi ổn; benchmark cuộn p50/p95/p99 làm mốc. Làm được vì feed server-driven và logic nằm ngoài view. [[doximity-2026-newsfeed-ios-sang-swiftui]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Render ở server (PHP, SSR) | Hiển thị sớm, SEO | Mỗi request tốn server; HTML riêng khó cache | [[wix-2021-hieu-nang-website-ha-tang]] |
| App phía client | Tương tác phong phú | Bundle lớn, khởi động chậm nếu không chia tầng | [[meta-2020-facebook-com-tech-stack]], [[railway-2026-frontend-bo-nextjs]] |
| HTML giống nhau cho mọi khách + endpoint dữ liệu riêng | Cache ở trình duyệt, CDN | Thêm một round-trip cho phần cá nhân | [[wix-2021-hieu-nang-website-ha-tang]] |
| Một service render gom mọi component | Tập trung giám sát, hiệu năng | Deploy thành nút thắt chung | [[allegro-2026-micro-frontend-deploy-doc-lap]] |
| Registry phiên bản, team tự bật | Deploy độc lập, lùi tức thì | Cần hệ phân phối phiên bản, alert theo chủ | [[allegro-2026-micro-frontend-deploy-doc-lap]] |
| Framework server-first (Next.js App Router) | SSR, tối ưu sẵn | Không hợp app client-first; build chậm; directive và cache ngầm nặng với đội không chuyên frontend | [[railway-2026-frontend-bo-nextjs]], [[inngest-2026-bo-nextjs-sang-tanstack-start]] |
| Đổi framework một lần (big-bang) | Nhanh, không phải hạ tầng chạy song song | PR không review được, phải bù bằng UAT | [[inngest-2026-bo-nextjs-sang-tanstack-start]], [[railway-2026-frontend-bo-nextjs]] |
| Framework cross-platform tự vẽ (Flutter) | Một codebase; mượt với dữ liệu cập nhật liên tục trên máy tầm trung | Lỗi đồ hoạ của thiết bị làm đen cả app; tự viết plugin cho tính năng nền tảng | [[zerodha-2022-native-react-native-flutter]] |
| React Native + phần native cho màn hình nặng | Ra tính năng nhanh trên nhiều nền tảng | Ít biên hiệu năng trên Android yếu; hai codebase cho màn hình viết lại native | [[discord-2025-app-mobile-nhanh-hon]] |
| Đổi framework tăng dần qua cầu nối hai chiều | Không có ngày chuyển; rủi ro khoanh trong từng phần | Hai framework cùng sống một thời gian; sizing của view lồng phải kiểm kỹ | [[doximity-2026-newsfeed-ios-sang-swiftui]] |

## Quy tắc rút ra
1. **Tài nguyên frontend chỉ tăng nếu không có ngân sách:** đo kích thước theo team và cảnh báo trên mỗi merge request. [[meta-2020-facebook-com-tech-stack]]
2. **Khai báo phụ thuộc tĩnh (dữ liệu, code) để gửi sớm và song song,** thay vì phát hiện dần khi chạy (round-trip nối tiếp). [[meta-2020-facebook-com-tech-stack]] Xem [[batching-va-round-trip]].
3. **Tách phần riêng của từng người khỏi phần dùng chung để cache được.** [[wix-2021-hieu-nang-website-ha-tang]]
4. **Chọn kiến trúc render theo hình dạng sản phẩm,** không theo mặc định của hệ sinh thái. [[railway-2026-frontend-bo-nextjs]]
5. **Tách "deploy code" khỏi "bật phiên bản"** khi nhiều team chia nhau một trang. [[allegro-2026-micro-frontend-deploy-doc-lap]] Xem [[deploy-va-release-an-toan]].
6. **Thời gian phản hồi lúc dev là một chỉ số đáng đo như hiệu năng production;** khi nâng cấp và đổi bundler không cứu được thì vấn đề nằm ở mô hình của framework. [[inngest-2026-bo-nextjs-sang-tanstack-start]] [[railway-2026-frontend-bo-nextjs]]
7. **Ước lượng chi phí migration bằng cách chuyển thử vài route:** cả Railway và Inngest đều thấy chuyển một lần rẻ hơn dựng hạ tầng chạy song song. [[inngest-2026-bo-nextjs-sang-tanstack-start]] [[railway-2026-frontend-bo-nextjs]]
8. **Tối ưu client theo đuôi phân phối (máy yếu, power user), không theo trung bình;** thư viện chung tiện lúc làm có thể kém ở đúng chỗ đó, và được phép quay về cái tự viết hoặc chấp nhận hai codebase cho một màn hình khi số liệu đáng. [[discord-2025-app-mobile-nhanh-hon]] [[zerodha-2022-native-react-native-flutter]]
9. **Đổi framework UI không cần ngày chuyển nếu logic đã tách khỏi view:** chuyển lá trước trong khung cũ, rồi đảo cầu nối để khung mới chứa phần cũ còn lại. Đối chiếu với quy tắc 7: Railway và Inngest (web, đội nhỏ) thấy chuyển một lần rẻ hơn, Doximity (màn hình mobile dùng nhiều nhất) chọn tăng dần. [[doximity-2026-newsfeed-ios-sang-swiftui]] Xem [[migration-khong-downtime]].
10. **Phần phải khớp với API thật thì sinh từ tài liệu theo lịch,** và tách thư viện client để người dùng trình duyệt chỉ kéo phần cần. [[github-2020-javascript-sdk-48k-dong]]
11. **Khi tài nguyên tĩnh đã được cache, ảnh là phần lớn byte còn lại;** nén theo từng ảnh bằng thước đo gần mắt người thay vì một hằng số chung. [[etsy-2017-giam-kich-thuoc-anh]] Xem [[chi-phi-ha-tang]].

## Câu hỏi mở
- Chưa có nguồn đo chi phí server của SSR so với CSR theo quy mô.
- Hai nguồn rời Next.js năm 2026 (Railway, Inngest) đều là app chủ yếu chạy phía client của đội nhỏ; chưa có nguồn kể trường hợp RSC/App Router thành công ở quy mô lớn để đối chiếu.
- Micro-frontend kiểu Allegro (một service render, nhiều phiên bản trong bộ nhớ) và kiểu ghép ở trình duyệt (module federation): chưa có nguồn so sánh.
- Đổi framework một lần hay tăng dần: Railway, Inngest (web, đội nhỏ) chọn một lần; Doximity 2026 (màn hình mobile dùng nhiều nhất) chọn tăng dần qua cầu nối hai chiều; Zerodha 2018 viết lại cả app nhưng chạy song song với app cũ tới khi thay. Chưa có nguồn so hai cách trên cùng loại app.
- React Native trên Android yếu: Discord 2025 và Zerodha (2017–2018) cùng gặp; Discord hẹn xem lại phần native khi lên New Architecture, chưa có bài kể kết quả.
- Liên hệ: [[ci-va-build-quy-mo-lon]] (bundler, cache build), [[cache-va-invalidation]] (cache HTML ở CDN), [[migration-khong-downtime]] (đổi framework).
