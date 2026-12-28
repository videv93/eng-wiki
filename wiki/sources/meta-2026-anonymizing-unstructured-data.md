---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-12-16 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 82, bài mới sau khi dựng queue)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "5. Bảo mật & quyền riêng tư"
url: "https://engineering.fb.com/2026/12/16/security/a-framework-for-anonymizing-unstructured-data/"
tags: "Anonymization, PII, NER, PriNER, RIDR, Motivated intruder, Synthetic data, LLM judge"
concepts: ["ma-hoa-dau-cuoi-va-quyen-rieng-tu", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Framework anonymize dữ liệu unstructured trước khi train model (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2026/12/16/security/a-framework-for-anonymizing-unstructured-data/)

> Theo Meta, 2026. Ngưỡng và giả định của mô hình tấn công là lựa chọn của Meta; phần mô tả tập trung vào text.

## Bối cảnh
Meta train model bằng nội dung như post trong Facebook Groups, vốn chứa thông tin cá nhân. Kỹ thuật anonymization chuẩn được làm cho bảng có schema; với text tự do, thứ làm lộ danh tính đa dạng và phụ thuộc context, nên không thể đạt chính xác 100% và phải đo phần còn sót.

## Thay đổi chính
Sáu bước:
1. Pipeline bỏ metadata có cấu trúc nối nội dung với account.
2. PriNER (GLiNER fine-tune trên backbone mmBERT, 31 loại identifier, 63 ngôn ngữ) gắn nhãn span, có thể kèm regex và model LLM.
3. LLM đánh giá rủi ro: tổ hợp thu hẹp được còn dưới 100 người thì phải xử lý; thông tin vốn công khai được giữ.
4. Span rủi ro cao được thay bằng dữ liệu synthetic nhất quán, rồi xoá mapping.
5. LLM judge, hiệu chỉnh theo golden dataset do người gắn nhãn, chấm mẫu để ước lượng RIDR (residual identifiability risk).
6. Data compliance platform chỉ nhận dữ liệu đạt ngưỡng; lineage check và permission chặn việc nối lại với bản gốc.

## Vì sao
Thay tốt hơn xoá: dữ liệu giữ vẻ thật, và PII bị sót sẽ lẫn giữa dữ liệu giả. RIDR mô phỏng một intruder có LLM mạnh và toàn bộ dataset, nhưng kiên nhẫn có hạn vì mỗi lần kiểm một danh tính đều tốn tiền, kể cả khi đó là đồ giả. Ngưỡng là RIDR ≤1%; với giả định trong bài, tỉ lệ record chứa identifier càng cao thì recall cần càng cao (khoảng 92,5% ở 10%, 98,4% ở 50%).

## Cái giá
Đẩy detection tới hoàn hảo dễ thay quá tay và làm dữ liệu kém hữu ích; anonymization đầy đủ tốn compute cao và làm chất lượng train giảm thấy được hơn so với chỉ bỏ direct identifier. Meta vì vậy chọn kỹ thuật theo độ nhạy của dữ liệu, nhạy nhất thì chỉ dùng synthetic data.

## Bài học cho SWE
- Khi detector không thể hoàn hảo thì đặt cổng bằng một phép đo độc lập trên output (vì recall của từng bước không nói được rủi ro còn lại).
- Khi bản gốc vẫn còn trong hệ thống thì siết permission và chặn join (vì dữ liệu đã đổi vẫn có thể bị tra ngược).

## Liên quan
- [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]] · [[pipeline-du-lieu-va-analytics]]
- [[meta-2025-data-understanding-pai]] · [[meta-2026-privacy-aware-infrastructure-in-the-ai-native-era-an-asset-c]]
