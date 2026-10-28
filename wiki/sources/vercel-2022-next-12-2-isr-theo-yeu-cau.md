---
type: "source"
company: "Vercel"
year: 2022
year_note: "published_time 2022-06-28 (meta trang nextjs.org). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "2. Tăng trưởng"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://nextjs.org/blog/next-12-2"
tags: "Next.js, on-demand ISR, revalidation, Middleware, Edge Runtime, Edge API Routes, streaming SSR"
concepts: ["cache-va-invalidation", "kien-truc-frontend"]
fulltext: true
---
# Next.js 12.2

**[[vercel]] · 2022 · 2. Tăng trưởng · Độ khó: Dễ** — [bài gốc](https://nextjs.org/blog/next-12-2)

> Vercel vừa làm framework Next.js vừa bán nền tảng chạy nó; nhận định về sản phẩm của họ trong trang này đều là "theo Vercel". Thông báo phát hành (release note); số đo là theo Vercel.

## Thay đổi chính
- **ISR theo yêu cầu (on-demand) ổn định:** cập nhật trang tĩnh ngay khi dữ liệu ở CMS hay hệ thương mại đổi, không cần deploy lại và không phải chờ chu kỳ `revalidate`. Theo Vercel, khi chạy trên Vercel việc revalidate lan ra toàn cầu trong khoảng 300 ms.
- **Middleware ổn định** với API sửa theo phản hồi người dùng.
- **Edge Runtime (thử nghiệm) cho API Route và SSR:** khởi động nhanh hơn Node.js, hỗ trợ stream, nhưng không có API riêng của Node (ví dụ `fs`), nên Node vẫn là mặc định; chọn runtime theo từng route hoặc toàn app.

## Bài học cho SWE
- Vô hiệu cache theo sự kiện (webhook từ nguồn dữ liệu) bổ sung cho vô hiệu theo thời gian; hai cơ chế giải hai bài khác nhau.

## Liên quan
- [[vercel-2020-next-9-5-isr]] · [[vercel-2025-next-16-cache-components]]
- [[cache-va-invalidation]] · [[kien-truc-frontend]]
