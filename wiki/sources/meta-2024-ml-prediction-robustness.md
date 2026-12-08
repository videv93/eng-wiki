---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-07-10 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 67)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2024/07/10/data-infrastructure/machine-learning-ml-prediction-robustness-meta/"
tags: "Prediction robustness, Ads ranking, Snapshot Validator, Feature monitoring, Label drift, Calibration, Hawkeye, ML interpretability"
concepts: ["nen-tang-ml", "observability-va-monitoring"]
fulltext: true
---
# Meta’s approach to machine learning prediction robustness (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2024/07/10/data-infrastructure/machine-learning-ml-prediction-robustness-meta/)

> Số liệu là theo Meta, năm 2024.

## Bối cảnh
- Model recommendation của ads phục vụ hàng triệu lượt đề xuất mỗi giây. Với service thường, lỗi lộ ra qua latency hay availability; một recommender vẫn "available" nhưng dự đoán sai ổn định thì thực chất là không reliable, và metric service không bắt được.
- Model và feature được refresh liên tục, kết quả vốn có tính ngẫu nhiên, regression nhỏ khó tách khỏi biến động traffic tự nhiên nhưng cộng dồn theo thời gian, và nguyên nhân có thể nằm vài hop upstream trong chuỗi system ML.

## Thay đổi chính
Meta dựng framework ba phần (guardrail ngăn chặn từ ngoài vào, hiểu nguyên nhân, robustness nội tại) áp cho năm loại artifact:
- **Model:** Snapshot Validator đánh giá từng snapshot mới trên holdout dataset theo real time và quyết định snapshot đó có được nhận traffic production không. Kèm theo là pruning module ít dùng, quantization tốt hơn, chống overfitting.
- **Feature:** monitoring phát hiện anomaly về coverage, phân phối, freshness, nhất quán training–inference; phát hiện xong thì tự chặn feature bất thường khỏi production. Một system real time đo mối liên hệ giữa chất lượng feature và chất lượng dự đoán.
- **Training data:** system riêng phát hiện label drift và tự chặn model học trên dữ liệu bị ảnh hưởng.
- **Calibration:** alert precision cao và mitigation tự động, vì calibration là training real time trên dữ liệu chưa join, nhạy với lệch phân phối traffic hơn.
- **Interpretability:** Hawkeye phủ hơn 80% artifact ML của ads; model graph tracing dùng activation và neuron importance để giải thích vì sao model hỏng.

## Vì sao
- Một thay đổi nhỏ ở feature, training data hay hyperparameter có thể khuếch đại thành tác động lớn và khó đoán ở kết quả cuối, nên phải có guardrail end-to-end thay vì chỉ khoanh từng artifact.
- Chặn ở cổng (validate snapshot trước khi nhận traffic, chặn feature lỗi) giữ được nhịp refresh real time mà không để lỗi tới user.
- Kết quả: Snapshot Validator giảm 74% snapshot hỏng trong hai năm, bảo vệ hơn 90% model ranking ads mà không làm chậm refresh; interpretability giảm 50% thời gian tìm root cause.
- Bài không nêu cái giá (compute hay latency) của các lớp kiểm tra này.

## Bài học cho SWE
- Khi system ML vẫn trả lời nhưng có thể trả lời sai, đo chất lượng dự đoán như một metric reliability, vì latency và availability không thấy loại lỗi này.
- Khi model refresh liên tục, đặt cổng validate tự động trên mỗi snapshot trước khi nhận traffic, vì kiểm tay không theo kịp nhịp refresh.

## Liên quan
- [[nen-tang-ml]] · [[observability-va-monitoring]]
- [[meta-2024-ai-incident-response]] · [[meta-2023-instagram-explore]]
