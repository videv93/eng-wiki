---
type: "source"
company: "Anthropic"
year: 2025
year_note: "datePublished 2025-10-20 trong metadata trang; bản Wayback sớm nhất cùng ngày."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "Thu thập thủ công (ngoài Roadmap đọc)"
url: "https://www.anthropic.com/engineering/claude-code-sandboxing"
tags: "Coding agent, sandbox, permission prompt, approval fatigue, prompt injection, filesystem isolation, network isolation, bubblewrap, seatbelt, egress proxy, scoped credential"
concepts: ["coding-agent-trong-engineering", "bao-mat-ha-tang-va-secret"]
fulltext: true
---
# Beyond permission prompts: making Claude Code more secure and autonomous

**[[anthropic]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.anthropic.com/engineering/claude-code-sandboxing)

> Bài giới thiệu tính năng của nhà cung cấp; số liệu là theo Anthropic (2025).

## Bối cảnh
- Claude Code mặc định hỏi quyền trước mọi lệnh và lần sửa file; duyệt liên tục gây **approval fatigue**: user thôi đọc kỹ.
- Rủi ro chính là prompt injection: agent bị chiếm sửa file hệ thống, gửi SSH key ra ngoài.

## Thay đổi chính
- **Ranh giới đặt trước thay cho hỏi từng lệnh, cần cả hai lớp:** filesystem isolation và network isolation. Thiếu một trong hai thì agent bị chiếm vẫn gửi được file ra ngoài hoặc thoát sandbox.
- **Sandbox cho bash tool, không cần container:** bubblewrap (Linux) và seatbelt (macOS), áp cả lên subprocess; chỉ ghi trong thư mục làm việc; ra Internet qua unix socket tới proxy ngoài sandbox, proxy lọc domain và hỏi user khi gặp domain mới.
- **Bản cloud giữ credential ngoài sandbox:** git client dùng credential phạm vi hẹp; proxy kiểm nội dung (chỉ push vào branch đã cấu hình) rồi mới gắn token thật.

## Vì sao
- Lời hỏi quyền giảm 84%; theo Anthropic, prompt injection thành công vẫn bị cô lập. Bài không nêu chi phí hiệu năng hay số lần chặn nhầm.

## Bài học cho SWE
- Khi user phải duyệt quá nhiều hành động của agent thì thay bằng ranh giới filesystem và network ở tầng OS, vì approval fatigue làm việc duyệt mất tác dụng.
- Khi agent cần gọi dịch vụ có xác thực thì để token thật ở proxy bên ngoài và kiểm request trước khi gắn, vì code trong sandbox có thể đã bị chiếm.

## Liên quan
- [[coding-agent-trong-engineering]] · [[bao-mat-ha-tang-va-secret]]
- [[anthropic-2026-claude-code-auto-mode]] · [[monzo-2026-agent-chip]]
