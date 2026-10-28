---
type: "source"
company: "Vercel"
year: 2020
year_note: "published_time 2020-11-18 (meta trang nextjs.org). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "2. Tăng trưởng"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "1. Bức tranh tổng thể"
url: "https://nextjs.org/blog/incremental-adoption"
tags: "Next.js, adoption dần, basePath, rewrites, proxy, micro-frontends, monorepo, subdomain, Next.js 9.5"
concepts: ["kien-truc-frontend", "migration-khong-downtime"]
fulltext: true
---
# Incrementally Adopting Next.js

**[[vercel]] · 2020 · 2. Tăng trưởng · Độ khó: Dễ** — [bài gốc](https://nextjs.org/blog/incremental-adoption)

> Vercel vừa làm framework Next.js vừa bán nền tảng chạy nó; nhận định về sản phẩm của họ trong trang này đều là "theo Vercel". Bài kèm chào hàng nền tảng Vercel; giữ phần ba cách chuyển dần.

## Bối cảnh
- Codebase frontend nhiều năm tuổi mà viết lại hết tốn nhiều năm. Bài đề xuất đưa Next.js vào từng phần.

## Thay đổi chính
Ba cách, đều có một lớp định tuyến đứng trước hai app:
- **Subpath:** proxy chuyển mọi thứ dưới `/store` sang app Next.js mới; `basePath` (từ 9.5) làm asset và link khớp đường dẫn đó.
- **Rewrites:** app Next.js đứng ở gốc domain, trang đã có thì tự phục vụ, route khác `rewrites` về app cũ (cần một rewrite no-op đứng đầu để kiểm trang trước khi proxy).
- **Micro-frontend + monorepo + subdomain:** mỗi phần một project deploy riêng, mỗi thay đổi một preview.

## Bài học cho SWE
- Kiểu strangler: route nào xong trỏ sang app mới, chưa xong giữ app cũ; chia ranh giới theo URL để deploy và rollback riêng.

## Liên quan
- [[allegro-2026-micro-frontend-deploy-doc-lap]] · [[vercel-2022-layouts-rfc]]
- [[kien-truc-frontend]] · [[migration-khong-downtime]]
