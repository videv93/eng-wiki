---
type: "source"
company: "Meta"
year: 2025
year_note: "Ngày đăng 2025-11-10 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 67)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2025/11/10/ml-applications/metas-generative-ads-model-gem-the-central-brain-accelerating-ads-recommendation-ai-innovation/"
tags: "GEM, Foundation model, Ads ranking, RecSys, Knowledge distillation, Student Adapter, Parameter sharing, HSDP, Embedding table, FP8, NCCLX, PyTorch 2.0"
concepts: ["nen-tang-ml", "chi-phi-ha-tang"]
fulltext: true
---
# Meta’s Generative Ads Model (GEM): The Central Brain Accelerating Ads Recommendation AI Innovation (2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2025/11/10/ml-applications/metas-generative-ads-model-gem-the-central-brain-accelerating-ads-recommendation-ai-innovation/)

> Số liệu là theo Meta, năm 2025.

## Bối cảnh
- Mỗi ngày có hàng tỉ tương tác user–ad nhưng signal có ý nghĩa (click, conversion) rất thưa; dữ liệu đến từ nhiều nguồn (mục tiêu advertiser, định dạng creative, hành vi trên nhiều surface). Hàng trăm vertical model (VM) phục vụ trực tiếp, mỗi cái nhạy latency.
- Meta chọn dựng một foundation model cỡ LLM (GEM), train trên hàng nghìn GPU, rồi chuyển kiến thức của nó xuống các VM.

## Thay đổi chính
- **Kiến trúc**: tách feature dạng chuỗi (lịch sử hoạt động) và không dạng chuỗi (thuộc tính user và ad), mỗi nhóm có attention riêng nhưng vẫn học chéo. Nhóm không dạng chuỗi dùng Wukong mở rộng (factorization machine xếp chồng, scale theo chiều sâu và chiều rộng). Chuỗi dài tới hàng nghìn event đi qua offline feature infra với storage cost thấp; InterFormer xen kẽ lớp học chuỗi và lớp tương tác chéo thay vì nén chuỗi thành vector.
- **Chuyển kiến thức xuống VM**: transfer trực tiếp cho VM lớn cùng không gian dữ liệu, hoặc qua foundation model theo domain rồi mới tới VM. Kỹ thuật gồm distillation với Student Adapter (lớp nhẹ chỉnh output của teacher theo ground truth mới nhất), representation learning và parameter sharing.
- **Training stack**: HSDP cho phần dense; embedding table thưa dùng cả data parallelism lẫn model parallelism. Thêm kernel GPU cho chuỗi độ dài thay đổi, compile graph bằng PyTorch 2.0, FP8 cho activation, collective qua NCCLX không chiếm SM. Thời gian khởi động job giảm 5 lần, compile PyTorch 2.0 nhanh 7 lần nhờ cache. Model nhẹ cho hơn nửa số experiment.

## Vì sao
- Nén chuỗi thành vector có nguy cơ mất signal; giữ nguyên chuỗi cho phép tăng số layer mà không mất hành vi.
- VM bị giám sát bằng signal cũ (FM train và đánh giá chậm) và lệch mục tiêu theo surface; Student Adapter chỉnh lại theo dữ liệu mới. Parameter sharing cho VM nhỏ dùng biểu diễn của FM mà không trả toàn bộ chi phí compute.
- Collective không dùng SM tránh tranh chấp giữa communication và compute.
- Kết quả: kiến trúc hiệu quả gấp 4 lần model ranking trước với cùng dữ liệu và compute; transfer hiệu quả gấp 2 lần distillation chuẩn; effective training FLOPS tăng 23 lần với 16 lần GPU, MFU tăng 1,43 lần. Conversion tăng 5% trên Instagram và 3% trên Facebook Feed trong Q2.
- Cái giá theo bài: khác LLM, FM phải train online liên tục để luôn mới, nên Meta phải chia sẻ traffic giữa training và sinh kiến thức sau training để giảm compute.

## Bài học cho SWE
- Khi nhiều model phục vụ cần cùng một hiểu biết nhưng phải giữ latency thấp, train một model lớn làm teacher rồi chuyển kiến thức xuống, vì model phục vụ nhỏ không gánh nổi chi phí của model lớn.
- Khi teacher cập nhật chậm hơn dữ liệu, chỉnh output của teacher bằng ground truth mới trước khi distill, vì student học từ signal cũ sẽ lệch dần.

## Liên quan
- [[nen-tang-ml]] · [[chi-phi-ha-tang]]
- [[meta-2024-ml-prediction-robustness]] · [[meta-2024-llm-training-at-scale]] · [[meta-2025-instagram-1000-models]]
