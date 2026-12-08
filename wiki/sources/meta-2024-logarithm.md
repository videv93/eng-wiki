---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-03-18 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 66)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2024/03/18/data-infrastructure/logarithm-logging-engine-ai-training-workflows-services-meta/"
tags: "Logarithm, Logging, Log indexing, Multi-tenant, Bloom filter, Tiered storage, Memtable, Manifold, Scribe, LogDevice, Shard Manager, MySQL, ORC, AI training debugging, C++20"
concepts: ["observability-va-monitoring", "tach-compute-va-storage", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# Logarithm: A logging engine for AI training workflows and services (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2024/03/18/data-infrastructure/logarithm-logging-engine-ai-training-workflows-services-meta/)

> Số liệu là theo Meta, năm 2024.

## Bối cảnh
- Logarithm là service nội bộ, serverless, multi-tenant: index hơn 100 GB/s log real time và phục vụ hàng nghìn query mỗi giây, có SLO cho freshness, completeness, durability và query latency. Viết bằng C++20 (coroutine, async) trong ba năm.
- Training ML hỏng theo rất nhiều kiểu (dữ liệu, code model, hyperparameter, PyTorch, reader, checkpoint, phần cứng). Job chạy lâu, tái hiện lỗi với thêm log thì tốn GPU và không chắc lặp lại, nên phải ghi telemetry liên tục. Log rẻ để ghi hơn metric, bảng hay trace.

## Thay đổi chính
1. **Application** ghi log qua API (thường là glog) kèm metadata key-value mỗi dòng. Với PyTorch, mỗi host chạy nhiều rank ghi chung một file; metadata API gắn rank ID vào thread-local context nên mọi dòng có rank mà không phải sửa từng chỗ log.
2. **Agent trên host** nhận dạng format, tách timestamp, severity, process ID, call site, rồi ghi vào **queue phân tán** (Scribe trên LogDevice) giữ được vài ngày.
3. **Ingestion cluster** đọc queue, chạy rule regex của user, gom vào memtable theo log stream, rồi ghi block ORC lên SSD và đẩy lên blob storage Manifold theo epoch 20 phút, kèm checkpoint offset của Scribe. Vị trí block được ghi vào **locality service** trên MySQL đã partition và replicate.
4. **Query node** nhận request ngẫu nhiên và làm aggregator: chia query cho một nhóm node có giới hạn, đẩy filter và sort xuống. Node đọc qua locality, Bloom filter, rồi block từ query cache, ingestion node (log mới nhất) hoặc Manifold.
5. **Control plane** dựa trên Shard Manager dời hot shard và tăng số shard khi một stream ghi nhiều lên.

## Vì sao
- Log được ghi nhiều hơn đọc, và log mới được đọc nhiều hơn log cũ, nên lưu theo tầng RAM, SSD, blob storage; tách compute khỏi storage và tách ingestion khỏi query để bulk và interactive không ảnh hưởng nhau.
- Index trên blob storage làm mỗi lần tra đắt hơn; Bloom filter nhẹ được nạp sẵn vào cache phân tán ở query cluster để giấu latency network.
- State phân tán được đẩy xuống storage có quorum (Manifold) và queue bền (Scribe), nên node ingestion hỏng chỉ cần tải epoch cuối và đọc lại từ checkpoint.
- Workload chỉ append nên locality service không dùng distributed transaction; hệ quả là query nhiều stream có thể thấy timestamp cuối khác nhau giữa các stream.
- Dashboard model gọi streaming API trả kết quả thứ tự ngẫu nhiên, nên vẽ parallel mọi biểu đồ: mẫu đầu trong vài trăm millisecond, đủ điểm trong vài giây.
- Cái giá theo bài: Logarithm có thể bỏ qua straggler hay đọc tiếp ở trang sau để giữ latency, tức hy sinh completeness hoặc thứ tự (có báo cho client). Spike quá nhanh làm đầy queue thì stream mất log tới khi kịp tăng shard; spike thường do bug log quá chi tiết.

## Bài học cho SWE
- Khi log nhiều process trộn trong một file, gắn context (như rank ID) ở API layer logging qua thread-local, vì sửa mọi chỗ log, kể cả code bên thứ ba, là không khả thi.
- Khi node xử lý giữ state, đẩy durability xuống storage có quorum và queue có checkpoint, vì khi đó thay node chỉ là tải lại epoch cuối rồi đọc tiếp.
- Khi cần cam kết latency cho query, cho phép trả kết quả thiếu nhưng gắn cờ, vì một partition chậm không nên giữ cả query.

## Liên quan
- [[observability-va-monitoring]] · [[tach-compute-va-storage]] · [[nen-tang-noi-bo-cho-service]]
- [[meta-2019-scribe]] · [[meta-2017-logdevice]] · [[meta-2020-shard-manager]]
