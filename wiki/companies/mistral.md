---
type: "company"
name: "Mistral AI"
years: "2026–2026"
sources: 2
---
# Mistral AI

## Mạch tiến hoá
Công ty làm model ngôn ngữ ở châu Âu và là tác giả của Vibe, coding assistant open source; nhận định và số đo trong nguồn là "theo Mistral", trên repo thử nghiệm. Nguồn đầu tiên trong wiki (2026) dựng agent viết test RSpec cho monolith Rails chạy trong CI: một AGENTS.md ép kế hoạch tám bước, skill riêng cho từng loại file, tool chạy RuboCop và SimpleCov để agent tự sửa, LLM-as-a-judge để chấm chất lượng [[mistral-2026-agent-viet-test-rails]]. Cùng năm, khi thử tách prefill và decode, team truy một memory leak từ Python xuống tận thư viện truyền dữ liệu UCX [[mistral-2026-ro-ri-bo-nho-vllm]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 2. Tăng trưởng | Agent viết test Rails trong CI: AGENTS.md ép kế hoạch, skill theo loại file, tool chạy test và coverage là bước cuối (lần đầu chỉ khoảng 1/3 test chạy qua); 275 file, điểm judge 0,49 lên 0,74 (bài 3/2026). | [[mistral-2026-agent-viet-test-rails]] |
| 2026 | 3. Quy mô lớn | Truy memory leak ở phía decode khi thử tách prefill/decode: UCX chặn mọi `mmap`; tắt hook là hết. | [[mistral-2026-ro-ri-bo-nho-vllm]] |

## Concept liên quan
- [[coding-agent-trong-engineering]]
- [[ha-tang-llm-inference]]
- [[kiem-thu-do-tin-cay]]
- [[su-co-va-postmortem]]
