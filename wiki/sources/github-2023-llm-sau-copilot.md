---
type: "source"
company: "GitHub"
year: 2023
year_note: "Ngày 17/5/2023 theo URL bài; bài kể lại giai đoạn 2020–2023."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/"
tags: "GitHub Copilot, Codex, GPT-3, prompt crafting, context từ tab lân cận, file path trong prompt, fine-tuning, acceptance rate"
concepts: ["coding-agent-trong-engineering"]
fulltext: true
---
# Inside GitHub: Working with the LLMs behind GitHub Copilot

**[[github]] · 2023 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/)

> Bài phỏng vấn nội bộ, kể theo lời các engineer của GitHub; không có số đo cụ thể.

## Bối cảnh
- Trước 6/2020 GitHub nhiều lần bàn code generation tổng quát và đều kết luận model chưa đủ sức. GPT-3 (6/2020) đổi điều đó: trên bộ bài toán tự chứa do GitHub Next tự gom, model ban đầu giải khoảng một nửa, về sau hơn 90%.
- Prototype đầu là chatbot hỏi đáp code; nhóm bỏ nó khi thử đặt model vào IDE và thấy dạng gợi ý tương tác dùng được trong hầu hết tình huống.

## Thay đổi chính
- **Đổi model theo bản OpenAI giao:** lần lượt model chỉ Python, model JavaScript, model đa ngôn ngữ (bản JavaScript có lỗi mà bản đa ngôn ngữ không có), rồi Codex 2021 train trên code công khai.
- **Một nhóm Model Improvements** chịu trách nhiệm chất lượng, đo bằng "completion": gợi ý được chấp nhận và còn giữ trong code. Hai đòn bẩy là prompt crafting và fine-tuning.
- **Prompt là một "pseudo-document" dựng từ context trong IDE:**
  1. Đầu tiên thêm dòng ghi tên ngôn ngữ, vì ở đầu file mới model hay gợi ý nhầm sang ngôn ngữ phổ biến (dự án C# mà gợi ý Python).
  2. Khoảng một tháng sau đổi sang ghi **file path**: đuôi file cho biết ngôn ngữ, tên file (`connectiondatabase.py`) gợi ý cả chủ đề, nên model gợi ý được boilerplate.
  3. Sau vài tháng thêm component quét các **tab đang mở** tìm đoạn giống quanh con trỏ và đưa vào prompt; theo GitHub đây là lần tăng lớn về acceptance rate và ký tự được giữ.
- **Fine-tuning** Codex trên codebase của user để gợi ý sát hơn.

## Vì sao
- Theo GitHub, LLM về bản chất là model hoàn thành tài liệu, nên cách nâng chất lượng là đưa vào prompt đúng thứ developer tự đi tìm (tab khác, tên file) thay cho họ.
- Khó nhất là hiểu vì sao user chấp nhận hay từ chối một gợi ý: không debug được theo cách engineering thường, chỉ thử đặt câu hỏi khác cho model.
- Bài không nêu số đo cho từng thay đổi prompt, chi phí hay latency.

## Bài học cho SWE
- Khi chất lượng của LLM phụ thuộc context mà context window có hạn thì chọn context theo cách developer tự làm (file path, file đang mở), vì theo GitHub đó là thay đổi đem lại nhiều nhất.

## Liên quan
- [[coding-agent-trong-engineering]]
- [[google-2022-ml-code-completion]] (completion kết hợp semantic engine)
