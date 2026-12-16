---
type: "source"
company: "Zalando"
year: 2025
year_note: "Ngày đăng 2025-02-20 theo sheet 'Thu thập thủ công'; công cụ dựng 9/2024."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "Thu thập thủ công (ngoài Roadmap đọc)"
url: "https://engineering.zalando.com/posts/2025/02/llm-migration-ui-component-libraries.html"
tags: "Code migration, UI component library, design system, LLM, GPT-4o, interface + mapping + examples, prompt caching, temperature 0, regression test cho prompt, codemod"
concepts: ["coding-agent-trong-engineering", "quan-ly-fleet-va-migrate-code", "kien-truc-frontend"]
fulltext: true
---
# LLM powered migration of UI component libraries

**[[zalando]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.zalando.com/posts/2025/02/llm-migration-ui-component-libraries.html)

> Số liệu là theo Zalando (2025); kết quả phản ánh GPT-4o ở thời điểm 9/2024.

## Bối cảnh
- Partner Tech của Zalando có hai thư viện UI component nội bộ cho các app phía đối tác: trải nghiệm không thống nhất, thiết kế và phát triển trùng lặp, onboarding lâu. Họ quyết định chuyển 15 app B2B sang một thư viện; hai thư viện khác nhau nhiều nên việc này tốn công.
- Lựa chọn so sánh là codemod (jscodeshift) và LLM.

## Thay đổi chính
- **Năm vòng thử ở hackathon nội bộ, trên vài component từ Button tới Select:**
  1. Đưa source code hai thư viện cho LLM: kết quả không ổn định, Zalando cho là vì một lượt phải làm quá nhiều bước trung gian.
  2. Tách hai bước: LLM sinh interface, rồi migrate theo interface: vẫn sót thuộc tính vì interface thiếu thông tin có trong code.
  3. Thêm hướng dẫn ánh xạ từng thuộc tính: độ chính xác trung bình, nhưng ánh xạ tự sinh sai (size "medium" cũ thực ra tương đương "large" mới về hình ảnh).
  4. Người kiểm và sửa ánh xạ: tốt cho component đơn giản, chưa đủ cho component cần tái cấu trúc.
  5. Thêm ví dụ trước/sau độ khó tăng dần (LLM sinh, người kiểm): chính xác cao cho mọi component.
- **Công cụ Python trên thư viện `llm`, GPT-4o:**
  - Prompt mỗi nhóm component gồm interface, ánh xạ, ví dụ; system prompt quy định vai trò, style, định dạng output trong tag `<updatedContent>`.
  - File vượt 4K token output bị cắt thì gửi "continue" trong cùng conversation.
  - Temperature 0 cho output lặp lại được.
  - Gom component theo nhóm (form, core...), giữ context 40–50K token mỗi nhóm vì prompt càng lớn càng kém chính xác.
  - Phần tĩnh (ví dụ, ánh xạ) đặt đầu prompt, nội dung file ở cuối để tận dụng prompt caching.
  - Ví dụ do LLM sinh dùng làm regression test cho prompt, vì sửa nhỏ hướng dẫn có thể đổi lớn kết quả.

## Vì sao
- Độ chính xác hơn 90% (cao hơn với component đơn giản và trung bình); chi phí ước tính dưới 40 USD mỗi repo (khoảng 10 nhóm, 45K token prompt mỗi nhóm, khoảng 30 file mỗi nhóm). LLM xử lý được trường hợp biên như alias (`const Header = Typography.Headline`), điều codemod phải viết tay từng ca.
- Cái giá và giới hạn: 30–200 s mỗi file; đôi khi lệch hướng dẫn, bịa thuộc tính không tồn tại, hoặc ra kết quả khác khi chạy lại. LLM không thấy giao diện: lưới 24 cột sang 12 cột đúng cú pháp nhưng có thể vỡ layout, nên vẫn cần review và kiểm tra hình ảnh. Khác biệt triết lý thiết kế, test suite không thống nhất, tính năng thiếu ở thư viện đích vẫn phải làm tay.

## Bài học cho SWE
- Khi migrate giữa hai thư viện bằng LLM thì đưa interface, bảng ánh xạ đã được người kiểm và ví dụ trước/sau, vì code không chứa ý đồ thiết kế (cùng tên "medium" nhưng khác kích thước thật).
- Khi prompt là "code" của migration thì giữ một bộ ví dụ làm regression test, vì Zalando thấy sửa nhỏ hướng dẫn đổi lớn kết quả.

## Liên quan
- [[coding-agent-trong-engineering]] · [[quan-ly-fleet-va-migrate-code]] · [[kien-truc-frontend]]
- [[slack-2024-ai-migrate-jenkins-sang-gha]] · [[allegro-2026-agent-migrate-koin-hilt]] (cùng cách: ví dụ trước/sau cho từng cấu trúc)
