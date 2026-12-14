---
type: concept
name: Hạ tầng phục vụ LLM inference
sources: [anthropic-2025-postmortem-ba-su-co, nvidia-2026-dynamo-snapshot-khoi-dong-nhanh, togetherai-2026-autoscaling-llm-inference, nvidia-2026-dynamo-shadow-engine, togetherai-2026-canary-rollout-model, mercari-2025-dich-noi-dung-nguoi-dung, zillow-2024-fair-housing-guardrail-llm, zillow-2026-foundation-user-behavior-model, whatsapp-2025-private-processing, replicate-2023-streaming-llm-sse, replicate-2024-flux-nhanh-va-mo-nguon, replicate-2025-torch-compile-caching, replicate-2025-flux-kontext-taylorseer, meta-2025-llm-inference-parallelism, meta-2026-adaptive-ranking-model, meta-2025-hhvm-genai-optimizations]
---
# Hạ tầng phục vụ LLM inference

## Bài toán
Phục vụ LLM giống một dịch vụ web ở chỗ cần scale theo tải, deploy phiên bản mới an toàn và phục hồi khi một process chết; nhưng ba đặc điểm làm các công cụ quen thuộc hỏng:
- **Khởi động rất đắt:** một replica phải được xếp lên GPU, tải hàng chục tới hàng trăm GB weight, nạp vào HBM, compile kernel, capture CUDA graph. Cold start tính bằng phút, nên autoscaling phản ứng không kịp đỉnh, rollback về model cũ cũng phải chờ, và một worker chết để lại khoảng trống dài.
- **Tín hiệu tải dễ đánh lừa:** engine dùng continuous batching nên áp lực dồn vào queue và latency tổng; GPU utilization và latency token đầu đo ở engine có thể trông khoẻ trong khi user chờ vài giây.
- **Lỗi chất lượng không phải lỗi HTTP:** một cấu hình hay compiler sai làm câu trả lời tệ đi mà vẫn trả 200, và mỗi loại phần cứng có thể sai theo cách riêng.

Trang này giữ phần **hạ tầng phục vụ** (scale, rollout, phục hồi, kiểm chất lượng ở production). Training, tối ưu model và kiến trúc agent nằm ngoài phạm vi; index vector cho RAG ở [[vector-search-va-index-ann]]; cluster Kubernetes cho job training lớn ở [[openai-2021-kubernetes-7500-node]] và [[nen-tang-noi-bo-cho-service]].

