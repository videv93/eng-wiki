---
type: "source"
company: "Google"
year: 2022
year_note: "Bài đăng 26/7/2022 (ngày trên trang); bản cập nhật 6/9/2022 bỏ một nhận định về context switch vì không xác nhận được bằng thống kê."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://ai.googleblog.com/2022/07/ml-enhanced-code-completion-improves.html"
tags: "Code completion, Transformer, semantic engine, re-ranking, monorepo, latency budget, acceptance rate, coding iteration time, developer productivity"
concepts: ["coding-agent-trong-engineering"]
fulltext: true
---
# ML-Enhanced Code Completion Improves Developer Productivity

**[[google]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://ai.googleblog.com/2022/07/ml-enhanced-code-completion-improves.html)

> Số liệu là theo Google (2022), đo trên developer nội bộ.

## Bối cảnh
- Completion trong IDE của Google vốn do semantic engine (SE) theo luật đảm nhận: thấy cả repo nhưng thường chỉ gợi ý một token. LLM gợi ý được cả dòng nhưng chỉ thấy code quanh con trỏ, nên hay gợi ý code trông đúng mà không compile; theo nghiên cứu UX nội bộ, lỗi này làm user mất dần niềm tin.

## Thay đổi chính
- **Một model cho tám ngôn ngữ:** Transformer encoder-decoder khoảng 0,5 tỷ tham số trên TPU, input khoảng 1.000–2.000 token quanh con trỏ, train trên monorepo bằng cách che phần còn lại của dòng.
- **ML và SE chạy song song, SE làm trọng tài:**
  1. IDE gửi request đồng thời tới model và SE.
  2. Backend so token đầu của gợi ý ML với gợi ý của SE, đẩy ba gợi ý ML có trong danh sách SE lên đầu.
  3. SE kiểm ngữ nghĩa gợi ý dài (reference tồn tại, số tham số, kiểu gán) trên AST đã cache, trong budget dưới 100 ms end-to-end.
- **SE đặt cạnh TPU;** ML phục vụ nhanh hơn (median khoảng 40 ms) nên không thêm latency.

## Vì sao
- Với Go, khoảng 8% gợi ý có lỗi compile, kiểm ngữ nghĩa lọc 80% số đó; acceptance rate tăng 1,9 lần sau sáu tuần, so với 1,3 lần ở ngôn ngữ chưa có kiểm (Google đoán là nhờ niềm tin).
- Re-rank làm 28% completion được chấp nhận có thứ hạng cao hơn, 0,4% tệ hơn.
- Trên hơn 10.000 developer, ba tháng, có nhóm đối chứng: coding iteration time giảm 6% (độ tin cậy 90%); acceptance 25% cho một dòng, 34% cho nhiều dòng; ML viết khoảng 3% code mới. Bài không nêu chi phí phục vụ.

## Bài học cho SWE
- Khi gợi ý của LLM có thể sai mà trông đúng thì cho công cụ deterministic (compiler, language server) chặn trước khi user thấy, vì theo Google gợi ý không compile làm mất niềm tin.
- Khi đo AI cho developer thì dùng thí nghiệm có đối chứng trên chỉ số công việc (iteration time), không chỉ acceptance rate.

## Liên quan
- [[coding-agent-trong-engineering]]
- [[github-2023-llm-sau-copilot]] · [[meta-2019-neural-code-search]]
