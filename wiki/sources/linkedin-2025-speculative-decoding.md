---
type: "source"
company: "LinkedIn"
year: 2025
year_note: "Ngày đăng trong metadata: 6/11/2025."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.linkedin.com/blog/engineering/ai/accelerating-llm-inference-with-speculative-decoding-lessons-from-linkedins-hiring-assistant"
tags: "Speculative decoding, N-gram, vLLM, Latency"
concepts: ["ha-tang-llm-inference"]
fulltext: true
---
# Đoán trước token bằng chính prompt: throughput gần gấp 4 mà không cần model phụ (LinkedIn, 2025)

**[[linkedin]] · 2025 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.linkedin.com/blog/engineering/ai/accelerating-llm-inference-with-speculative-decoding-lessons-from-linkedins-hiring-assistant)

> Số liệu là theo LinkedIn, 2025.

## Bối cảnh
Hiring Assistant đọc hàng nghìn token gồm mô tả công việc và hồ sơ, rồi sinh hơn 1.000 token phân tích có cấu trúc. Bước sinh chậm vì mỗi token cần một lượt chạy model.

## Cơ chế
1. Hệ tìm trong văn bản đã có một đoạn khớp với vài token vừa sinh, rồi lấy phần nối tiếp làm bản nháp.
2. Model chính kiểm tra cả bản nháp trong một lượt. Kiểm nhiều token song song tốn gần bằng sinh một token.
3. Token đúng được giữ, từ chỗ sai trở đi thì bỏ và sinh tiếp bình thường.

Bước chấp nhận dùng xác suất của model chính, nên phân phối output không đổi.

## Vì sao chọn n-gram
Lựa chọn kia là một model nháp nhỏ. Nó hợp hơn với văn bản ít lặp, nhưng phải vận hành hai model. Output của Hiring Assistant theo khuôn cố định và trích lại nhiều từ hồ sơ, nên tra n-gram đã đoán trúng nhiều.

## Ba tham số
- `num_speculative_tokens`: đoán dài thì lợi nhiều khi trúng, phí tính toán khi trật.
- `prompt_lookup_max`: để rộng, vì tra cứu rất rẻ.
- `prompt_lookup_min`: cao thì chỉ đoán khi khớp chắc, ít phí hơn.

## Kết quả
Throughput gần gấp 4 ở cùng QPS và SLA, P90 đầu cuối giảm trung bình 66%, chất lượng không đổi theo bộ đánh giá nội bộ. Bài không nêu tỉ lệ chấp nhận token hay giá trị tham số đã dùng.

## Bài học cho SWE
- Khi output lặp lại nhiều từ input thì thử n-gram trước model nháp (vì không thêm model nào phải vận hành).
- Khi văn bản tự do, ít khuôn mẫu thì đừng trông chờ mức tăng này (vì ít đoạn khớp để đoán).

## Liên quan
- [[ha-tang-llm-inference]]
- [[linkedin-2025-vllm-serving]] (stack bên dưới)
