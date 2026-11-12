---
type: "source"
company: "Meta"
year: 2025
year_note: "Ngày đăng 2025-11-21 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 67)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2025/11/21/data-infrastructure/zoomer-powering-ai-performance-meta-intelligent-debugging-optimization/"
tags: "Zoomer, GPU profiling, Performance debugging, Kineto, PyTorch Profiler, DCGM, Strobelight, Straggler detection, Critical path, Manifold, Perfetto"
concepts: ["observability-va-monitoring", "nen-tang-ml"]
fulltext: true
---
# Zoomer: Powering AI Performance at Meta’s Scale Through Intelligent Debugging and Optimization (2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2025/11/21/data-infrastructure/zoomer-powering-ai-performance-meta-intelligent-debugging-optimization/)

> Số liệu là theo Meta, năm 2025.

## Bối cảnh
- Fleet GPU hàng trăm nghìn chiếc phục vụ training (ads ranking, recommendation, GenAI) và hàng trăm nghìn tỉ lượt chạy model inference mỗi ngày. Mỗi phần trăm utilization tăng thêm là capacity lớn; training kém hiệu quả làm chậm vòng lặp model, inference nghẽn thì phục vụ được ít user hơn.
- Zoomer là platform chung cho profiling, debug và tối ưu mọi loại model, cả training lẫn inference, sinh hàng chục nghìn report mỗi ngày.

## Thay đổi chính
Ba layer: hạ tầng (trace lưu trên Manifold, pipeline chịu lỗi cho trace lớn, worker dự phòng), engine phân tích, và UI (timeline trên hàng nghìn rank, heat map, Perfetto). Luồng một lần phân tích:
1. **Trigger**: với training, Zoomer tự profile quanh iteration 550–555; với inference, profile theo yêu cầu hoặc gắn vào hệ thống load test.
2. **Thu thập** cùng lúc: metric GPU qua DCGM, trace kernel và collective qua PyTorch Profiler và Kineto, CPU qua Strobelight, metric host qua dyno telemetry, annotation của ứng dụng (iteration, forward/backward), và với inference là latency theo request qua profiler Crochet.
3. **Engine phân tích** tìm straggler giữa các rank, phân loại bottleneck (CPU, GPU, memory hay communication), tìm critical path, phát hiện anti-pattern theo rule, phân tích memory và mất cân bằng load.
4. **Output**: dashboard, tóm tắt bottleneck, notebook clone được để chạy lại job với đề xuất; Zoomer AR còn sinh diff tự sửa.

## Vì sao
- Profile quanh iteration 550–555 để bắt trạng thái ổn định, tránh nhiễu lúc khởi động của job chạy nhiều ngày.
- Gom nhiều nguồn vào một bức tranh, vì một job phân tán chậm có thể do một rank chậm (sharding lệch hoặc phần cứng) mà metric riêng lẻ không chỉ ra. Trace có thể trên 2 GB mỗi rank, nên phải có tool nén, lọc và cắt trace.
- Kết quả: năm 2024, thời gian training model ads relevance giảm 75%, điện giảm 78%; sửa một dòng copy memory thừa tăng 20% QPS; chỉnh tham số serving giảm 10–45% điện; benchmark 32k GPU nhanh thêm 30% nhờ sửa broadcast.
- Bài không nêu cái giá (overhead của profiling hay chi phí lưu trace).

## Bài học cho SWE
- Khi profile job chạy dài, chọn thời điểm sau khi job đã ổn định, vì số đo lúc khởi động không đại diện.
- Khi job phân tán chậm, so timeline giữa các rank để tìm straggler trước khi tối ưu kernel, vì cả job phải chờ rank chậm nhất ở mỗi bước sync.

## Liên quan
- [[observability-va-monitoring]] · [[nen-tang-ml]]
- [[meta-2025-strobelight]] · [[meta-2024-logarithm]] · [[meta-2024-maintaining-ai-capacity]]
