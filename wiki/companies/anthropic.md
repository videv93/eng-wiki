---
type: "company"
name: "Anthropic"
years: "2025–2026"
sources: 7
---
# Anthropic

## Mạch tiến hoá
Nguồn đầu tiên của Anthropic trong wiki là một postmortem về hạ tầng phục vụ model: tháng 8–9/2025, ba lỗi hạ tầng độc lập (định tuyến sai pool context, cấu hình sai trên TPU, lỗi compiler XLA bị một workaround cũ che) cùng làm giảm chất lượng câu trả lời; một thay đổi load balancing thường lệ khuếch đại lỗi định tuyến từ 0,8% lên 16% request. Theo Anthropic, phát hiện chậm vì eval không bắt được và triệu chứng khác nhau theo nền tảng [[anthropic-2025-postmortem-ba-su-co]]. Bài 2026 kể việc tách hạ tầng chạy agent dài hạn: từ một container chứa tất cả (pet) sang log phiên bền đứng ngoài, harness stateless và sandbox cấp khi cần [[anthropic-2026-managed-agents]]. Tính năng Research (2025) chạy nhiều agent song song; phần vận hành gồm tiếp tục từ chỗ dừng khi lỗi và rainbow deploy cho tiến trình sống lâu [[anthropic-2025-multi-agent-research]]. Tháng 3/2026 họ mô tả auto mode của Claude Code: một classifier xét từng hành động của agent theo ý định người dùng, thay cho người duyệt từng lệnh [[anthropic-2026-claude-code-auto-mode]]. Tháng 2/2026 họ đo rằng riêng cách ép tài nguyên container đã làm điểm benchmark agent lệch tới 6 điểm [[anthropic-2026-nhieu-ha-tang-trong-eval-agent]]. Về chính coding agent của mình: năm 2025 Anthropic thay duyệt từng lệnh bằng sandbox [[anthropic-2025-sandbox-cho-claude-code]]; tháng 4/2026 một postmortem cho thấy thay đổi prompt và tham số mặc định cần được kiểm như code [[anthropic-2026-postmortem-chat-luong-claude-code]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2025 | 3. Quy mô lớn | Postmortem ba lỗi hạ tầng (8–9/2025): routing sticky sai pool, cấu hình TPU, lỗi XLA approximate top-k; thêm eval chất lượng liên tục trên production. | [[anthropic-2025-postmortem-ba-su-co]] |
| 2025 | 3. Quy mô lớn | Research multi-agent: orchestrator-worker, subagent song song, tiếp tục sau lỗi, tracing production, rainbow deploy. | [[anthropic-2025-multi-agent-research]] |
| 2025 | 3. Quy mô lớn | Sandbox cho Claude Code: filesystem và network isolation ở tầng OS thay cho duyệt từng lệnh, proxy ngoài sandbox giữ credential; lời hỏi quyền giảm 84% (bài 10/2025). | [[anthropic-2025-sandbox-cho-claude-code]] |
| 2026 | 3. Quy mô lớn | Managed Agents: tách session log, harness, sandbox khỏi một container; container và harness thành cattle, TTFT p50 −60%, p95 −90%. | [[anthropic-2026-managed-agents]] |
| 2026 | 3. Quy mô lớn | (Nhà cung cấp) Claude Code auto mode: classifier hai giai đoạn thay người duyệt lệnh; chặn nhầm 0,4%, bỏ lọt 17% (bài 3/2026). | [[anthropic-2026-claude-code-auto-mode]] |
| 2026 | 3. Quy mô lớn | (Nhà cung cấp) Nhiễu hạ tầng trong eval agent: request = limit gây OOM; không giới hạn tài nguyên làm điểm tăng 6 điểm (bài 2/2026). | [[anthropic-2026-nhieu-ha-tang-trong-eval-agent]] |
| 2026 | 3. Quy mô lớn | Postmortem chất lượng Claude Code: ba thay đổi riêng (effort mặc định, bug xoá thinking mọi lượt, một dòng system prompt giảm 3% eval) trông như suy giảm rộng; thêm eval theo model, ablation, rollout dần (bài 4/2026). | [[anthropic-2026-postmortem-chat-luong-claude-code]] |

## Concept liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[coding-agent-trong-engineering]]
- [[deploy-va-release-an-toan]]
- [[ha-tang-llm-inference]]
- [[kiem-thu-do-tin-cay]]
- [[monolith-va-microservices]]
- [[observability-va-monitoring]]
- [[su-co-va-postmortem]]
- [[tach-compute-va-storage]]
- [[tracing-phan-tan]]
- [[xac-thuc-va-phan-quyen]]
