---
type: "source"
company: "Vercel"
year: 2025
year_note: "published_time 2025-12-18 (meta trang nextjs.org). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://nextjs.org/blog/next-16-1"
tags: "Next.js, Turbopack, file system caching, next dev, Bundle Analyzer, serverExternalPackages, transitive dependencies"
concepts: ["ci-va-build-quy-mo-lon"]
fulltext: true
---
# Next.js 16.1

**[[vercel]] · 2025 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://nextjs.org/blog/next-16-1)

> Vercel vừa làm framework Next.js vừa bán nền tảng chạy nó; nhận định về sản phẩm của họ trong trang này đều là "theo Vercel". Thông báo phát hành (release note), ngắn.

## Thay đổi chính
- **Cache đĩa của Turbopack cho `next dev` ổn định và bật mặc định:** artifact của compiler lưu xuống đĩa nên khởi động lại dev server compile nhanh hơn nhiều ở project lớn. Các app nội bộ của Vercel đã dùng thử khoảng một năm; bước tiếp là cache cho `next build`.
- **`serverExternalPackages` cho phụ thuộc bắc cầu:** trước đó muốn không bundle một gói mà thư viện mình dùng phụ thuộc vào (ví dụ `sqlite`) thì phải thêm nó vào `package.json` của chính mình, lộ chi tiết nội bộ và có thể gây xung đột phiên bản; nay Turbopack tự xử lý.
- Bundle Analyzer thử nghiệm cho cả bundle server và client; bộ cài nhỏ đi khoảng 20 MB nhờ đơn giản hoá cache layer đĩa.

## Bài học cho SWE
- Cache bền của công cụ build đi theo lộ trình: dùng nội bộ lâu, bật cho dev, rồi mới cho build production.

## Liên quan
- [[vercel-2026-turbopack-incremental]] · [[vercel-2026-turbopack-giam-bo-nho]]
- [[ci-va-build-quy-mo-lon]]
