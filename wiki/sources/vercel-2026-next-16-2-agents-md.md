---
type: "source"
company: "Vercel"
year: 2026
year_note: "published_time 2026-03-18 (meta trang nextjs.org). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "4. Điều chỉnh"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://nextjs.org/blog/next-16-2-ai"
tags: "Next.js, AGENTS.md, bundled docs, coding agent, eval, browser log forwarding, dev server lock file, next-browser, Partial Prerendering"
concepts: ["coding-agent-trong-engineering"]
fulltext: true
---
# Next.js 16.2: AI Improvements

**[[vercel]] · 2026 · 4. Điều chỉnh · Độ khó: Dễ** — [bài gốc](https://nextjs.org/blog/next-16-2-ai)

> Vercel vừa làm framework Next.js vừa bán nền tảng chạy nó; nhận định về sản phẩm của họ trong trang này đều là "theo Vercel". Thông báo phát hành (release note) phần dành cho agent. Kết quả eval là của Vercel; bài này không mô tả bộ eval.

## Thay đổi chính
- **Tài liệu đóng gói kèm package:** gói `next` chứa toàn bộ tài liệu dạng Markdown đúng phiên bản; `create-next-app` sinh `AGENTS.md` ngắn bảo agent đọc thư mục đó trước khi viết code. Theo eval của Vercel, tài liệu luôn có sẵn đạt 100% bài eval Next.js, cách dùng skill (tìm khi cần) tối đa 79%; lý giải của họ: agent thường không nhận ra lúc nào nên đi tìm tài liệu.
- **Lỗi trình duyệt chuyển về terminal mặc định** (mặc định chỉ error), vì agent làm việc chủ yếu qua terminal.
- **File khoá của dev server:** ghi PID, port, URL vào `.next/dev/lock`; process `next dev` thứ hai in lỗi kèm PID và URL để agent tự dừng hoặc kết nối. Khoá này cũng chặn hai `next build` chạy cùng lúc làm hỏng artifact.
- **`next-browser` (thử nghiệm):** CLI trả về cây component, props, shell PPR, lỗi, network dưới dạng văn bản để agent truy vấn từng lệnh trên một phiên trình duyệt bền; ví dụ tìm một lời gọi theo request làm cả trang thành động và bọc nó vào Suspense riêng.

## Bài học cho SWE
- Ngữ cảnh đặt sẵn đúng phiên bản thắng truy xuất theo yêu cầu khi người dùng (hay agent) không biết mình thiếu gì (một nguồn: Vercel).
- Thông báo lỗi có dữ liệu hành động được (PID, URL) giúp cả người lẫn máy.

## Liên quan
- [[vercel-2026-nextjs-cho-agent]] · [[vercel-2026-next-16-3-docs-cho-agent]]
- [[coding-agent-trong-engineering]]
