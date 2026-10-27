---
type: "source"
company: "Vercel"
year: 2019
year_note: "published_time 2019-02-19 (meta trang nextjs.org). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://nextjs.org/blog/webpack-memory"
tags: "webpack, memory profiling, next build, Serverless Next.js, compilation.assets, CachedSource, semaphore, output.futureEmitAssets, heap Node.js"
concepts: ["kien-truc-frontend", "load-shedding-va-backpressure"]
fulltext: true
---
# Next.js 8 Webpack Memory Improvements

**[[vercel]] · 2019 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://nextjs.org/blog/webpack-memory)

## Bối cảnh
- Khi làm Serverless Next.js, `next build` trên project vài trăm trang ngốn RAM, đôi khi vượt trần heap khoảng 1,4 GB của Node.js. Theo Vercel, framework phải chạy tốt từ một đến hàng nghìn trang.

## Thay đổi chính
- Profile bằng Chrome DevTools: webpack cấp phát một cục **548 MB** một lần, tăng theo số trang.
- **Song song vô hạn:** bước ghi asset sinh và ghi mọi file cùng lúc. Sửa bằng semaphore **15 file đồng thời**: cục cấp phát còn **34 MB**, nhưng build thật vẫn hết RAM.
- **Cache vô ích:** asset là `CachedSource`, giữ kết quả `source()` trong RAM tới khi bị huỷ, trong khi không plugin nào gọi lại sau khi ghi. Cùng tác giả webpack, họ thêm `output.futureEmitAssets`: cục cấp phát còn **182 KB**. Next.js 8 bật sẵn; người dùng webpack khác cũng hưởng.

## Bài học cho SWE
- "Làm tất cả cùng lúc" đẩy RAM tăng theo N; giới hạn đồng thời bằng một hằng nhỏ giữ RAM gần phẳng.
- Chỉ cache khi có người đọc lại. Một lần sửa chưa đủ: sau khi chặn song song, profile tiếp mới lộ ra cache.

## Liên quan
- [[yelp-2026-webpack-sang-rspack]] · [[vercel-2024-turbopack-dev-stable]]
- [[kien-truc-frontend]] · [[load-shedding-va-backpressure]]
