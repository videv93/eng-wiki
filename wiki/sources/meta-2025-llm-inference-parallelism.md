---
type: "source"
company: "Meta"
year: 2025
year_note: "Ngày đăng 2025-10-17 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 67)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2025/10/17/ai-research/scaling-llm-inference-innovations-tensor-parallelism-context-parallelism-expert-parallelism/"
tags: "LLM inference, Prefill, Decode, KV cache, Tensor parallelism, Context parallelism, Expert parallelism, Allreduce, Direct data access, Ring attention, MoE, TTFT"
concepts: ["ha-tang-llm-inference", "he-thong-do-tre-thap"]
fulltext: true
---
# Scaling LLM Inference: Innovations in Tensor Parallelism, Context Parallelism, and Expert Parallelism (2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2025/10/17/ai-research/scaling-llm-inference-innovations-tensor-parallelism-context-parallelism-expert-parallelism/)

> Số liệu là theo Meta, năm 2025.

## Bối cảnh
- Mục tiêu cho app Meta AI: token đầu dưới 350 ms, mỗi token sau dưới 25 ms. Prefill dựng KV cache cho cả prompt nên bị giới hạn bởi compute; decode sinh từng token, đọc weight và KV cache, nên bị giới hạn bởi memory bandwidth.

## Thay đổi chính
- **Tensor parallelism** chia từng layer (attention, MLP) ra nhiều GPU. Allreduce chiếm tới 30% latency end-to-end, nên Meta viết thuật toán direct data access (DDA): bản flat cho mỗi rank đọc thẳng memory của rank khác (message nhỏ), bản tree chia thành reduce-scatter và all-gather (message lớn hơn).
- **Context parallelism** (ring attention, hai biến thể pass-KV và pass-Q) chia token của context dài ra nhiều rank.
- **Expert parallelism** cho model MoE dùng all-to-all hai lượt để đưa token tới expert; all-to-all chiếm 10–30% latency.
- Hướng tiếp: N-D parallelism và tách tier prefill khỏi tier decode, mỗi tier dùng loại phần cứng hợp với nó.

## Vì sao
- DDA flat giảm latency từ O(N) xuống O(1); cái giá là lượng dữ liệu trao đổi tăng từ O(n) lên O(n²). Bản tree giữ lượng dữ liệu như ring nhưng latency hằng số.
- Kết quả: trên AMD MI300X, DDA nhanh hơn RCCL 10–50% ở decode và 10–30% ở prefill, ngang H100. Llama 3 405B prefill 128K token trong 3,8 giây trên 16 node.

## Bài học cho SWE
- Khi LLM serving có hai pha với bottleneck khác nhau (compute và memory bandwidth), đo và tối ưu từng pha riêng, vì prefill và decode cần kiểu parallelism và phần cứng khác nhau.
- Khi communication giữa GPU chiếm phần lớn latency với message nhỏ, chấp nhận chuyển nhiều dữ liệu hơn để giảm số bước, vì lúc đó latency do số bước quyết định.

## Liên quan
- [[ha-tang-llm-inference]] · [[he-thong-do-tre-thap]]
- [[meta-2024-llm-training-at-scale]] · [[meta-2024-roce-ai-training]]
