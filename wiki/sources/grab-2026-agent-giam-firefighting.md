---
type: "source"
company: "Grab"
year: 2026
year_note: "Ngày đăng 2026-03-19 theo sheet 'Thu thập thủ công'."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "Thu thập thủ công (ngoài Roadmap đọc)"
url: "https://engineering.grab.com/from-firefighting-to-building"
tags: "Multi-agent, LangGraph, data warehouse support, Slack bot, enhancement agent, code search agent, on-call agent, guardrail SQL, PII, human in the loop, context pruning, unreviewed label"
concepts: ["coding-agent-trong-engineering", "xu-ly-su-co-va-on-call", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# From firefighting to building: How AI agents restored our team's core productivity

**[[grab]] · 2026 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.grab.com/from-firefighting-to-building)

> Số liệu là theo Grab (2026).

## Bối cảnh
- Đội Analytics Data Warehouse (ADW) phục vụ hơn 1.000 user mỗi tháng trên hơn 15.000 bảng, chiếm khoảng 50% query của data lake. Khoảng 40% thời gian của đội (khoảng 2 ngày mỗi tuần) dành cho "câu hỏi nhanh": định nghĩa dữ liệu, truy nguồn, kiểm chất lượng, yêu cầu sửa nhỏ.
- Mỗi câu hỏi khác nhau nhưng cách giải giống nhau: tra catalog, lần lineage, chạy SQL, đọc log.

## Thay đổi chính
- **Tách "não" (LLM) khỏi "tay" (agent và tool chuyên biệt):** FastAPI + LangGraph, Redis cho session, PostgreSQL làm bộ nhớ lâu dài; agent gọi Hubble (catalog), Genchi (data quality), Lighthouse (trạng thái pipeline), GitLab, Trino/Hive/Delta Lake, Slack, Confluence.
- **Hai đường đi từ Slack:**
  1. Yêu cầu sửa (thêm cột, đổi logic) đi tới Enhancement Agent: lấy schema, lineage, code; kiểm cột nguồn có thật và chưa có ở bảng đích; sinh code và DDL, mở MR; engineer duyệt MR; agent chạy trên môi trường test qua Airflow; engineer so kết quả với test case rồi merge.
  2. Câu hỏi điều tra đi tới Classifier: trích bảng, script; chặn yêu cầu PII hoặc ngoài phạm vi; lên thứ tự gọi agent.
  3. Data Agent chạy query có guardrail; Code Search Agent lần biến đổi của cột qua code; On-call Agent tìm incident trên Slack, kiểm pipeline và metric chất lượng.
  4. Summarizer gộp, xử lý chỗ mâu thuẫn; câu trả lời đăng ngay lên Slack với nhãn "chưa review".
- **Bốn lớp an toàn:** Classifier chặn input; mọi SQL được kiểm cột PII, lệnh DDL/DML (agent vốn không có quyền DELETE, DROP...), query thiếu partition filter, bảng và cột có tồn tại; timeout cứng cho query; Enhancement Agent không commit thẳng vào main, mọi thay đổi qua MR, người duyệt và chạy staging trước.
- **Kiểm soát context:** đếm token bằng tiktoken, tóm tắt tin nhắn cũ khi vượt hạn mức; model nhỏ trích đoạn code liên quan thay vì đưa cả file; orchestrator dọn context giữa hai agent. Bộ hơn 30 tool kiểu API chung bị rút gọn mô tả và cắt output.

## Vì sao
- Grab chọn nhiều agent chuyên biệt thay vì một agent lớn vì dễ debug, sửa từng phần và chính xác hơn; cái giá là chạy tuần tự nên chậm thêm vài phút, chấp nhận được khi thay cho điều tra tay hàng giờ.
- Ban đầu câu trả lời chờ engineer duyệt mới đăng, thành bottleneck lúc cao điểm; chuyển sang đăng ngay kèm nhãn "chưa review", engineer vẫn duyệt sau với năm hành động (approve, reject, refine, chuyển lại cho agent, annotate).
- Annotation được lấy ngẫu nhiên làm test case offline, theo dõi tỉ lệ reject để phát hiện regression, và chỉ ra agent hay loại câu hỏi nào kém.
- Kết quả theo Grab: phản hồi đầu tiên từ hàng giờ xuống vài phút, thời gian giải quyết giảm một bậc, backlog support gần như hết, lấy lại vài FTE. Bài không nêu tỉ lệ câu trả lời sai hay số câu hỏi mỗi tháng.

## Bài học cho SWE
- Khi đội dành nhiều thời gian trả lời câu hỏi cùng một quy trình điều tra thì giao cho các agent chuyên biệt theo từng bước (dữ liệu, code, on-call), vì theo Grab chúng dễ debug và sửa riêng hơn một agent chung.
- Khi bắt người duyệt trước làm câu trả lời chậm thì đăng ngay với nhãn "chưa review" và duyệt sau, vì người dùng có câu trả lời ngay mà feedback loop vẫn giữ.
- Khi agent được query database thì kiểm từng câu SQL (PII, DDL/DML, partition filter, timeout) dù quyền đã bị giới hạn, vì đó là lớp chặn thứ hai.

## Liên quan
- [[coding-agent-trong-engineering]] · [[xu-ly-su-co-va-on-call]] · [[pipeline-du-lieu-va-analytics]]
- [[grab-2026-r8-debug-bang-ai]] · [[meta-2026-agent-capacity-efficiency]]
