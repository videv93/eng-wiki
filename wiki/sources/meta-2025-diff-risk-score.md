---
type: "source"
company: "Meta"
year: 2025
year_note: "Bài đăng 2025-08-06 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 80)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2025/08/06/developer-tools/diff-risk-score-drs-ai-risk-aware-software-development-meta/"
tags: "Diff Risk Score, SEV, Code unfreeze, Risk Awareness Platform, LLM, Code freeze, Release"
concepts: ["deploy-va-release-an-toan", "nen-tang-ml"]
fulltext: true
---
# Diff Risk Score: risk-aware software development (2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2025/08/06/developer-tools/diff-risk-score-drs-ai-risk-aware-software-development-meta/)

> Số liệu là theo Meta, năm 2025.

## Bối cảnh
- Một số team Meta từng **freeze** phần lớn codebase trong thời gian nhạy cảm (ví dụ tuần mua sắm Cyber 5) để giảm incident, đổi lại giảm mạnh năng suất.
- Meta giả định rằng một model dự đoán một thay đổi code có gây **SEV** hay không có thể cải thiện gần như mọi khâu viết và đẩy code.

## Thay đổi chính
Meta xây **Diff Risk Score (DRS)**, model dự đoán rủi ro của từng diff, rồi dùng nó cho nhiều workflow:
1. **Code unfreeze**: trong giai đoạn nhạy cảm vẫn cho land các diff rủi ro thấp thay vì chặn toàn bộ.
2. **Risk Awareness Platform (RAP)**: API phân tích rủi ro và tích hợp công cụ, cho các tính năng như chọn build và test, chọn reviewer, phân tích release risk.
3. Theo Meta có 19 use case của risk tooling. Trong một sự kiện đối tác lớn năm 2024, hơn 10.000 thay đổi code đã land mà trước đó đã bị freeze cản, với số incident rất ít.
Hướng tiếp: mở rộng sang rủi ro của config change, tự động hoá bước giảm thiểu rủi ro bằng AI agent, và giải thích điểm rủi ro bằng ngôn ngữ tự nhiên.

## Vì sao
- Freeze có lợi về độ tin cậy nhưng tốn năng suất; DRS cho cách tinh hơn: hiểu rủi ro dù chỉ ở mức thống kê cũng đủ để cho đi các thay đổi an toàn.
- Rủi ro là bài toán chung nhiều công cụ cùng dùng, nên cần một nền tảng (RAP) thay vì mỗi tính năng tự dựng model.
- Theo bài, thay đổi code gây nhiều SEV nhất nhưng config change cũng là nhóm lớn, nên mở rộng sang config.
- Cái giá: bài thừa nhận explainability của LLM vẫn là lĩnh vực nghiên cứu mở; không nêu độ chính xác của model.

## Bài học cho SWE
- Khi freeze code đánh đổi năng suất lấy độ tin cậy, thử cho phép các thay đổi rủi ro thấp (vì dự đoán rủi ro theo diff, dù không hoàn hảo, đủ để tách phần an toàn).
- Khi nhiều tính năng cần cùng một dự đoán, đóng gói thành nền tảng với API (vì tránh mỗi nơi tự dựng model rủi ro).

## Liên quan
- [[deploy-va-release-an-toan]] · [[nen-tang-ml]]
- [[meta-2025-drp-root-cause]] · [[meta-2018-predictive-test-selection]] · [[meta-2024-ai-incident-response]]
