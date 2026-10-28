---
type: "source"
company: "Vercel"
year: 2024
year_note: "published_time 2024-10-21 (meta trang nextjs.org). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://nextjs.org/blog/next-15"
tags: "Next.js, caching defaults, fetch, GET Route Handlers, Client Router Cache, staleTimes, async request APIs, codemod, Server Actions security, self-hosting, Cache-Control"
concepts: ["cache-va-invalidation", "quan-ly-fleet-va-migrate-code", "bao-mat-ha-tang-va-secret"]
fulltext: true
---
# Next.js 15

**[[vercel]] · 2024 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://nextjs.org/blog/next-15)

> Vercel vừa làm framework Next.js vừa bán nền tảng chạy nó; nhận định về sản phẩm của họ trong trang này đều là "theo Vercel". Thông báo phát hành (release note); đây là bản phát hành đổi mặc định cache mà [[vercel-2024-hanh-trinh-caching]] nói tới.

## Thay đổi chính
- **Đổi mặc định cache (breaking):** `fetch`, `GET` Route Handler và Client Router Cache chuyển từ "cache mặc định" sang "không cache mặc định". Theo Vercel, mặc định cũ được chọn vì nhanh nhất nhưng tương tác kém với Partial Prerendering và thư viện bên thứ ba dùng `fetch`. Router phía client đặt `staleTime` 0 cho Page (vẫn giữ `loading.js` 5 phút); muốn hành vi cũ thì tự bật lại.
- **API theo request thành async (breaking):** `cookies`, `headers`, `params`, `searchParams` phải `await`, để server biết chỗ nào phải chờ request và render trước phần còn lại. Vẫn synchronous call được tạm thời kèm cảnh báo tới bản major sau; codemod tự chuyển, có CLI `@next/codemod` hướng dẫn nâng cấp.
- **Server Actions an toàn hơn:** ID không đoán được, tính lại định kỳ giữa các build; action không dùng không lộ ID ra bundle. Vercel vẫn nhắc coi Server Action là endpoint HTTP công khai.
- **Self-hosting:** không ghi đè `Cache-Control` do người dùng đặt, cấu hình được thời gian stale-while-revalidate.

## Bài học cho SWE
- Đổi mặc định gây vỡ trên nhiều app cần ba thứ: lý do rõ, đường quay về hành vi cũ, và codemod kèm giai đoạn cảnh báo.

## Liên quan
- [[vercel-2024-hanh-trinh-caching]] · [[vercel-2025-next-16-cache-components]] · [[vercel-2023-bao-mat-server-components-actions]]
- [[cache-va-invalidation]] · [[quan-ly-fleet-va-migrate-code]] · [[bao-mat-ha-tang-va-secret]]
