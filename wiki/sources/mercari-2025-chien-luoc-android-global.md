---
type: "source"
company: "Mercari"
year: 2025
year_note: "Ngày 2025-11-20 trong URL. Ngoài sheet (series Global App)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "1. Bức tranh tổng thể"
url: "https://engineering.mercari.com/en/blog/entry/20251120-behind-the-global-launch-decoding-the-android-engineering-strategy-for-our-new-app/"
tags: "Android, native vs cross-platform, Jetpack Compose, React Native, Flutter, monorepo, modules-graph-assert, one global build, remote config, BFF, gRPC, Wire"
concepts: ["kien-truc-frontend", "deploy-va-release-an-toan"]
fulltext: true
---
# Behind the Global Launch: Decoding the Android Engineering Strategy for Our New App

**[[mercari]] · 2025 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://engineering.mercari.com/en/blog/entry/20251120-behind-the-global-launch-decoding-the-android-engineering-strategy-for-our-new-app/)

> Một bài trong series Global App (ngoài sheet). Phía iOS: [[mercari-2025-ios-monorepo]].

## Bối cảnh
- Mercari đã chạy cả ba hướng: app Nhật Jetpack Compose (viết lại khoảng 3 năm trước, hơn 10 triệu lượt tải), Mercari US React Native, Mercari Hallo Flutter. Tiêu chí cho app mới: ra nhanh, đội nhỏ, nền mở rộng được lâu dài.

## Thay đổi chính
- **Native thay vì cross-platform:** theo bài, hybrid nhìn trên giấy thì nhanh hơn, nhưng lựa chọn đúng tuỳ tài sản sẵn có. Kinh nghiệm Hallo (Flutter): **nền móng sẵn có không dùng lại được**, phải dựng lại thư viện xác thực, logging sự kiện, thí nghiệm, CI/CD. App native dùng lại hết.
- **Monorepo** hai thư mục chính: `product` (jp, global; mỗi cái có app/core/feature) và `library` (nền dùng chung). Plugin **modules-graph-assert** kiểm đồ thị phụ thuộc trên CI và làm build fail nếu vi phạm: module sản phẩm không phụ thuộc sản phẩm khác; library không phụ thuộc product. Giữ ranh giới để còn tách repo khi cần.
- **Một bản build toàn cầu** (một APK/AAB cho mọi vùng) thay vì build theo nước: một thứ để test và phát hành, sửa lỗi tới mọi người cùng lúc, không trôi dạt giữa các bản. Khác biệt theo nước do **BFF và remote config** (feature flag theo nước) quyết định. Đổi lại: một lỗi nghiêm trọng ảnh hưởng mọi vùng cùng lúc.
- **BFF + gRPC** (thư viện Wire của Square, hợp stack OkHttp) thay REST của app Nhật. Giá: duy trì hai client stack vì các dịch vụ dùng chung vẫn REST, cần cơ chế phân phối proto, công cụ debug gRPC kém JSON cho developer và QA.

## Vì sao
- Tốc độ của đội nhỏ đến từ tài sản dùng lại được, không từ framework.

## Bài học cho SWE
- So framework phải tính cả hệ sinh thái nội bộ đã có cho từng lựa chọn.
- Ranh giới monorepo phải được kiểm bằng máy trên CI, không chỉ bằng guideline (phía iOS mới có guideline).
- Một build cho mọi thị trường đẩy khác biệt về cấu hình phía server; đó là đánh đổi bán kính ảnh hưởng lấy đơn giản phát hành.

## Liên quan
- [[kien-truc-frontend]] · [[deploy-va-release-an-toan]]
- Cùng series: [[mercari-2025-ios-monorepo]] · [[mercari-2025-cap-nhat-mobile-nhanh]] · [[mercari-2025-global-web-app]]
- Chọn framework mobile theo trải nghiệm: [[zerodha-2022-native-react-native-flutter]] · [[discord-2025-app-mobile-nhanh-hon]]
