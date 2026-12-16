---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-08-24 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 81, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2026/08/24/networking-traffic/mtia-300-meta-training-chip-built-in-nics/"
tags: "MTIA 300, HCCL, RDMA NIC, Message engine, Embedding tables, Collective communication, Recommendation training"
concepts: ["nen-tang-ml", "chi-phi-ha-tang"]
fulltext: true
---
# MTIA 300: chip training có NIC tích hợp (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2026/08/24/networking-traffic/mtia-300-meta-training-chip-built-in-nics/)

> Theo Meta, 2026. Số đo là của Meta trên một model recommendation 150 tỉ tham số, 40 accelerator.

## Bối cảnh
Training recommendation model nghẽn ở communication: embedding table chiếm hơn 99% tham số, hybrid parallelism sinh AllReduce, AllToAll, AllGather dày đặc giữa hàng trăm accelerator. Trên GPU, collective tranh tài nguyên với phép tính nên phần cứng hay bị bỏ không (2026).

## Thay đổi chính
MTIA 300 co-design với thư viện HCCL:
1. Network trong package: hai network chiplet, mỗi cái sáu NIC RDMA 800 Gbps, tổng 1,2 TB/s I/O không qua PCIe; cùng 12 NIC cho scale-up trong rack 16 node và scale-out giữa rack, chia lại bằng cấu hình network.
2. Offload: 16 message engine riêng (core RISC-V cộng khối near-memory compute) lo toàn bộ communication, reduction throughput hơn 2,8 TB/s.
3. HCCL biên dịch mỗi collective thành subgraph work-queue entry giao cho message engine chạy tự động, host không tham gia nữa.

## Vì sao
Communication tách khỏi compute grid nên chạy GEMM lớn cùng collective chỉ giảm compute throughput dưới 0,5%, so với hơn 20% trên GPU dùng chung tài nguyên.

## Kết quả
Tới 940 GB/s communication bandwidth trong một rack; trên model 150 tỉ tham số chạy 40 accelerator, communication nhanh gấp 3,9 lần cluster GPU tương đương (2026).

## Cái giá
Bài không nêu chi phí thiết kế chip.

## Bài học cho SWE
- Khi workload nghẽn ở communication thì co-design phần cứng và thư viện collective, tách communication khỏi compute (vì dùng chung tài nguyên làm cả hai chậm).

## Liên quan
- [[nen-tang-ml]] · [[chi-phi-ha-tang]]
- [[meta-2024-roce-ai-training]] · [[meta-2026-metaroce-rdma-transport]]
