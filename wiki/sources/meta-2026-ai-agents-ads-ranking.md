---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-11-18 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 82, bài mới sau khi dựng queue)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2026/11/18/ml-applications/ai-agents-to-scale-ml-innovations-across-ads-ranking-models/"
tags: "Technique propagation, AI agents, Templates, Hyperparameter search, Guardrails, A/B testing"
concepts: ["nen-tang-ml", "coding-agent-trong-engineering"]
fulltext: true
---
# Agent lan truyền kỹ thuật ML qua fleet model ads ranking (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2026/11/18/ml-applications/ai-agents-to-scale-ml-innovations-across-ads-ranking-models/)

> Theo Meta, 2026. Số đo là ước tính hoặc trên các tổ hợp được chọn.

## Bối cảnh
Kỹ thuật đã chứng minh trên một model hiếm khi copy thẳng sang model khác, lại mau cũ. Số tổ hợp kỹ thuật × model tăng nhanh, bị chặn bởi thời gian kỹ sư và compute. Template chuẩn lo phần deterministic; phần phải phán đoán vẫn cần người.

## Thay đổi chính
1. Discovery: agent giữ danh sách kỹ thuật đã chứng minh và xếp hạng cặp kỹ thuật–model.
2. Generalization: sửa ở template, hoặc với model doanh thu cao thì học theo kỹ sư trên vài model rồi áp cho phần còn lại.
3. Adoption: agent chạy training nhiều ngày, tự chẩn lỗi, xếp ưu tiên và thu lại capacity của run kém.
Kiểm: offline metric không làm xấu guardrail cost, rồi A/B test; đo thêm precision/recall của discovery và số lần người phải can thiệp.

## Vì sao
Agent dùng kiến thức chung từ hàng triệu run trước nên thu hẹp không gian hyperparameter sớm. Meta ước tính agent làm hơn 60% propagation từ 3/2026, năng suất gấp 3, training compute giảm trung vị 4 lần trên một số tổ hợp. Ở discovery, recall quan trọng hơn: model bị bỏ sót không có cơ hội thứ hai.

## Cái giá
Model doanh thu cao nhất vẫn cần kỹ sư làm tay; tối ưu toàn cục thứ tự job còn đang đầu tư.

## Bài học cho SWE
- Khi agent làm việc nhiều ngày qua nhiều stage thì đặt metric cho từng stage (vì đánh giá cuối đến quá muộn để lái).
- Khi compute có hạn thì cho phép dừng sớm run kém (vì GPU nên đến việc giá trị nhất).

## Liên quan
- [[nen-tang-ml]] · [[coding-agent-trong-engineering]]
- [[meta-2026-template-driven-ml]] · [[meta-2026-kernelevolve]]
