---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-03-31 (trong URL); launch trên Instagram Q4 2025. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 67)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2026/03/31/ml-applications/meta-adaptive-ranking-model-bending-the-inference-scaling-curve-to-serve-llm-scale-models-for-ads/"
tags: "Adaptive Ranking Model, Ads ranking, Inference, Request-oriented computation, Wukong Turbo, FP8, Kernel fusion, Embedding table, Multi-GPU sharding, MFU"
concepts: ["ha-tang-llm-inference", "nen-tang-ml", "chi-phi-ha-tang"]
fulltext: true
---
# Meta Adaptive Ranking Model: Bending the Inference Scaling Curve to Serve LLM-Scale Models for Ads (2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2026/03/31/ml-applications/meta-adaptive-ranking-model-bending-the-inference-scaling-curve-to-serve-llm-scale-models-for-ads/)

> Số liệu là theo Meta, năm 2026.

## Bối cảnh
- Meta muốn đưa model ranking ads lên độ phức tạp cỡ LLM, nhưng quảng cáo phải chọn xong dưới một giây (chatbot thì tính bằng giây), và thêm phần cứng thô thì không có ROI.
- Model cũ xử lý từng cặp user–ad độc lập, nên phần tính cho user bị lặp lại với mỗi ad ứng viên.

## Thay đổi chính
- **Route theo request**: thay vì một model cho mọi request, system chọn model phù hợp với context và ý định của từng người.
- **Tính theo request**: signal của user và chuỗi hành vi dài chỉ tính một lần mỗi request, rồi chia cho mọi ad ứng viên ngay trong GPU kernel (in-kernel broadcast). Log hành vi lưu ở một key-value store tập trung và join với dữ liệu training khi cần, thay vì nhân bản.
- **Wukong Turbo**: bỏ các term bias gây bất ổn số học; chuyển tham số nhỏ từ FSDP sang DDP để bớt tải network và memory; tỉa thành phần thừa trong linear layer.
- **Preprocessing feature** chuyển từ CPU client sang GPU host remote, Top-K từ O(N log N) xuống O(N).
- **Co-design với phần cứng**: FP8 chỉ áp cho layer chịu được mất precision (chọn bằng micro-benchmark); gộp operator dùng chung input và gom hàng nghìn op nhỏ thành kernel lớn (grouped GEMM).
- **Serving**: chọn kích thước hash của embedding theo độ thưa của feature, bỏ embedding không dùng, cho nhiều feature dùng chung table; embedding cỡ terabyte được shard qua nhiều GPU. Load model dưới 10 phút nhờ tải nhiều luồng và cache remote; autoscale theo utilization của SM.

## Vì sao
- Tính phần user một lần thay vì theo từng ad biến chi phí scale từ tuyến tính thành dưới tuyến tính và giảm áp lực memory bandwidth.
- Preprocessing trên CPU client gây memory pressure và để GPU chờ dữ liệu.
- Table quá lớn thì overfit, quá nhỏ thì va chạm hash; chỉnh theo độ thưa giải quyết được trong ngân sách memory.
- Kết quả: độ phức tạp khoảng 10 GFLOPs mỗi token như LLM hàng đầu nhưng latency khoảng 100 ms, MFU 35% trên nhiều loại phần cứng, O(1T) tham số; trên Instagram từ Q4 2025, conversion tăng 3% và CTR tăng 5% với nhóm user mục tiêu.
- Cái giá theo bài: áp FP8 đồng loạt làm mất sắc thái cần cho ranking, nên phải chọn từng layer.

## Bài học cho SWE
- Khi một request chấm điểm nhiều ứng viên, tính phần chung của request một lần rồi chia cho mọi ứng viên, vì tính lại theo từng ứng viên làm chi phí tăng tuyến tính.
- Khi hạ precision để tăng throughput, đo từng layer và chỉ hạ ở layer chịu được, vì hạ đồng loạt làm giảm chất lượng.

## Liên quan
- [[ha-tang-llm-inference]] · [[nen-tang-ml]] · [[chi-phi-ha-tang]]
- [[meta-2025-gem-ads-model]] · [[meta-2024-tail-utilization-ads-inference]]
