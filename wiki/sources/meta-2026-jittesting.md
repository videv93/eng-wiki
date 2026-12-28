---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-10-29 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 82, bài mới sau khi dựng queue)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2026/10/29/security/catching-bugs-before-they-land-jittestings-human-on-the-loop-approach-at-full-scale/"
tags: "JiTTest, LLM test generation, Mutation, LLM-as-Judge, Human-on-the-loop, Diff"
concepts: ["kiem-thu-do-tin-cay", "deploy-va-release-an-toan"]
fulltext: true
---
# Catching JiTTests: sinh test ngay trên diff để bắt bug trước khi land (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2026/10/29/security/catching-bugs-before-they-land-jittestings-human-on-the-loop-approach-at-full-scale/)

> Theo Meta, 2026. Số đo đến nửa đầu 2026.

## Bối cảnh
Code đổi nhanh hơn test truyền thống theo kịp. AI code review đọc diff như người; JiTTest thì sinh test chạy được, cố ý làm lộ khác biệt hành vi do diff gây ra.

## Thay đổi chính
1. Chạy đêm bằng capacity rảnh, chỉ trên diff được model chấm là rủi ro.
2. Hai workflow sinh test: coi cả diff là mutant; hoặc LLM đoán ý định, nêu rủi ro, dựng mutant rồi viết test giết chúng.
3. Test fail trên diff là "weak catch".
4. Nhóm nhiều LLM làm judge và rule-based checker (RubFake) xếp hạng để lọc false positive.
5. Chỉ catch hạng cao mới tới kỹ sư, người chỉ cần xác nhận thay đổi hành vi có chủ ý không.

## Vì sao
Judge LLM giàu ngữ nghĩa nhưng không deterministic; rule cho phán quyết kiểm chứng được, nên dùng cả hai. 589 kỹ sư (64% số được liên hệ) đã tương tác, true positive 60%; nửa đầu 2026 bắt 74 SEV privacy ngay ở diff, giảm 20% số SEV privacy.

## Cái giá
Tốn nhiều bước compute hơn review bằng LLM; 40% phần kỹ sư nhận vẫn không phải bug.

## Bài học cho SWE
- Khi test sinh tự động hay fail giả thì xếp hạng trước khi làm phiền người (vì sự chú ý của kỹ sư là giới hạn).

## Liên quan
- [[kiem-thu-do-tin-cay]] · [[deploy-va-release-an-toan]]
- [[meta-2025-mutation-testing-llm]] · [[meta-2025-diff-risk-score]]
