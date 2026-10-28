---
type: "source"
company: "Vercel"
year: 2024
year_note: "published_time 2024-10-24 (meta trang nextjs.org). Ngoài Roadmap đọc (sheet 'Tất cả bài'). Bản thử nghiệm (cờ dynamicIO, canary) lúc đăng."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://nextjs.org/blog/our-journey-with-caching"
tags: "Next.js, App Router, caching, fetch cache, unstable_cache, Partial Prerendering, Suspense, use cache, cacheTag, cacheLife, revalidateTag, dynamicIO"
concepts: ["cache-va-invalidation", "kien-truc-frontend"]
fulltext: true
---
# Our Journey with Caching

**[[vercel]] · 2024 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://nextjs.org/blog/our-journey-with-caching)

> Vercel vừa làm framework Next.js vừa bán nền tảng chạy nó; nhận định về sản phẩm của họ trong trang này đều là "theo Vercel". Bài giải thích hướng đi, chưa phải tính năng ổn định.

## Bối cảnh
- Theo Vercel, bottleneck frontend phổ biến nhất là waterfall client-server. App Router đưa fetch về server (Server Components, một round-trip), nhưng server đôi khi phải dynamic; Partial Prerendering ra đời để giữ cả tốc độ tải đầu lẫn dữ liệu động.
- Cái giá nằm ở cache: `fetch()` mặc định bị cache nên prototype và app rất động khó chịu; truy cập DB không qua `fetch()` thì không có công cụ kiểm soát; `unstable_cache()` kém tiện, nên phải thêm cấu hình cấp segment (`dynamic`, `revalidate`...) làm lối thoát.

## Thay đổi chính
- Chế độ thử nghiệm chỉ còn `<Suspense>` và `use cache`. Khi component dùng dữ liệu, cookie, header, giờ hay số ngẫu nhiên thì **build báo lỗi buộc chọn**:
  - **Động:** bọc `<Suspense>`; không có gì bị cache ngầm, vỏ trang vẫn tức thì.
  - **Tĩnh:** `use cache` ở page hay layout; trang render tĩnh.
  - **Lai:** `use cache` ở layout, phần động trong page, hoặc `use cache` trên từng hàm async (khoá gồm tham số và biến closure).
- `cacheTag()` + `revalidateTag()` để vô hiệu hoá (gắn tag được sau khi có dữ liệu); `cacheLife()` cho vòng đời theo mức "seconds" đến "max".
- Thay đổi gây vỡ chính: bỏ cache `fetch()` mặc định.

## Bài học cho SWE
- Cache ngầm tăng tốc nhưng gây bất ngờ; bắt người viết nói rõ "động hay cache" ngay chỗ dùng dữ liệu.

## Liên quan
- [[vercel-2025-composable-caching]] · [[vercel-2026-next-16-3-instant-navigations]] · [[vercel-2022-layouts-rfc]]
- [[cache-va-invalidation]] · [[kien-truc-frontend]]
