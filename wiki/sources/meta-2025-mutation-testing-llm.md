---
type: "source"
company: "Meta"
year: 2025
year_note: "Bài đăng 2025-09-30 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 80)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2025/09/30/security/llms-are-the-key-to-mutation-testing-and-better-compliance/"
tags: "Mutation testing, ACH, LLM, Test generation, Compliance, Privacy, Mutant"
concepts: ["kiem-thu-do-tin-cay"]
fulltext: true
---
# LLM cho mutation testing: Automated Compliance Hardening (2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2025/09/30/security/llms-are-the-key-to-mutation-testing-and-better-compliance/)

> Số liệu là theo Meta, năm 2025.

## Bối cảnh
- Compliance truyền thống dựa vào quy trình thủ công dễ sai và khó scale, trong khi AI làm công nghệ đổi nhanh và phức tạp hơn.
- Mutation testing (cố ý thêm lỗi vào code để xem test có phát hiện không) mạnh hơn statement hay branch coverage vì bắt được assertion yếu, nhưng theo bài trải qua hơn năm thập niên nghiên cứu mà vẫn khó triển khai, với năm rào cản lớn.

## Thay đổi chính
Meta dùng **Automated Compliance Hardening (ACH)**, công cụ sinh test theo mutation có LLM dẫn dắt:
1. Kỹ sư mô tả bằng văn bản thường loại lỗi cần phòng (mô tả có thể chưa đầy đủ hay tự mâu thuẫn).
2. LLM sinh **mutant** liên quan đến vùng quan tâm (ví dụ lỗi privacy) thay cho toán tử mutation chung.
3. ACH sinh unit test và chứng minh test bắt được mutant đó, để ngăn lỗi cùng loại quay lại.
Meta trình bày kết quả tại FSE 2025 và EuroSTAR 2025 và nêu cách LLM giải các rào cản của mutation testing.

## Vì sao
- Mutation testing truyền thống tạo quá nhiều mutant nên tốn tài nguyên và khó scale lên codebase công nghiệp.
- Mutant sinh từ toán tử cú pháp chung (đảo điều kiện boolean, đổi toán tử số học) thiếu ngữ cảnh và miền, nên không giống lỗi thật mà developer có thể gây ra.
- Nhắm vào một loại lỗi cụ thể bằng mô tả văn bản giúp mutant liên quan và giảm số lượng.
- Mutation testing không đứng riêng được vì cần test có sẵn, nhưng nó giúp phát hiện assertion yếu và thúc đẩy viết test thật sự kiểm tra hành vi.
- Cái giá: bài trình bày hướng nghiên cứu; không nêu tỉ lệ mutant hữu ích, chi phí LLM hay số bug đã bắt được.

## Bài học cho SWE
- Khi muốn dùng mutation testing ở codebase lớn, sinh mutant theo mô tả loại lỗi mục tiêu thay cho toán tử chung (vì tập trung vào lỗi thật giảm số mutant và tăng độ liên quan).
- Khi coverage cao mà vẫn lọt bug, thêm mutation để kiểm tra assertion (vì chạy qua dòng code chưa chứng minh test kiểm tra hành vi).

## Liên quan
- [[kiem-thu-do-tin-cay]]
- [[meta-2021-autonomous-testing]] · [[meta-2018-predictive-test-selection]]
