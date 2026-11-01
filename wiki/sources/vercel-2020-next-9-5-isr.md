---
type: "source"
company: "Vercel"
year: 2020
year_note: "published_time 2020-07-27 (meta trang nextjs.org). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://nextjs.org/blog/next-9-5"
tags: "Next.js, Incremental Static Regeneration, ISR, stale-while-revalidate, content hash, Cache-Control immutable, basePath, rewrites, webpack 5"
concepts: ["kien-truc-frontend", "cache-va-invalidation"]
fulltext: true
---
# Next.js 9.5

**[[vercel]] · 2020 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://nextjs.org/blog/next-9-5)

> Vercel vừa làm framework Next.js vừa bán nền tảng chạy nó; nhận định về sản phẩm của họ trong trang này đều là "theo Vercel". Thông báo phát hành (release note) nhiều tính năng; trang này chỉ giữ hai quyết định về cache.

## Thay đổi chính
- **ISR ổn định:** trang tĩnh được dựng lại ở nền khi có traffic, theo kiểu stale-while-revalidate: người dùng luôn nhận bản tĩnh đang có, bản mới chỉ thay vào sau khi dựng xong. Cùng với `fallback: true` (thêm trang tĩnh lúc chạy), theo Vercel Next.js tạo được số trang tĩnh không giới hạn mà vẫn có dữ liệu động.
- **Bundle băm theo nội dung:** trước 9.5, URL của script chứa build ID chung nên mỗi lần build lại là mất toàn bộ cache trình duyệt và edge. Nay mỗi bundle trang có hash của chính nó, trang không đổi giữa hai lần deploy thì giữ cache, gửi kèm `Cache-Control: public,max-age=31536000,immutable`.
- Các phần khác: `basePath`, `rewrites`/`redirects`/`headers` trong `next.config.js` (rewrite về app cũ phục vụ chuyển dần), webpack 5 beta, sửa lỗi file watching trên macOS ở thư viện chokidar.

## Bài học cho SWE
- Tên file theo nội dung (thay vì theo build) là cách rẻ nhất để vô hiệu cache đúng phần đã đổi.
- Stale-while-revalidate đổi freshness lấy việc không bao giờ chặn người đọc; cần chấp nhận một khoảng dữ liệu cũ.

## Liên quan
- [[vercel-2024-hanh-trinh-caching]] · [[vercel-2022-next-12-2-isr-theo-yeu-cau]] · [[vercel-2020-incremental-adoption]]
- [[kien-truc-frontend]] · [[cache-va-invalidation]]