## Diễn tiến theo thời gian
- **2023→2025 · Mercari (phía dùng API):** dịch listing bằng LLM của nhà cung cấp: Azure PTU (capacity trả trước, bội số 50) với tràn sang pay-as-you-go khi PTU báo rate limit, hai endpoint làm code phức tạp; chuyển Gemini trên GCP vì rate limit pay-as-you-go cao, bỏ được capacity đặt trước. Model bị cho nghỉ khoảng một năm sau khi ra; đổi sang bản vá "giống hệt" không A/B làm latency tăng vì nhiều khách cùng chuyển. Lỗi đã biết từ nút báo cáo của người dùng thành bộ eval offline. [[mercari-2025-dich-noi-dung-nguoi-dung]]
- **2023 · Replicate (nhà cung cấp): Theo Replicate (hướng dẫn):** Streaming cho model ngôn ngữ: ngoài polling và webhook, API phát token qua server-sent events từ một host phát riêng; model Cog `yield` token thay vì `return`. [[replicate-2023-streaming-llm-sse]]
- **2024 · Zillow:** guardrail Fair Housing cho trợ lý LLM: service riêng gồm stop list và classifier BERT chạy cả trước và sau LLM, cộng chỉ dẫn trong prompt; prompt một mình từ chối cả câu hợp lệ, stop list không hiểu ngữ cảnh. [[zillow-2024-fair-housing-guardrail-llm]]
- **2024 · Replicate (nhà cung cấp): Theo Replicate:** Phục vụ FLUX (model ảnh, không phải LLM): tăng tốc bằng fp8, `torch.compile`, cuDNN attention và API HTTP sync; đo đầu cuối P90 trên client thật (schnell 512×512 0,49 giây). [[replicate-2024-flux-nhanh-va-mo-nguon]]
- **2025 · Anthropic:** ba lỗi hạ tầng chồng lên nhau trên ba loại phần cứng (Trainium, GPU, TPU): định tuyến sai sang pool context 1M (một thay đổi load balancing thường lệ đẩy từ 0,8% lên 16% request ở giờ tệ nhất, định tuyến sticky làm người đã dính thì dính tiếp), cấu hình runtime TPU sinh token hiếm, lỗi approximate top-k của XLA lộ ra khi gỡ một workaround cũ. Benchmark, eval và canary đều không bắt được; khắc phục bằng eval chất lượng chạy liên tục trên production và coi phản hồi người dùng là tín hiệu giám sát. [[anthropic-2025-postmortem-ba-su-co]]
- **2025 · WhatsApp:** Private Processing chạy LLM trên chat trong TEE (CVM, GPU confidential): RA-TLS đối chiếu số đo với ledger bên thứ ba, OHTTP qua relay ngoài và credential ẩn danh để không nhắm được một user, stateless, chỉ log theo allowlist. Suy luận phải thiết kế quanh việc nhà vận hành không được xem request. [[whatsapp-2025-private-processing]]
- **2025 · Replicate (nhà cung cấp):** Theo Replicate (thông báo ngắn): cold start giảm bằng cache artifact `torch.compile` theo version model, lưu gần node GPU; cold boot khoảng 120 xuống 60 giây (Kontext dev) (model ảnh, không phải LLM). [[replicate-2025-torch-compile-caching]]
- **2025 · Replicate (nhà cung cấp): Theo Replicate:** Giảm số bước tính khi suy luận diffusion (TaylorSeer): ước lượng bước bỏ qua từ đạo hàm cache, kèm luật cố định luôn tính thật bước đầu và cuối (model ảnh, không phải LLM). [[replicate-2025-flux-kontext-taylorseer]]
- **2025 · Meta:** LLM inference cho Meta AI: tensor parallelism với allreduce DDA (đọc thẳng memory rank khác, latency O(1) đổi lấy O(n²) dữ liệu), context parallelism (ring attention) cho context 1M token, expert parallelism cho MoE; hướng tới tách tier prefill khỏi decode. [[meta-2025-llm-inference-parallelism]]
- **2025 · Meta:** Web tenant riêng cho GenAI trên HHVM: nới timeout, khoảng 1.000 thread mỗi host, Jump-Start, warm-up và shadow traffic cho code path gating bằng config động. [[meta-2025-hhvm-genai-optimizations]]
- **2026 · NVIDIA (nhà cung cấp), 5/2026:** rút ngắn cold start bằng checkpoint/restore (CRIU + `cuda-checkpoint`) trên Kubernetes: worker dừng ở trạng thái đã nạp engine nhưng chưa kết nối control plane; bỏ KV cache khỏi checkpoint (190 GiB → 6 GiB cho model nhỏ), restore CRIU song song và bằng AIO (gpt-oss-120b 119 → 15 giây), tách weight sang GPU Memory Service để đi kênh nhanh riêng; start nhanh hơn 21 lần trong thử nghiệm. [[nvidia-2026-dynamo-snapshot-khoi-dong-nhanh]]
- **2026 · Together AI (nhà cung cấp), 7/2026:** autoscaling theo metric của engine. Thí nghiệm trên cùng tải: chỉ policy theo `inflight_requests` scale được; policy theo TTFT p95 và theo GPU utilization không scale trong khi p95 phía client 3–5 giây. Cửa sổ scale lên ngắn, xuống dài (mặc định 5 phút) vì scale nhầm xuống phải trả cold start; khi đỉnh nhanh hơn cold start thì chỉ còn dự trữ `min_replicas`. [[togetherai-2026-autoscaling-llm-inference]]
- **2026 · NVIDIA (nhà cung cấp), 8/2026:** shadow engine: engine thứ hai khởi tạo sẵn trên cùng GPU, dùng chung weight qua GPU Memory Service, không giữ KV cache; bầu active bằng `flock` mà kernel tự nhả khi process chết. Hai worker GLM-5.2, giết một worker: 283 giây (cold restart) so với 7,3 giây; chỉ áp dụng cho lỗi process, không cho lỗi node hay phần cứng. [[nvidia-2026-dynamo-shadow-engine]]
- **2026 · Together AI (nhà cung cấp), 9/2026:** rollout model theo canary với thứ tự cố định trong mỗi bậc (scale target → health gate → dời traffic → chờ routing hội tụ → drain source → metric gate), gate so sánh p95 router của target với source, cửa sổ chờ ≥ window + 90 giây trễ ingest; gate hỏng thì dừng chờ người, không tự abort. Lần chạy thật bắt hồi quy p95 137% ở 10% traffic (model mới dài lời hơn), huỷ và chạy ngược với 0 request lỗi trên 6.800. [[togetherai-2026-canary-rollout-model]]
- **2026 · Zillow:** model serving hành vi dạng transformer trên CPU: bản đầu gần 8 s/request vì nhiều worker tranh lõi; một luồng mỗi worker, chỉ tính trên token hợp lệ và KV cache đưa xuống khoảng 300 ms. [[zillow-2026-foundation-user-behavior-model]]
- **2026 · Meta:** Adaptive Ranking Model phục vụ model ads cỡ LLM (khoảng 10 GFLOPs mỗi token, O(1T) tham số) với latency khoảng 100 ms: route request tới model hợp context, embedding cỡ terabyte shard qua nhiều GPU, load model dưới 10 phút. [[meta-2026-adaptive-ranking-model]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Scale theo concurrency (in-flight) | Tín hiệu dẫn trước, đo đúng áp lực queue | Phải biết điểm bão hoà của một replica để đặt target | [[togetherai-2026-autoscaling-llm-inference]] |
| Scale theo SLO (TTFT, e2e) | Bám đúng lời hứa với user | Tín hiệu trễ; TTFT đo ở engine có thể không phản ánh queue | [[togetherai-2026-autoscaling-llm-inference]] |
| Scale theo GPU/token utilization | Rẻ nhất | Ít khoảng đệm; GPU bận không có nghĩa là latency khoẻ | [[togetherai-2026-autoscaling-llm-inference]] |
| Dự trữ `min_replicas` | Đỡ được đỉnh nhanh hơn cold start | Trả tiền GPU ngồi chờ | [[togetherai-2026-autoscaling-llm-inference]] |
| Checkpoint/restore worker | Start nhanh hơn nhiều lần | Ứng dụng phải hợp tác (quiesce/resume); cần storage nhanh; một phần còn là prototype | [[nvidia-2026-dynamo-snapshot-khoi-dong-nhanh]] |
| Shadow engine trên cùng GPU | Phục hồi lỗi process trong vài giây | Tốn context, graph, buffer thường trực; không phủ lỗi node/phần cứng; KV cache rỗng sau cutover | [[nvidia-2026-dynamo-shadow-engine]] |
| Canary có metric gate, dừng chờ người | Blast radius dừng ở phần trăm canary; người phân biệt hồi quy với thay đổi có chủ đích | Chậm hơn auto-rollback; cần on-call engineer | [[togetherai-2026-canary-rollout-model]] |
| Eval chất lượng liên tục trên production | Bắt lỗi trả 200 nhưng sai | Phải dựng eval đủ nhạy; quyền riêng tư giới hạn việc xem dữ liệu thật | [[anthropic-2025-postmortem-ba-su-co]] |

## Quy tắc rút ra
1. **Scale theo việc đang chờ, không theo mức bận của GPU;** với engine có batching, latency đo ở engine có thể khoẻ trong khi user đang chờ. [[togetherai-2026-autoscaling-llm-inference]]
2. **Cold start dài biến autoscaling thành bài toán dự trữ và rút ngắn khởi động:** cửa sổ scale xuống phải kiên nhẫn hơn nhịp traffic; muốn phản ứng thì phải giảm thời gian start (checkpoint, tách weight). [[togetherai-2026-autoscaling-llm-inference]] [[nvidia-2026-dynamo-snapshot-khoi-dong-nhanh]]
3. **Tách thứ lớn và bất biến (weight) khỏi vòng đời process:** khi đó restore, failover và chạy hai engine trên một GPU đều rẻ đi. [[nvidia-2026-dynamo-snapshot-khoi-dong-nhanh]] [[nvidia-2026-dynamo-shadow-engine]]
4. **Trong mỗi bậc rollout, capacity đi trước traffic khi lên và traffic đi trước capacity khi xuống;** gate chỉ đọc traffic của bậc hiện tại và cần đủ mẫu. [[togetherai-2026-canary-rollout-model]]
5. **Canary trên latency và lỗi không bắt được lỗi chất lượng:** cần eval chạy liên tục trên production và kênh phản hồi của người dùng như một tín hiệu giám sát. [[anthropic-2025-postmortem-ba-su-co]] Xem [[deploy-va-release-an-toan]] quy tắc 18.
6. **Phân loại lỗi theo phạm vi (process, node, phần cứng) rồi chọn cơ chế phục hồi cho từng loại;** cơ chế nhanh nhất thường chỉ phủ loại lỗi phổ biến nhất. [[nvidia-2026-dynamo-shadow-engine]] Xem [[failover-va-replica]].
7. **Model qua API là phụ thuộc có hạn dùng:** nhà cung cấp cho nghỉ model theo lịch, nên migrate là việc định kỳ; mọi lần đổi model, kể cả bản vá được coi là giống hệt, phải qua cùng cổng (A/B, eval offline từ lỗi người dùng báo). Capacity đặt trước + tràn sang theo nhu cầu là bài sizing như reserved instance. [[mercari-2025-dich-noi-dung-nguoi-dung]]

## Câu hỏi mở
- Bốn trong năm nguồn là nhà cung cấp mô tả tính năng của mình với số liệu tự đo; chưa có bài của một công ty vận hành inference ở production kể chi phí GPU, tỉ lệ dùng thật hay incident của autoscaling.
- Dừng chờ người khi gate hỏng (Together AI) hay tự revert theo tín hiệu (Uber 2025, [[uber-2025-arm-multi-architecture]]): chưa có nguồn so sánh cho workload GPU, nơi rollback cũng tốn cold start.
- KV cache đi theo khi promote shadow hay khi restore: cả hai bài NVIDIA đều nói đang làm, chưa có kết quả.
- Eval chất lượng chạy liên tục ở production đo những gì và tốn bao nhiêu: Anthropic 2025 mới nêu hướng.
- Phía dùng LLM qua API ở production đã có Mercari 2023–2025 (PTU + tràn, model bị cho nghỉ, latency tăng khi đổi bản vá) ([[mercari-2025-dich-noi-dung-nguoi-dung]]); phía tự host model vẫn chỉ có nhà cung cấp kể.
- Ba bài Replicate 2024–2025 ([[replicate-2024-flux-nhanh-va-mo-nguon]], [[replicate-2025-torch-compile-caching]], [[replicate-2025-flux-kontext-taylorseer]]) là về model ảnh (FLUX) và nhà cung cấp tự đo; chưa có nguồn cho thấy cache artifact biên dịch hay bỏ bước tính cho LLM lớn giữ chất lượng ngoài số đo của chính nhà cung cấp.
- Liên hệ: [[tu-dong-hoa-van-hanh]] (autoscaling), [[deploy-va-release-an-toan]], [[failover-va-replica]], [[load-test-va-capacity]], [[chi-phi-ha-tang]], [[nen-tang-ml]] (serving cho model cổ điển; Zillow 2022 cũng thấy autoscale theo CPU báo nhầm và chuyển sang concurrency).
