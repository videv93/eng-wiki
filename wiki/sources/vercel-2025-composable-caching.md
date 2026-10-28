---
type: "source"
company: "Vercel"
year: 2025
year_note: "published_time 2025-01-03 (meta trang nextjs.org). Ngoài Roadmap đọc (sheet 'Tất cả bài'). Tính năng còn thử nghiệm lúc đăng."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://nextjs.org/blog/composable-caching"
tags: "Next.js, use cache, directive, cache key, closure, serialization, React Server Components, cacheLife, cacheTag, donut pattern"
concepts: ["cache-va-invalidation", "kien-truc-frontend"]
fulltext: true
---
# Composable Caching with Next.js

**[[vercel]] · 2025 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://nextjs.org/blog/composable-caching)

> Vercel vừa làm framework Next.js vừa bán nền tảng chạy nó; nhận định về sản phẩm của họ trong trang này đều là "theo Vercel".

## Bối cảnh
- Bài thứ hai sau [[vercel-2024-hanh-trinh-caching]]: vì sao `use cache` là một directive (như `use client`) mà không phải hàm `cache()`.

## Thay đổi chính
- Compiler biến hàm có `use cache` thành server function có cache, và các **phụ thuộc** của nó thành khoá: `getUser(id)` thì `id` thuộc khoá.
- **Closure:** hàm lồng trong component bắt biến cha (như `id` từ props); compiler thấy và tự đưa vào khoá. Theo Vercel, `cache()` ở runtime không nhìn được closure, phải ghi khoá tay, quên thì va chạm cache hoặc dữ liệu cũ, và biến nhạy cảm lọt vào khoá có thể gây cache poisoning.
- **Đầu vào không serialize được** (như `children` là JSX) nằm ngoài khoá và được thay bằng reference rồi điền lại ở caller, nên chỉ cache `<Profile>` còn `children` vẫn động. Bài ví với mẫu "donut": vỏ đã cache, lỗ giữa điền lúc chạy.
- Vòng đời `cacheLife('hours')`; tag gắn được sau khi fetch rồi `revalidateTag`.

## Bài học cho SWE
- Khoá cache sai là nguồn lỗi chính; để compiler suy khoá từ phụ thuộc đáng tin hơn kỷ luật tay.
- Phần không cache được luồn qua bằng tham chiếu để khỏi vô hiệu cả khối.

## Liên quan
- [[vercel-2024-hanh-trinh-caching]] · [[meta-2022-cache-made-consistent]]
- [[cache-va-invalidation]] · [[kien-truc-frontend]]
