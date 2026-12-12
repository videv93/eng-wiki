---
type: "source"
company: "Anthropic"
year: 2026
year_note: "Ngày đăng 2026-04-23 (theo sheet 'Thu thập thủ công' và URL april-23-postmortem); ba thay đổi từ 4/3 đến 20/4/2026."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "Thu thập thủ công (ngoài Roadmap đọc)"
url: "https://www.anthropic.com/engineering/april-23-postmortem"
tags: "Postmortem, Claude Code, chất lượng coding agent, reasoning effort mặc định, prompt caching, clear thinking, system prompt, eval, ablation, dogfooding, gradual rollout"
concepts: ["coding-agent-trong-engineering", "su-co-va-postmortem"]
fulltext: true
---
# An update on recent Claude Code quality reports

**[[anthropic]] · 2026 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.anthropic.com/engineering/april-23-postmortem)

> Postmortem của nhà cung cấp về công cụ coding agent của chính mình; nhận định là theo Anthropic (2026).

## Bối cảnh
- Từ đầu 3/2026 user báo Claude Code kém đi. API và inference layer không bị ảnh hưởng; nguyên nhân là ba thay đổi riêng ở Claude Code, Agent SDK và Cowork. Mỗi thay đổi chạm một phần traffic theo lịch khác nhau, nên tổng thể trông như suy giảm rộng và thất thường; eval và dùng nội bộ không tái hiện được.

## Thay đổi chính
1. **4/3: effort mặc định từ `high` xuống `medium`** để bớt latency rất dài (UI như treo). Eval cho thấy kém thông minh hơn chút mà nhanh hơn nhiều. User thấy kém đi và phần lớn không đổi mặc định; quay lại ngày 7/4. Theo Anthropic là đánh đổi sai.
2. **26/3: xoá thinking cũ khi session idle quá một giờ**, vì request đằng nào cũng cache miss. Bug làm việc xoá lặp lại ở mọi lượt sau, kể cả thinking của lượt hiện tại: Claude quên lý do của chính hành động, lặp lại, chọn tool lạ; mỗi request lại cache miss nên usage limit cạn nhanh. Sửa ngày 10/4.
3. **16/4: system prompt giới hạn độ dài** (≤25 từ giữa các tool call, ≤100 từ câu trả lời cuối) cho Opus 4.7. Vài tuần test không thấy regression; ablation với bộ eval rộng hơn cho thấy giảm 3%. Quay lại ngày 20/4.

## Vì sao
- Bug thứ hai qua được review của người và máy, unit test, E2E, kiểm chứng tự động và dogfooding: hai thử nghiệm không liên quan che nó trong phần lớn session CLI, và nó chỉ xảy ra ở session cũ, nên mất hơn một tuần để xác nhận root cause.
- Back-test Code Review trên các PR gây lỗi: Opus 4.7 có đủ các repo liên quan làm context thì tìm ra bug, Opus 4.6 thì không.
- Cái giá: khoảng sáu tuần chất lượng kém; Anthropic reset usage limit cho mọi subscriber.
- Sau postmortem: nhiều nhân viên dùng đúng bản build công khai; Code Review nhận thêm repo làm context; mỗi thay đổi system prompt chạy eval rộng theo model, ablation từng dòng, gate theo model; thay đổi có thể hại chất lượng thì thêm soak period và rollout dần.

## Bài học cho SWE
- Khi một dòng prompt hay tham số mặc định có thể làm chất lượng giảm thì xử lý như thay đổi code rủi ro (eval rộng theo model, ablation, rollout dần), vì vài tuần test hẹp đã không bắt được mức giảm 3%.
- Khi đội dùng bản nội bộ khác bản user dùng thì bug chỉ có ở bản công khai sẽ lọt, vì dogfooding chỉ bảo vệ bản được dùng.

## Liên quan
- [[coding-agent-trong-engineering]] · [[su-co-va-postmortem]]
- [[anthropic-2025-postmortem-ba-su-co]] · [[anthropic-2026-claude-code-auto-mode]]
