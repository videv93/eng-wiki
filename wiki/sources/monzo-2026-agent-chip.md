---
type: "source"
company: "Monzo"
year: 2026
year_note: "Ngày đăng 2026-08-13 theo sheet 'Thu thập thủ công'; quyết định tự xây cuối 2025."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "Thu thập thủ công (ngoài Roadmap đọc)"
url: "https://monzo.com/blog/building-agent-chip"
tags: "In-house coding agent, sandbox container, MCP gateway, egress proxy, workflow abstraction, Slack/Linear/GitHub trigger, incident responder, non-engineer PR, model swap"
concepts: ["coding-agent-trong-engineering", "nen-tang-noi-bo-cho-service", "xu-ly-su-co-va-on-call"]
fulltext: true
---
# Building Agent Chip: Monzo's in-house agentic tool

**[[monzo]] · 2026 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://monzo.com/blog/building-agent-chip)

> Số liệu là theo Monzo (2026).

## Bối cảnh
- Gần như mọi engineer của Monzo đã dùng coding agent. Là ngân hàng, Monzo cần biết chính xác agent thấy gì, làm được gì, và sửa công cụ trong vài phút; cuối 2025 họ quyết định tự xây harness, MVP mất khoảng ba tuần.

## Thay đổi chính
- **Hai nền móng:** MCP gateway truy cập tập trung tới tri thức nội bộ, và hạ tầng chạy agent trong container sandbox với tập tool hẹp, dùng lại observability sẵn có.
- **Agent bundle tách xa các service vận hành ngân hàng:** quyền chọn theo task, image Docker theo môi trường, chỉ một proxy HTTP để ra ngoài nên secret được tách. Tự giữ harness nên đổi được model khi nhà cung cấp outage.
- **Tách platform khỏi product:**
  1. `remote-code-agent-trigger` nhận sự kiện (Slack, Linear, webhook).
  2. Consumer ánh xạ sự kiện vào một workflow.
  3. Workflow khai báo throughput (batch hay ASAP), định dạng và cách xử lý câu trả lời; nhờ đó đo use case và chi phí theo đội mà service lõi không phình.
- **Các job một lượt:** điều tra alert khi bị page, làm PR từ Slack, trả lời câu hỏi giữa các đội, review code, và incident responder theo dõi incident để tìm root cause và viết bản sửa.

## Vì sao
- Agent viết khoảng 10% PR được merge, hơn 1.800 task mỗi ngày (2026). Theo Monzo, chế độ incident nhiều lần bắt được sai sót của engineer đang xử lý.
- Người ngoài engineering mô tả sửa nhỏ bằng lời và nhận PR; engineer vẫn review, nên bottleneck chuyển từ "tìm engineer rảnh" sang "tìm reviewer". Bài không nêu cách đo chất lượng PR của agent.

## Bài học cho SWE
- Khi chạy coding agent cạnh dữ liệu nhạy cảm thì cho nó sandbox, quyền theo task và một proxy duy nhất ra ngoài, vì theo Monzo đó là cách tách secret.
- Khi nhiều đội muốn gắn agent vào việc của mình thì đưa ra một lớp workflow chuẩn, vì nó đo được chi phí và use case mà không làm phình service lõi.

## Liên quan
- [[coding-agent-trong-engineering]] · [[nen-tang-noi-bo-cho-service]] · [[xu-ly-su-co-va-on-call]]
- [[coinbase-2026-mux-concurrency]] · [[grab-2026-agent-giam-firefighting]]
