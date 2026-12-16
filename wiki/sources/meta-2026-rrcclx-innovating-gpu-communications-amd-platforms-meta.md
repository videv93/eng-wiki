---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-02-24 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 81, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2026/02/24/data-center-engineering/rrcclx-innovating-gpu-communications-amd-platforms-meta/"
tags: "RCCLX, RCCL, Direct Data Access, Low-precision collectives, AllReduce, AMD MI300X, Torchcomms, CTran"
concepts: ["ha-tang-llm-inference", "he-thong-do-tre-thap"]
fulltext: true
---
# RCCLX: collective communication cho GPU AMD (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2026/02/24/data-center-engineering/rrcclx-innovating-gpu-communications-amd-platforms-meta/)

> Theo Meta, 2026. Số đo là của Meta trên AMD MI300X, tuned cho single node.

## Bối cảnh
Meta muốn thử nhanh collective và transport mới cho model AI trên AMD, như đã làm với CTran trên NVIDIA. RCCLX là bản RCCL cải tiến, tích hợp Torchcomms, open source 2026. Trong inference LLM, tensor parallelism làm AllReduce chiếm tới 30% latency end-to-end; decode bị memory-bound với message nhỏ.

## Thay đổi chính
1. Direct Data Access (DDA), intra-node: DDA flat cho mỗi rank đọc thẳng memory các rank khác rồi reduce cục bộ, latency từ O(N) xuống O(1) bằng cách tăng dữ liệu trao đổi từ O(n) lên O(n²). DDA tree tách reduce-scatter rồi all-gather, cùng lượng dữ liệu với ring nhưng latency hằng số, hợp message hơi lớn hơn.
2. Low-precision collective (AllReduce, AllGather, AlltoAll, ReduceScatter) trên MI300 và MI350: lượng tử hoá FP8 nén tới 4:1 cho message từ 16 MB, phép tính vẫn ở FP32; bật bằng `RCCL_LOW_PRECISION_ENABLE=1`.

## Kết quả
DDA hơn RCCL 10–50% ở decode và 10–30% ở prefill, giảm khoảng 10% time-to-incremental-token (2026). Low-precision, trên inference end-to-end: lệch khoảng 0,3% GSM8K, latency giảm 9–10%, throughput tăng 7%.

## Cái giá
Low-precision đổi numeric accuracy và mới tune cho single node; bật có chọn lọc theo workload. Bài không nêu số multi-node.

## Bài học cho SWE
- Khi collective nằm trên đường quan trọng của decode thì cho rank đọc memory trực tiếp (vì với message nhỏ, số bước của ring mới là chi phí).

## Liên quan
- [[ha-tang-llm-inference]] · [[he-thong-do-tre-thap]]
- [[meta-2025-llm-inference-parallelism]]
