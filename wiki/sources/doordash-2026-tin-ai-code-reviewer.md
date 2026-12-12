---
type: "source"
company: "DoorDash"
year: 2026
year_note: "Trang không có ngày; năm theo sheet 'Tất cả bài' (2026). Toàn văn lấy từ Wayback 2026."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "Thu thập thủ công (ngoài Roadmap đọc)"
url: "https://careersatdoordash.com/blog/how-we-learned-to-trust-our-ai-code-reviewer-at-doordash/"
tags: "AI code review, benchmark, DashBench, replay PR, scout/reviewer, precision/recall theo severity, LLM judge, adjudication, acceptance rate, cost per PR"
concepts: ["coding-agent-trong-engineering"]
fulltext: true
---
# How we learned to trust our AI code reviewer at DoorDash

**[[doordash]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://careersatdoordash.com/blog/how-we-learned-to-trust-our-ai-code-reviewer-at-doordash/)

> Số liệu là theo DoorDash (2026), trên 105 case của DashBench. Weighted metric đánh trọng số theo severity: critical 4, high 2, medium 1, low 0,5.

## Bối cảnh
- DoorDash đã có một agent review PR trong production, chia hai tầng: **lead scout** đọc thay đổi và đánh dấu chỗ đáng ngờ, **deep reviewer** điều tra các manh mối mạnh nhất và bỏ claim không đứng vững; thiết kế model-agnostic, ưu tiên precision hơn recall.
- Cách đo phổ biến là acceptance (author có làm theo comment không). Theo DoorDash, acceptance chỉ điền hai ô của confusion matrix (TP, FP) và giả định người luôn đúng; nó không ghi được bug bị bỏ sót (FN) hay code sạch mà im lặng là đúng (TN). Author còn chấp nhận hay từ chối vì lý do quy trình: gấp, quyền sở hữu, sửa quá lớn.

## Thay đổi chính
- **DashBench: replay PR lịch sử với mọi thứ khác giữ cố định:**
  1. Từ khoảng 1.000 PR ứng viên, chọn case gồm PR có finding thật, PR lành gần như không có finding (đo sự kiềm chế), và PR sau đó bị revert hoặc hotfix (đo bắt regression trước merge).
  2. Author của PR gán nhãn finding ứng viên; nhãn người, finding gốc và một **LLM judge** được so với nhau; chỗ ba nguồn lệch thì người xem lại bằng chứng, và case đã phân xử thành dữ liệu calibration cho judge.
  3. Mỗi cấu hình chạy trên cùng tập case đóng băng, cùng context, prompt, output contract (severity, bằng chứng, vị trí file) và pipeline chấm; cost, latency, timeout, retry được ghi lại chứ không coi là hằng số.
- **Đổi riêng từng biến:** model scout, model reviewer, chính sách context, tool, ngân sách runtime; so cả với reviewer một lượt (không scout).

## Vì sao
- Scout mua được coverage, cái giá thấy rõ: reviewer production (Claude Sonnet 4.6 scout + Claude Opus 4.8 reviewer) ra 504 finding thật, weighted recall 53,6%, 3,91 USD và 725 s mỗi PR; reviewer một lượt GPT 5.5 ra 164 finding, 30,7%, 0,75 USD và 170 s. Weighted precision gần nhau (87,0% với 84,1%).
- Không cấu hình nào thắng mọi trục: Kimi K2.6 scout + Claude Fable 5 reviewer dẫn recall (65,2%) và F1 (75,3%); Composer 2.5 scout + GPT 5.5 medium dẫn precision (92,2%) nhưng recall 18,0%.
- Tách theo severity đổi bảng xếp hạng: cấu hình gần nhau tổng thể lại bỏ sót loại lỗi rất khác (critical: 80,0% với 37,5% giữa cấu hình tốt nhất và baseline GPT 5.5).
- LLM không deterministic nên một lần chạy đánh giá thấp coverage thật; phải chạy nhiều lần rồi gộp, và judge cũng cần calibration, tập audit và rubric ổn định.

## Bài học cho SWE
- Khi đánh giá một AI reviewer thì đừng dùng acceptance làm nhãn; dựng benchmark replay có cả PR lành và PR từng bị revert, vì acceptance không thấy bug bị bỏ sót và nhãn người cũng sai đủ nhiều để làm lệch điểm.
- Khi chọn cấu hình agent thì báo cáo nhiều trục (precision, recall theo severity, cost, latency) thay vì một điểm, vì theo DoorDash các trục này di chuyển độc lập.

## Liên quan
- [[coding-agent-trong-engineering]]
- [[uber-2025-ureview-ai-code-review]] (AI reviewer đo bằng usefulness và comment được xử lý)
- [[doordash-2026-don-feature-flag-bang-agent]] · [[anthropic-2026-nhieu-ha-tang-trong-eval-agent]]
