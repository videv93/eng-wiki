---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-06-24 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 67)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2024/06/24/data-infrastructure/leveraging-ai-for-efficient-incident-response/"
tags: "Root cause analysis, LLM ranking, Llama 2, Fine-tuning, Monorepo, Incident investigation, Retrieval"
concepts: ["xu-ly-su-co-va-on-call", "observability-va-monitoring"]
fulltext: true
---
# Leveraging AI for efficient incident response (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2024/06/24/data-infrastructure/leveraging-ai-for-efficient-incident-response/)

> Số liệu là theo Meta, năm 2024 (backtest trên web monorepo).

## Bối cảnh
- Với monorepo, mỗi investigation phải lục hàng nghìn change của nhiều team, và responder phải tự dựng context. Mục tiêu: đề xuất code change có thể là root cause ngay khi investigation được tạo.

## Thay đổi chính
1. **Retriever dùng heuristic** (ownership của code và thư mục, runtime code graph của system bị ảnh hưởng) thu hẹp hàng nghìn change xuống vài trăm, gần như không mất accuracy.
2. **Ranker dùng Llama** xếp hạng kiểu bầu chọn: mỗi prompt tối đa 20 change, model chọn top 5, gộp rồi lặp tới khi còn 5.
3. **Model** là Llama 2 7B: continued pre-training trên wiki và code nội bộ, rồi SFT với khoảng 5.000 ví dụ RCA (2–20 change kèm root cause đã biết, chỉ dùng thông tin có lúc mở investigation), thêm ví dụ trả list xếp theo logprobs.
- Kết quả: 42% investigation có root cause trong top 5.

## Vì sao
- Context window có giới hạn, nên chia nhóm 20 và bầu nhiều vòng để model so được nhiều change. Fine-tune trên investigation cũ là đòn bẩy lớn nhất.
- Cái giá theo bài: AI có thể gợi ý sai root cause và dẫn sai engineer; Meta cho responder tự tái hiện kết quả và bỏ câu trả lời confidence thấp, hy sinh độ phủ để lấy precision.

## Bài học cho SWE
- Khi dùng LLM tìm root cause trong rất nhiều change, thu hẹp trước bằng heuristic rẻ (ownership, code graph), vì tập ứng viên phải vừa context window.
- Khi gợi ý của AI có thể dẫn responder sai hướng, chỉ hiện kết quả có confidence đủ cao và cho người dùng kiểm lại được, vì gợi ý sai dẫn engineer đi lạc.

## Liên quan
- [[xu-ly-su-co-va-on-call]] · [[observability-va-monitoring]]
- [[meta-2025-drp-root-cause]] · [[meta-2020-health-compass-incident-tracker]]
