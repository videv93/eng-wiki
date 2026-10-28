---
type: "source"
company: "Vercel"
year: 2021
year_note: "published_time 2021-10-26 (meta trang nextjs.org). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://nextjs.org/blog/next-12"
tags: "Next.js, SWC, Rust, Babel, Terser, Middleware, Edge, output file tracing, @vercel/nft, React Server Components, ES modules"
concepts: ["doi-ngon-ngu-va-runtime", "ci-va-build-quy-mo-lon", "kien-truc-frontend"]
fulltext: true
---
# Next.js 12

**[[vercel]] · 2021 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://nextjs.org/blog/next-12)

> Vercel vừa làm framework Next.js vừa bán nền tảng chạy nó; nhận định về sản phẩm của họ trong trang này đều là "theo Vercel". Thông báo phát hành (release note); số đo là theo Vercel, không nêu điều kiện đo.

## Thay đổi chính
- **Compiler Rust (SWC) thay Babel:** theo Vercel, biến đổi mã nhanh hơn Babel 17 lần, refresh local nhanh khoảng 3 lần và build nhanh khoảng 5 lần. Phải viết lại các phép biến đổi Babel của Next.js bằng Rust, kể cả một parser CSS mới cho `styled-jsx`. Project có cấu hình Babel riêng tự động không dùng compiler mới.
- **Minify bằng SWC (nhanh hơn Terser 7 lần, theo Vercel) để tuỳ chọn** cho tới khi kiểm chứng đủ, vì nó thay một hạ tầng đã dùng nhiều năm.
- **Middleware:** code chạy trước request (rewrite, redirect, header) trên runtime hạn chế theo Web API, chạy cả ở `next start` lẫn edge.
- **Output file tracing:** đưa `@vercel/nft` (đã chạy hơn 2 năm trên Vercel) vào framework: mỗi trang/API route có danh sách file cần thiết, thay tuỳ chọn `target` gom mọi phụ thuộc vào bundle; hướng tới output standalone cho image Docker nhỏ.
- Thử nghiệm: React Server Components, SSR streaming, import ES module qua URL.
- Mặc định từ 12: ES modules được ưu tiên hơn CommonJS (thử nghiệm từ 11.1); module chỉ có CommonJS vẫn import được.

## Bài học cho SWE
- Đổi công cụ build sang ngôn ngữ native vẫn giữ lối thoát: ai có cấu hình cũ thì tự rơi về đường cũ, phần rủi ro (minify) để tuỳ chọn.

## Liên quan
- [[vercel-2019-webpack-memory]] · [[vercel-2022-next-13-app-router-beta]]
- [[doi-ngon-ngu-va-runtime]] · [[ci-va-build-quy-mo-lon]] · [[kien-truc-frontend]]
