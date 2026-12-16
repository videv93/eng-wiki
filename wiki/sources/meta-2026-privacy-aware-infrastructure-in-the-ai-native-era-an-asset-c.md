---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-06-25 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 81, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "5. Bảo mật & quyền riêng tư"
url: "https://engineering.fb.com/2026/06/25/security/privacy-aware-infrastructure-in-the-ai-native-era-an-asset-classification-case-study/"
tags: "Asset classification, Privacy Aware Infrastructure, LLM, Evidence brief, Decision funnel, Distillation, Calibration"
concepts: ["ma-hoa-dau-cuoi-va-quyen-rieng-tu", "nen-tang-ml"]
fulltext: true
---
# Asset classification cho privacy: LLM cho trường hợp mơ hồ, rule cho đường chính (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2026/06/25/security/privacy-aware-infrastructure-in-the-ai-native-era-an-asset-classification-case-study/)

> Theo Meta, 2026. Tỉ lệ 85/15 và hệ số 400 lần là của Meta, trong triển khai production của họ.

## Bối cảnh
Các privacy control (retention, access, allowed purpose, downstream sharing, anonymization) cần biết một asset là gì. Asset có thể là cột, field lồng trong payload, log key, ML feature hay embedding. Ví dụ: field `age` có thể là tuổi người (cần bảo vệ chặt) hoặc TTL của cache; không tra code và lineage thì classifier chặn nhầm cả pipeline. Bài nêu bốn khó khăn: tín hiệu nhiễu, ngữ cảnh nằm ở nhiều hệ thống, yêu cầu đổi liên tục, và kết quả classify nuôi thẳng enforcement nên false positive gây hạn chế thừa còn false negative để hở bảo vệ. Căng thẳng chính: classify phải suy luận trong mơ hồ, còn enforcement cần quyết định giải thích và tái lập được.

## Thay đổi chính
Pattern gồm bốn mảnh:
1. Contract nhỏ và ổn định: vào là asset id kèm context; ra là category, confidence, decision trace, rule khớp (nếu có) và version của context, rule, prompt. Mỗi classifier chỉ trả lời một câu hỏi hẹp.
2. Context mesh: code reference, ownership, semantic annotation, lineage, kết quả scanner; rút thành "evidence brief" gồm tín hiệu ủng hộ, tín hiệu mâu thuẫn và provenance. Field đã mã hoá sẵn đáp án bị mask để model không suy luận vòng tròn; field bị mask cũng bị chặn khỏi distillation, còn rule dùng field rủi ro cao phải qua review.
3. Decision funnel: rule deterministic có version xử lý phần lớn traffic (khoảng 85%, trong cỡ mili giây một chữ số); LLM chỉ là fallback cho khoảng 15% mới hoặc mơ hồ, chậm cỡ giây và tốn khoảng 400 lần compute, nên có ngân sách riêng. Cả hai đường trả cùng schema.
4. Distillation: pattern ổn định và đã validate được chuyển thành rule có version và review, nên vai trò LLM trong production nhỏ dần.

## Vì sao
Theo bài, phần lớn lỗi classify đến từ thiếu evidence, không phải prompt; nhiều giờ tối ưu prompt trên field thô cho cải thiện nhỏ, trong khi evidence brief cải thiện lớn hơn nhiều. Confidence thô là tự đánh giá của model nên được hiệu chỉnh (calibration) với label đã được người review. Evaluation tách khỏi optimization bằng reference set đã đóng băng và có review: một lần tối ưu chấm theo label cũ của chính model trông như tiến bộ, nhưng đánh giá lại trên reference set thì lộ drift. Coverage cũng không đồng nghĩa đúng: promote một rule rộng tăng coverage nhưng làm recall của một class nhạy cảm giảm trong shadow mode; vì theo dõi cả hai nên bắt được.

## Cái giá
Tách evaluation khỏi optimization và thêm bước review làm chậm lặp, và bài chủ ý chấp nhận ma sát đó. Bộ điều khiển tuning có các chế độ Observing, Maintaining, Conserving, Pausing, Diagnosing; oscillation detector dừng sớm vòng tối ưu chỉ đảo giữa hai prompt, tiết kiệm hàng nghìn lượt classify.

## Bài học cho SWE
- Khi dùng LLM để classify phục vụ enforcement thì để rule có version xử lý đường chính và LLM chỉ lo ca mới hoặc mơ hồ (vì quyết định cần nhanh, giải thích và tái lập được).
- Khi LLM sinh label thì giữ reference set có người review tách khỏi output của model (vì chấm điểm theo chính output cũ thì đo drift chứ không đo tiến bộ).

## Liên quan
- [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]] · [[nen-tang-ml]]
- [[meta-2024-privacy-aware-infrastructure]] · [[meta-2025-scaling-privacy-infrastructure-for-genai-product-innovation]]
