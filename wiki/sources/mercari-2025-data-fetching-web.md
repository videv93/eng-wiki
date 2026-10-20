---
type: "source"
company: "Mercari"
year: 2025
year_note: "Ngày 2025-11-20 trong URL. Ngoài sheet (series Global App)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.mercari.com/en/blog/entry/20251120-data-fetching-strategy-for-mercari-global-marketplace-web-app/"
tags: "data fetching, Connect protocol, gRPC, BFF, Data Access Layer, interceptor, X-Request-Id, Buf, proto to TypeScript SDK, React Server Components, cache(), one call per screen"
concepts: ["kien-truc-frontend", "batching-va-round-trip"]
fulltext: true
---
# Data fetching strategy for Mercari Global Marketplace web app

**[[mercari]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.mercari.com/en/blog/entry/20251120-data-fetching-strategy-for-mercari-global-marketplace-web-app/)

> Một bài trong series Global App (ngoài sheet). Lý do có BFF chung và so sánh với web Nhật (hơn 20 fetch mỗi trang chi tiết): [[mercari-2025-global-web-app]].

## Bối cảnh
- Web Global là Next.js (React Server Components) trong monorepo module hoá; BFF viết bằng gRPC, dùng chung với iOS và Android.

## Thay đổi chính
- **Connect protocol** (connect-node trên server Next.js): RPC qua HTTP, tương thích ngữ nghĩa với gRPC, cùng giao thức với BFF. Kiểu TypeScript sinh từ Protobuf bằng Buf; GitHub Action chạy mỗi khi `.proto` đổi, sinh SDK TypeScript và **xuất bản thành gói npm nội bộ**.
- **Data Access Layer (DAL)** là module duy nhất nói chuyện với BFF: transport cấu hình một chỗ (HTTP/2) với chuỗi interceptor: logger sinh `X-Request-Id` để lần theo request qua microservice; platform đặt `X-Platform: web` (BFF dùng chung với app); auth đọc token từ cookie; locale suy vùng và ngôn ngữ từ host + đường dẫn (`X-Region-Code`, `Accept-Language`). Service chia theo domain (cart, item-detail, account), hàm bậc cao bọc lỗi chung (ví dụ gRPC `NotFound` → trang 404 của Next.js).
- **Một lần gọi BFF cho mỗi màn hình**: feature module (RSC) gọi DAL để lấy toàn bộ dữ liệu màn hình; cache trong một request bằng `cache()` của React.

## Vì sao
- Hợp đồng sinh từ proto giữ kiểu frontend khớp backend mà không viết tay; gom mọi thứ cắt ngang (auth, locale, tracing, lỗi) vào một tầng để feature không lặp lại.

## Bài học cho SWE
- Từ nhiều fetch nối tiếp sang một lời gọi theo màn hình là chuyển việc ghép dữ liệu về phía server gần backend.
- Header ngữ cảnh (request id, nền tảng, vùng) đặt ở một chỗ để BFF dùng chung phân biệt được client.

## Liên quan
- [[kien-truc-frontend]] · [[batching-va-round-trip]]
- Cùng series: [[mercari-2025-global-web-app]] · [[mercari-2025-i18n-web-monorepo]] · [[mercari-2025-readability-modular-monolith]]
- Khai báo phụ thuộc dữ liệu để server lấy sớm: [[meta-2020-facebook-com-tech-stack]]
