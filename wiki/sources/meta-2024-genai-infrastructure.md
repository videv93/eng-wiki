---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-03-12 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 66)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2024/03/12/data-center-engineering/building-metas-genai-infrastructure/"
tags: "GenAI, GPU cluster, H100, RoCE, InfiniBand, Grand Teton, Tectonic, FUSE, Hammerspace, NFS, NCCL, Topology-aware scheduling, Checkpoint, PyTorch, Llama 3"
concepts: ["nen-tang-ml", "tach-compute-va-storage"]
fulltext: true
---
# Building Meta's GenAI Infrastructure (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2024/03/12/data-center-engineering/building-metas-genai-infrastructure/)

> Số liệu là theo Meta, năm 2024. Một phần bài là thông báo đầu tư; wiki chỉ giữ các quyết định thiết kế.

## Bối cảnh
- Năm 2022 Meta công bố AI Research SuperCluster (RSC) với 16.000 GPU A100, dùng cho Llama và Llama 2.
- Năm 2024 Meta dựng hai cluster, mỗi cái 24.576 GPU H100, dùng cho Llama 3. Mục tiêu cuối 2024 là 350.000 H100 trong tổng compute tương đương gần 600.000 H100.

## Thay đổi chính
1. **Network**: một cluster dùng RoCE (RDMA trên Ethernet) với switch Arista 7800, Wedge400 và Minipack2; cluster kia dùng InfiniBand Quantum2 của NVIDIA. Cả hai nối endpoint 400 Gbps. Llama 3 train trên cluster RoCE.
2. **Compute**: nền tảng GPU Grand Teton tự thiết kế (đã đưa vào OCP), gộp nguồn điện, điều khiển, compute và fabric vào một chassis, đi cùng kiến trúc rack Open Rack.
3. **Storage cho checkpoint và data loading**: API FUSE tự viết, phía sau là một bản Tectonic tối ưu cho flash, để hàng nghìn GPU lưu và nạp checkpoint cùng lúc.
4. **Storage cho developer**: NFS song song làm cùng Hammerspace, để code vừa sửa hiện ngay trên mọi node khi debug job hàng nghìn GPU. Cả hai loại chạy trên server YV3 Sierra Point với SSD E1.S, số server mỗi rack chỉnh để cân throughput, số rack và điện.
5. **Phần mềm**: job scheduler xếp job theo topology network, routing chỉnh cùng thay đổi trong NCCL; framework dùng FP8 và thêm kiểu parallelism; checkpoint trên hàng nghìn rank còn vài trăm millisecond; khởi tạo process group trong PyTorch từ có khi vài giờ xuống vài phút.

## Vì sao
- Dựng hai loại interconnect để so độ phù hợp và khả năng scale cho training lớn, làm dữ liệu cho cluster lớn hơn sau này. Bài nói nhờ co-design network, phần mềm và model, cả hai đều chạy GenAI mà không nghẽn network.
- Hiệu năng AllGather của cluster lớn lúc đầu kém và không ổn định so với cluster nhỏ đã tối ưu. Xếp job theo topology giảm latency và giảm traffic lên các network layer phía trên; sau khi sửa, cluster lớn đạt mức như cluster nhỏ.
- Meta chọn dựng thật rồi đo, vì simulator chỉ giúp tới một mức.
- Cái giá theo bài: ở quy mô này khó tìm ra GPU đang làm cả job đứng, nên phải làm thêm tool như desync debug và flight recorder cho collective. Bài không nêu số so sánh RoCE với InfiniBand.

## Bài học cho SWE
- Khi cluster lớn chạy chậm hơn cluster nhỏ cùng phần cứng, xem lại cách scheduler đặt job theo topology network trước khi mua thêm, vì traffic leo lên tầng trên của fabric là nguồn latency lớn.
- Khi hàng nghìn worker phải ghi checkpoint cùng lúc, tách storage cho checkpoint khỏi storage phục vụ developer, vì hai loại cần thứ khác nhau: throughput khi cả cluster ghi cùng lúc và thấy code mới ngay.

## Liên quan
- [[nen-tang-ml]] · [[tach-compute-va-storage]]
- [[meta-2024-llm-training-at-scale]] · [[meta-2025-do-tin-cay-phan-cung-ai]] · [[meta-2019-f16-minipack]]
