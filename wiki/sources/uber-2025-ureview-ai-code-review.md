---
type: "source"
company: "Uber"
year: 2025
year_note: "Ngày đăng 2025-08-12 theo sheet 'Thu thập thủ công'."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "Thu thập thủ công (ngoài Roadmap đọc)"
url: "https://www.uber.com/us/en/blog/ureview/"
tags: "AI code review, prompt chaining, false positive, confidence score, comment category, semantic dedup, Phabricator, feedback loop, precision/recall, Kafka, Hive"
concepts: ["coding-agent-trong-engineering"]
fulltext: true
---
# uReview: Scalable, Trustworthy GenAI for Code Review at Uber

**[[uber]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.uber.com/us/en/blog/ureview/)

> Số liệu là theo Uber (2025).

## Bối cảnh
- Uber land khoảng 65.000 diff mỗi tuần (2025); reviewer quá tải vì lượng code sinh bởi công cụ AI tăng, ít thời gian soi bug tinh vi, lỗ hổng security hay convention.
- Theo Uber, khó nhất của AI code review là false positive, từ hai nguồn: comment sai do hallucination, và comment đúng nhưng không quan trọng ở chỗ đó. Gặp nhiều false positive thì engineer bỏ qua mọi comment.

## Thay đổi chính
- **Chia review thành bốn bước prompt chaining:** sinh comment, lọc, kiểm, dedup; mỗi bước tiến hoá riêng.
  1. Ingestion bỏ file ít tín hiệu (config, code sinh tự động, thư mục thử nghiệm) và dựng prompt kèm hàm lân cận, định nghĩa class, import.
  2. Ba assistant cắm rời sinh comment: Standard (bug, xử lý exception, logic), Best Practices (convention của Uber từ registry chung), AppSec (lỗ hổng application layer).
  3. Một prompt thứ hai chấm confidence cho từng comment; ngưỡng cắt đặt theo assistant, ngôn ngữ và category.
  4. Bộ lọc semantic similarity gộp comment trùng; classifier gắn category (`correctness:null-check`, `readability:naming`) và ẩn category có lịch sử ít giá trị.
  5. Comment đăng inline trên Phabricator; developer bấm "Useful/Not Useful"; mọi comment và metadata đi qua Kafka vào Hive.
- **Đo "đã xử lý" bằng chạy lại năm lần:** chạy uReview năm lần trên commit cuối; comment coi là đã xử lý nếu không lần nào sinh lại comment tương tự. Năm là số nhỏ nhất gần như loại hết bỏ sót do LLM ngẫu nhiên. Song song có benchmark commit gán nhãn tay để đo precision, recall, F1 trước khi deploy.
- **Chọn model bằng F1 trên benchmark:** cặp tốt nhất là Claude 4 Sonnet sinh comment + o4-mini-high chấm; cặp nhì kém 4,5 điểm.
- **Tự xây thay vì mua:** Uber dùng Phabricator, mà phần lớn công cụ ngoài gắn với GitHub; công cụ ngoài nhiều false positive và không gọi được hệ thống nội bộ; chi phí AI tự chạy thấp hơn một bậc so với giá công cụ ngoài.

## Vì sao
- Precision hơn số lượng: cắt theo confidence, bỏ cả category ít giá trị và gộp trùng giữ được niềm tin. Developer chấm thấp nit readability, logging, tối ưu nhỏ và style; chấm cao bug correctness, thiếu xử lý lỗi, vi phạm best practice kèm link tài liệu.
- Kết quả: phủ hơn 90% diff, median 4 phút mỗi commit trong CI, trên cả sáu monorepo; trên 75% comment được đánh giá hữu ích, 65% được xử lý trong cùng changeset (comment của người: 51%). Theo ước tính của Uber, tiết kiệm khoảng 1.500 giờ mỗi tuần (giả định 10 phút mỗi commit cho reviewer thứ hai).
- Giới hạn: uReview chỉ thấy code, không thấy PR cũ, feature flag, schema hay tài liệu, nên bắt được bug lộ ra từ code chứ không đánh giá được thiết kế.
- Rollout từng đội, từng assistant, kèm dashboard precision-recall và số false positive user báo; sửa được A/B test và ship trong một ngày.

## Bài học cho SWE
- Khi đưa LLM vào review thì dựng pipeline sinh, chấm, lọc, gộp thay vì một prompt, và tối ưu precision trước, vì theo Uber một prompt đơn với model mạnh vẫn ra comment bịa và trùng làm engineer bỏ qua công cụ.
- Khi một best practice cần hiểu ngữ nghĩa (biến int đang biểu diễn thời gian) thì giao cho LLM; luật cú pháp đơn giản thì giữ ở linter vì rẻ và chắc hơn.
- Khi review AI có cả ở IDE thì vẫn chạy ở CI, vì không kiểm soát được developer làm gì ở máy mình.

## Liên quan
- [[coding-agent-trong-engineering]]
- [[doordash-2026-tin-ai-code-reviewer]] (đo AI reviewer bằng benchmark thay vì acceptance)
- [[uber-2026-software-factory]]
