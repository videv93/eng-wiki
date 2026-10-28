---
type: "source"
company: "Replicate"
year: 2025
year_note: "Năm theo sheet 'Tất cả bài'; ngày đăng 2025-08-10 theo danh sách bài của site (company-posts.json). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://replicate.com/blog/remote-mcp-server"
tags: "MCP, remote server, Cloudflare Workers, OAuth provider, KV, jq filter, context window, API token, tool use"
concepts: ["xac-thuc-va-phan-quyen", "bao-mat-ha-tang-va-secret"]
fulltext: true
---
# Announcing Replicate's remote MCP server

**[[replicate]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://replicate.com/blog/remote-mcp-server)

> Replicate là nền tảng chạy model qua API; số đo và nhận định về sản phẩm là "theo Replicate" (họ tự đo).

## Bối cảnh
- Bài ra mắt server MCP **remote** (`mcp.replicate.com`) cho Claude, Cursor, VS Code tìm, so sánh và chạy model; giữ phần thiết kế.

## Thay đổi chính
- **Lọc phản hồi bằng jq:** JSON của API (danh sách model kèm đầu vào, đầu ra, mô tả) dễ làm đầy cửa sổ ngữ cảnh. Công cụ do Stainless viết để model tự sinh một biểu thức `jq` theo schema phản hồi và nhiệm vụ, chạy bằng bản WebAssembly, và chỉ trả phần liên quan.
- **Vận hành:** chạy trên Cloudflare Workers với OAuth Provider Framework: người dùng nhập API token của Replicate trên một trang web, token nằm trong Cloudflare KV. Theo bài, công cụ AI không bao giờ thấy token; server làm trung gian gọi API thay người dùng.

## Bài học cho SWE
- Với agent, lọc phản hồi ở server theo yêu cầu quan trọng ngang chức năng.
- Giữ token ở server trung gian thu hẹp chỗ lộ token; bài không nêu thời hạn hay phạm vi quyền của token.

## Liên quan
- [[uber-2026-mcp-gateway]] · [[cloudflare-2025-workers-kv-thiet-ke-lai]] · [[replicate-2023-streaming-llm-sse]]
- [[xac-thuc-va-phan-quyen]] · [[bao-mat-ha-tang-va-secret]]
