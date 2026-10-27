---
type: "source"
company: "Vercel"
year: 2026
year_note: "published_time 2026-03-25 (meta trang nextjs.org). Ngoài Roadmap đọc (sheet 'Tất cả bài'). Adapter API ổn định từ Next.js 16.2; adapter Netlify, Cloudflare, AWS khi đó còn đang làm."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "1. Bức tranh tổng thể"
url: "https://nextjs.org/blog/nextjs-across-platforms"
tags: "Next.js, Adapter API, OpenNext, build output, test suite, verified adapters, working group, Netlify, Cloudflare, AWS Amplify, self-hosting"
concepts: ["kien-truc-frontend", "kiem-thu-do-tin-cay"]
fulltext: true
---
# Next.js Across Platforms: Adapters, OpenNext, and Our Commitments

**[[vercel]] · 2026 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://nextjs.org/blog/nextjs-across-platforms)

> Vercel vừa làm framework Next.js vừa bán nền tảng chạy nó; nhận định về sản phẩm của họ trong trang này đều là "theo Vercel". Bài còn có lời của đối tác (Netlify, Cloudflare, OpenNext); chỉ giữ phần cơ chế.

## Bối cảnh
- Nhiều app Next.js chạy như một server Node.js `next start`. Khi scale ra nhiều instance, theo bài có những thứ **phải đúng** (cache đồng bộ giữa instance, revalidation lan truyền, streaming), cộng các lựa chọn hiệu năng (CDN toàn cầu, edge, cold start của serverless). Các khả năng (streaming, Server Components, PPR, middleware, Cache Components) và cách chúng tương tác chưa từng được mô tả chính thức, nên nhà cung cấp nền tảng khó hỗ trợ đầy đủ. Một kỹ sư Netlify nói khoảng 90% vấn đề quy về thiếu cách ổn định, có tài liệu để cấu hình và đọc build output.
- OpenNext (dự án cộng đồng) lấp chỗ trống bằng cách dịch build output của Next.js sang primitive của từng nhà cung cấp, đầu tiên cho AWS.

## Thay đổi chính
- **Adapter API (Next.js 16.2):** build sinh mô tả có kiểu và có phiên bản của ứng dụng (route, prerender, asset tĩnh, runtime, phụ thuộc, luật cache, quyết định routing); adapter đọc và ánh xạ lên hạ tầng. Hai hook: `modifyConfig`, `onBuildComplete`; breaking change chỉ ở major. Adapter của Vercel dùng chính hợp đồng này, không có hook riêng (theo Vercel).
- **Bộ test dùng chung:** test của Next.js (streaming, cache, điều hướng, tình huống thực) mở cho tác giả adapter, cho kết quả đạt/không theo từng tính năng, cùng bộ Vercel tự dùng. Tính năng mới ra thì hành vi được mã hoá vào test.
- **Adapter "verified":** mã nguồn mở và qua toàn bộ test thì được đặt dưới org Next.js trên GitHub và liệt kê trong tài liệu; do chính đội làm sở hữu. Adapter đóng nguồn vẫn dùng được cùng API.
- **Working group hệ sinh thái:** diễn đàn thường trực giữa đội Next.js và nhà cung cấp; ghi chú họp công khai; breaking change báo trước tương xứng quy mô.

## Bài học cho SWE
- Muốn hệ sinh thái chạy được thứ mình làm ở nhiều nơi, cần một hợp đồng ổn định, có kiểu và có phiên bản; đừng để họ dịch ngược từ đầu ra nội bộ.
- Bộ test dùng chung là cách đo "tương thích" công bằng, kể cả với chính nền tảng của mình.

## Liên quan
- [[cloudflare-2026-vinext-nextjs-bang-ai]] · [[railway-2026-frontend-bo-nextjs]]
- [[kien-truc-frontend]] · [[kiem-thu-do-tin-cay]]
