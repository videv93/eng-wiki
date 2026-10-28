---
type: "source"
company: "Vercel"
year: 2026
year_note: "published_time 2026-06-26 (meta trang nextjs.org). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "4. Điều chỉnh"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://nextjs.org/blog/next-16-3-ai-improvements"
tags: "Next.js, AGENTS.md, Skills, MCP, next-devtools-mcp, error pages, llms.txt, Cache Components, coding agent"
concepts: ["coding-agent-trong-engineering"]
fulltext: true
---
# Next.js 16.3: AI Improvements

**[[vercel]] · 2026 · 4. Điều chỉnh · Độ khó: Dễ** — [bài gốc](https://nextjs.org/blog/next-16-3-ai-improvements)

> Vercel vừa làm framework Next.js vừa bán nền tảng chạy nó; nhận định về sản phẩm của họ trong trang này đều là "theo Vercel". Thông báo phát hành (release note) phần dành cho agent.

## Thay đổi chính
- **Một kênh kiến thức thay hai kênh:** `next dev` tự ghi và cập nhật khối trỏ tới tài liệu đóng gói trong `AGENTS.md` (chỉ khi phát hiện agent, giữ nguyên phần ngoài marker, tắt được). Vì tài liệu đã tới agent qua đường đó, Vercel **bỏ các Skill kiến thức** và **bỏ công cụ knowledge base khỏi MCP server**; Skill chỉ còn cho quy trình nhiều bước.
- **MCP gọn lại, thêm công cụ compile:** `get_compilation_issues` cho cả project và `compile_route` cho một route trả lời "code có compile không" từ dev server đang chạy, thay cho chạy `next build` (quá nặng khi đang sửa).
- **Lỗi viết cho agent:** overlay và terminal (cả `next build`, log CI) hiện menu cách sửa có nhãn; mỗi lỗi có trang riêng mô tả mẫu sửa, đánh đổi giữa các cách và các bẫy hay gặp.
- **Tài liệu dạng Markdown:** thêm `.md` vào URL hoặc gửi `Accept: text/markdown`; có `llms.txt`.

## Bài học cho SWE
- Khi một kênh ngữ cảnh đủ tốt, gỡ các kênh trùng để agent khỏi đọc hai nguồn lệch nhau.

## Liên quan
- [[vercel-2026-next-16-2-agents-md]] · [[vercel-2026-nextjs-cho-agent]] · [[vercel-2026-next-16-3-instant-navigations]]
- [[coding-agent-trong-engineering]]
