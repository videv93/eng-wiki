---
type: "source"
company: "Meta"
year: 2023
year_note: "Bài đăng 2023-12-19 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 78)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2023/12/19/data-infrastructure/hawkeye-ai-debugging-meta/"
tags: "HawkEye, ML debugging, Prediction robustness, Feature lineage, Model snapshot, On-call, Observability"
concepts: ["nen-tang-ml", "observability-va-monitoring", "xu-ly-su-co-va-on-call"]
fulltext: true
---
# AI debugging at Meta with HawkEye (2023)

**[[meta]] · 2023 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2023/12/19/data-infrastructure/hawkeye-ai-debugging-meta/)

> Số liệu là theo Meta, năm 2023. Bài chỉ nêu cải thiện định tính (nhiều bậc độ lớn, không có con số tuyệt đối).

## Bối cảnh
- Chất lượng dự đoán chịu ảnh hưởng của phân bố dữ liệu train, input lúc inference, hyperparameter và cấu hình hệ thống. Trước HawkEye, xử lý incident trong workflow production của feature và model cần kiến thức chuyên biệt về quy trình và telemetry, và phối hợp nhiều tổ chức.
- Chương trình Prediction Robustness xây **HawkEye**, bộ công cụ monitoring, observability và debuggability cho workflow ML end-to-end, phục vụ model ranking và recommendation của nhiều product.

## Thay đổi chính
HawkEye mã hoá quy trình debug thành một decision tree, gồm lớp instrument liên tục và lớp phân tích cho từng nút. Alert thường xuất phát từ metric product bị xấu hoặc anomaly ở model hay feature (validation fail, gradient/loss nổ, prediction bất thường, feature distribution đổi).
1. **Cô lập product → model snapshot:** tìm model có prediction xấu tương quan với anomaly ở mọi experiment, đối chiếu với timeline rollout snapshot để ra vài snapshot nghi ngờ. Rollback về snapshot cũ giảm nhẹ ngay nhưng model cũ cũng làm prediction xấu dần theo thời gian, nên vẫn phải tìm nguyên nhân.
2. **Cô lập prediction → feature:** model dùng hàng nghìn feature ở request rate cao; HawkEye lấy mẫu input và prediction, tính tương quan giữa phân bố feature gộp theo thời gian và phân bố prediction (real-time), và chạy feature ablation để tính thay đổi feature importance (tín hiệu mạnh hơn nhưng chậm hơn); trả ra danh sách feature xếp hạng.
3. **Cô lập nguyên nhân thượng nguồn của feature:** theo dõi lineage của data và pipeline, thống kê phụ thuộc thượng nguồn, rồi đi ngược graph lineage kèm độ tin cậy; làm được cả khi không có anomaly ở model.
4. **Chẩn đoán snapshot:** so weight và bias với snapshot trước; khi publish snapshot thì chạy inference trên feature gần nhất, thu activation, nếu có NaN hay giá trị cực đoan thì đi ngược và xuôi trên model graph để gắn với feature đầu vào.
5. **Chẩn đoán dữ liệu train:** từ snapshot lần tới pipeline train, xem thống kê theo partition và learning curve để thấy data drift giữa label train và serving.

## Vì sao
- Mục tiêu là giúp on-call không cần chuyên môn sâu đi hết cây quyết định nhanh. Bài nêu thời gian debug incident production giảm cỡ bậc độ lớn sau hai năm và thời gian từ triage tới feature giảm nhiều bậc độ lớn, không kèm số cụ thể.
- Cái giá: feature ablation chậm vì phải phủ toàn bộ không gian phân bố feature, nên dùng tương quan trước để có tín hiệu real-time. Bài không phân tích chi phí lưu mẫu và lineage.

## Bài học cho SWE
- Khi on-call model ML phải debug chéo nhiều đội, mã hoá thành decision tree theo lớp (product, model, feature, upstream, training data) (vì mỗi lớp có tín hiệu riêng và người ít kinh nghiệm theo được).
- Khi cần kết luận nhanh về feature gây lỗi, dùng tương quan real-time trước rồi mới ablation (vì ablation mạnh hơn nhưng chậm).

## Liên quan
- [[nen-tang-ml]] · [[observability-va-monitoring]] · [[xu-ly-su-co-va-on-call]]
- [[meta-2024-ml-prediction-robustness]] · [[meta-2024-ai-incident-response]]
