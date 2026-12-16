---
type: "source"
company: "Mistral AI"
year: 2026
year_note: "Ngày đăng 2026-03-11 theo sheet 'Thu thập thủ công'."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "Thu thập thủ công (ngoài Roadmap đọc)"
url: "https://mistral.ai/news/rails-testing-on-autopilot-building-an-agent-that-writes-what-developers-wont/"
tags: "Test generation, coding agent, Rails, RSpec, AGENTS.md, skill theo loại file, custom tool, RuboCop, SimpleCov, LLM-as-a-judge, self-review"
concepts: ["coding-agent-trong-engineering", "kiem-thu-do-tin-cay"]
fulltext: true
---
# Rails testing on autopilot: Building an agent that writes what developers won't

**[[mistral]] · 2026 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://mistral.ai/news/rails-testing-on-autopilot-building-an-agent-that-writes-what-developers-wont/)

> Bài của nhà cung cấp, dựng trên Vibe (coding assistant open source của Mistral); số liệu là theo Mistral (2026), trên một repo thử nghiệm.

## Bối cảnh
- Trong monolith Rails lớn, tính năng mới được ưu tiên hơn test, nên phần code không có test lớn dần.
- Ruby không có bước compile, nên cách duy nhất để biết test RSpec đúng cú pháp là chạy nó. RSpec dựa nhiều vào context dùng chung (factory, fixture, schema); sửa factory bất cẩn làm hỏng test ở chỗ khác.

## Thay đổi chính
- **Agent chạy trong CI/CD, không người can thiệp, nhiều instance song song trên các file khác nhau.** Giữ system prompt mặc định của Vibe, chỉnh ba đòn bẩy:
  1. `AGENTS.md` ở gốc repo (tự nối vào system prompt) chứa một kế hoạch tám bước kèm tiêu chí thành công: đọc source, đọc tài liệu, kiểm spec có sẵn, chọn đúng một skill theo vị trí file, tìm pattern và factory sẵn có, viết test, chạy RuboCop, chạy SimpleCov. Thêm luật cấm matcher mơ hồ (`be_present`, `be_truthy`), chỉ dùng `eq(giá trị)`.
  2. Cuối `AGENTS.md` là bước **tự review bắt buộc**: đọc lại source và đếm xem đã test mọi public method chưa, thiếu thì quay lại. Lý do: agent hay ra spec trông đủ nhưng lặng lẽ bỏ vài method.
  3. Một skill riêng cho mỗi loại file (model, serializer, controller, mailer, helper, Ruby thuần), vì hướng dẫn đúng cho model là sai cho controller.
  4. Hai custom tool: RuboCop (vi phạm style thì agent sửa) và SimpleCov chạy cùng RSpec, trả test nào fail kèm lỗi và dòng nào chưa được chạy tới.
- **Đo chất lượng bằng LLM-as-a-judge có rubric chấm điểm 0–1** (giá trị chính xác, đường lỗi, biên, không test private method, không mock quá mức); phần "Scoring Rules" giữ điểm ổn định giữa các lần chạy.

## Vì sao
- Chạy test là quyết định có tác động lớn nhất: lần đầu chỉ khoảng một phần ba test do agent viết chạy qua; agent tự sửa hết sau vài vòng. Judge thì chấm một test thiếu dấu `)` trung bình 0,75, nên nếu chỉ có judge thì test không chạy vẫn được điểm cao.
- Một `AGENTS.md` ép kế hoạch đã đưa điểm judge từ 0,68 lên 0,74.
- Thử trên repo 275 file (một nửa chưa có test): 100% test qua, line coverage 100%, 0 vi phạm RuboCop sau tự sửa; điểm judge của file đã có test từ 0,49 lên 0,74. Model dễ nhất (0,81), controller khó nhất (0,67) vì xử lý HTTP nhiều chỗ sai.
- Cái giá: điểm judge không deterministic kể cả temperature 0; Mistral chấp nhận vì chấm hàng chục tới hàng trăm test một lúc nên điểm gộp ổn định.

## Bài học cho SWE
- Khi agent viết test thì cho nó một tool chạy test và trả lỗi kèm coverage làm bước cuối, vì judge bằng LLM không phát hiện được test không chạy.
- Khi agent hay bỏ sót mà vẫn báo xong thì thêm bước tự review có đếm cụ thể (số public method), vì Mistral thấy spec trông đủ vẫn thiếu method.

## Liên quan
- [[coding-agent-trong-engineering]] · [[kiem-thu-do-tin-cay]]
- [[doordash-2026-don-feature-flag-bang-agent]] (cổng build, test, coverage trước khi mở PR) · [[mercari-2025-agent-trong-web-monorepo]] (một `AGENTS.md` chung)
