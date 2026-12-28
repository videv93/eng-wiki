---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-11-18 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 82, bài mới sau khi dựng queue)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2026/11/18/ml-applications/design-once-deploy-at-scale-template-driven-ml-ecosystem/"
tags: "SMT, Templates, Multi-model optimization, Fragmentation, AutoML, Ads ranking"
concepts: ["nen-tang-ml"]
fulltext: true
---
# Standard Model Templates: thiết kế một lần, deploy cho nhiều model (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2026/11/18/ml-applications/design-once-deploy-at-scale-template-driven-ml-ecosystem/)

> Theo Meta, 2026. Con số tổng hợp trong khoảng hai năm.

## Bối cảnh
Nút chặn chuyển từ nghĩ ra kỹ thuật sang đưa nó tới mọi model. Mỗi model một kiến trúc, feature, serving riêng: chi phí ship cao, nhiều corner case, khó đoán tác động, và automation chỉ với tới một phần.

## Thay đổi chính
Gom model tương tự quanh một số ít template làm từ component dùng chung (feature selection, interaction, parallelism, training, serving). Ý tưởng được thử trên template và model đại diện, chấm cả gain trung bình lẫn tỉ lệ regression, kiểm trên model held-out rồi mới vào version template kế tiếp.

## Vì sao
Thay vì thêm một lớp automation lên đống phức tạp, Meta giảm chính sự phức tạp. Kết quả: thời gian kỹ sư mỗi model giảm 92%, hơn 5.000 tổ hợp kỹ thuật–model, offline quality tăng trung bình 0,63% ở capacity không đổi, online lift cộng dồn 0,86%. Template cũng cho agent không gian tìm có giới hạn và sàn chất lượng.

## Cái giá
Template phải đủ opinionated để bỏ đa dạng thừa mà vẫn chừa linh hoạt cần thiết; cố chứa mọi ngoại lệ lịch sử thì sẽ quay lại fragmentation.

## Bài học cho SWE
- Khi chi phí tăng tuyến tính theo số biến thể thì chuẩn hoá bề mặt trước khi tự động hoá (vì automation mạnh hơn trên hệ có cấu trúc).
- Khi ship thay đổi cho cả fleet thì chấm tỉ lệ regression cạnh gain trung bình (vì gain lớn mà hay regression thì không lan được).

## Liên quan
- [[nen-tang-ml]]
- [[meta-2026-ai-agents-ads-ranking]] · [[meta-2025-instagram-1000-models]]
