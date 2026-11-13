---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-08-05 (trong URL), kèm paper SIGCOMM 2024. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 67)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2024/08/05/data-center-engineering/roce-network-distributed-ai-training-at-scale/"
tags: "RoCEv2, RDMA, Backend network, AI Zone, Clos, ECMP, Path pinning, Queue pair scaling, DCQCN, PFC, NCCL, Congestion control"
concepts: ["nen-tang-ml", "load-shedding-va-backpressure"]
fulltext: true
---
# RoCE networks for distributed AI training at scale (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2024/08/05/data-center-engineering/roce-network-distributed-ai-training-at-scale/)

> Số liệu là theo Meta, năm 2024 (tóm tắt paper SIGCOMM 2024).

## Bối cảnh
- Một job GenAI có thể cần hàng chục nghìn GPU phối hợp chặt trong nhiều tuần. Khi bắt đầu training phân tán trên GPU, Meta quyết định dựng network riêng cho GPU cluster và chọn RoCEv2 (RDMA bọc trong UDP) làm transport giữa các node cho phần lớn AI capacity.
- Traffic training khác traffic data center thường: ít flow và lặp lại (entropy thấp), bật tắt theo millisecond, mỗi burst có flow đạt line rate của NIC (elephant flow).

## Thay đổi chính
- **Tách backend network khỏi frontend.** Frontend lo ingest dữ liệu, checkpoint, logging; backend là fabric non-blocking, lossless nối mọi RDMA NIC, nên phát triển và scale độc lập với phần còn lại của data center.
- **AI Zone là Clos hai tầng**: rack switch (RTSW) làm leaf, cluster switch (CTSW) có deep buffer làm spine. Topology ban đầu là star quanh một switch chạy RoCEv1 không route được, giới hạn scale và không có redundancy. Cho LLM, thêm tầng ATSW nối các CTSW trong một toà nhà; đường qua tầng này oversubscribed có chủ ý, và scheduler tìm "minimum cut" khi chia node vào các AI Zone để giảm traffic chéo.
- **Routing qua ba bước.** ECMP hash theo 5-tuple chạy kém vì entropy thấp. Path pinning theo "slice" đích chỉ ổn khi rack giao trọn cho một job và network không lỗi; job xếp rời rạc gây nghẽn uplink, giảm hiệu năng training hơn 30%. Giải pháp tạm là gấp đôi bandwidth uplink. Sau đó là E-ECMP: switch hash thêm trường queue pair (QP) của gói RoCE, còn thư viện collective post message vòng tròn lên nhiều QP; AllReduce nhanh hơn tới 40%.
- **Congestion control**: ở 400G, DCQCN với cấu hình mặc định làm giảm hiệu năng, và firmware mới có bug đếm CNP, nên Meta tắt DCQCN và chỉ dùng PFC hơn một năm. Thay vào đó, NCCL chỉ cho bên gửi ghi RDMA sau khi nhận gói clear-to-send từ bên nhận (receiver-driven admission); số channel và buffer size được chỉnh bằng thực nghiệm, và gói CTS đi queue ưu tiên cao ở switch.

## Vì sao
- Tách backend cho phép làm fabric lossless, latency thấp mà không ràng buộc vào thiết kế network chung.
- Hash ECMP cần nhiều flow đa dạng; thêm QP vào hash tăng entropy nên flow rải đều hơn. Path pinning vỡ khi placement rời rạc hay link hỏng, vì flow bị dồn lệch sang CTSW khác.
- Bên nhận kiểm soát lượng dữ liệu đang bay trên network, nên nghẽn không tích lại; trong bốn năm, CTSW chưa từng gửi PFC kéo dài về RTSW dù DCQCN tắt.
- Cái giá theo bài: gấp đôi uplink tốn gấp đôi network capacity; hash vẫn mang tính xác suất và hệ số QP phải chỉnh theo workload; cách admission hiện tại phụ thuộc tỉ lệ throughput giữa GPU và network nên có thể không áp được mọi nơi.

## Bài học cho SWE
- Khi workload chỉ có ít flow rất lớn, đừng trông vào ECMP mặc định; tăng entropy (thêm trường hash, chia nhiều queue pair) hoặc điều khiển đường đi, vì hash chỉ cân bằng khi có nhiều flow.
- Khi cả hai đầu đều do bạn kiểm soát, để bên nhận cấp phép gửi, vì giới hạn dữ liệu đang bay ngăn nghẽn tốt hơn chỉnh congestion control ở firmware.

## Liên quan
- [[nen-tang-ml]] · [[load-shedding-va-backpressure]]
- [[meta-2024-genai-infrastructure]] · [[meta-2024-llm-training-at-scale]] · [[meta-2014-data-center-fabric]]
