---
type: deep-dive
format: "Bài học xuyên nguồn + lộ trình đọc"
is_premium: true
written: 2026-11-18
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
concepts: [nen-tang-ml, load-shedding-va-backpressure, tach-compute-va-storage, kiem-thu-do-tin-cay, he-thong-do-tre-thap, observability-va-monitoring, quan-ly-fleet-va-migrate-code]
sources: [meta-2022-silent-errors, meta-2024-genai-infrastructure, meta-2024-llm-training-at-scale, meta-2024-maintaining-ai-capacity, meta-2024-roce-ai-training, meta-2025-do-tin-cay-phan-cung-ai, meta-2025-10x-backbone, meta-2025-disaggregated-scheduled-fabric, meta-2025-zoomer, meta-2026-prometheus-backend-aggregation, meta-2026-ai-storage-blueprint, meta-2026-metaroce-rdma-transport, meta-2026-prometheus-gigawatt-supercluster]
---
# Hàng chục nghìn GPU chạy cùng một nhịp: Meta dựng cluster training AI (2022–2026)

> **Deep-dive (nội dung trả phí).** Đây là bài tổng hợp của wiki từ 13 trang source về Meta (đợt 63–68), không phải bản dịch hay tóm tắt một bài nào. Chi tiết của từng hệ thống lấy từ trang source tương ứng (mỗi trang có link bài gốc). Phần "định luật straggler", bảng chẩn đoán, phép tính minh hoạ, checklist và lộ trình đọc là của wiki. Mọi số liệu là theo Meta, kèm năm của bài. Mọi nguồn đều sau 10/2021 nên trang này gọi công ty là "Meta".

## Vì sao cần một trang riêng

Trang concept [[nen-tang-ml]] ghi từng mốc của Meta theo năm: RoCE, DSF, Prometheus, BLOB storage cho AI. Đọc liền các mốc đó thì thấy chúng là một câu chuyện: từ 2022 tới 2026, Meta lần lượt viết lại network, topology, storage và quy trình vận hành, và mọi lần viết lại đều vì **cùng một ràng buộc**. Trang này gom các nguồn theo ràng buộc đó thay vì theo năm, để một kỹ sư không làm ở Meta vẫn mang được bài học về hệ thống của mình: một batch job chạy trên vài trăm máy, một pipeline có bước barrier, hay một service fan-out rồi chờ đủ mọi response.

## 1. Định luật straggler: job chậm bằng thành phần chậm nhất

*Tổng hợp của wiki.* Mọi nguồn trong trang đều xuất phát từ một tính chất của training lớn: job chạy **lockstep**. Sau mỗi bước, mọi GPU phải trao đổi gradient hoặc state qua collective (AllReduce, AllGather) rồi mới đi tiếp ([[meta-2024-llm-training-at-scale]], [[meta-2026-prometheus-gigawatt-supercluster]]). Từ đó suy ra ba hệ quả, mỗi cái đã thành một mảng việc riêng ở Meta:

1. **Tail quyết định, không phải trung bình.** Transfer chậm nhất quyết định tốc độ collective ([[meta-2026-metaroce-rdma-transport]]); một GPU chờ I/O làm chậm cả job, nên storage cho AI phải giữ latency có giới hạn tới tận pMax, không chỉ p50 ([[meta-2026-ai-storage-blueprint]]); một host hơi chậm cũng làm hỏng job trải trên hàng nghìn host ([[meta-2024-maintaining-ai-capacity]]).
2. **Một lỗi bất kỳ là lỗi của cả job.** Job trải hết cluster thì một máy hỏng làm dừng tất cả, và số lỗi tăng theo kích thước cluster ([[meta-2024-llm-training-at-scale]]).
3. **Lỗi im lặng còn tệ hơn lỗi ồn ào.** Lỗi nhìn thấy thì dừng job; silent data corruption để job chạy tiếp với gradient sai, tốn compute nhiều tuần ([[meta-2025-do-tin-cay-phan-cung-ai]]).

Vì vậy hai chỉ số chính mà Meta theo dõi ở Prometheus (2026) là **goodput** và **MTBI** (thời gian trung bình giữa hai lần gián đoạn) ([[meta-2026-prometheus-gigawatt-supercluster]]). Phần còn lại của trang đi qua từng layer và hỏi cùng một câu: ở layer này, thành phần chậm nhất hay hỏng nhất là gì, và Meta khoanh nó lại bằng cách nào.

## 2. Network: traffic training phá các giả định của data center thường

Traffic training khác traffic web ở ba điểm: ít flow và lặp lại (entropy thấp), bật tắt theo millisecond, và mỗi burst có elephant flow chạy tới line rate của NIC ([[meta-2024-roce-ai-training]]). ECMP hash theo 5-tuple chỉ cân bằng khi có rất nhiều flow nhỏ, nên giả định nền của IP fabric kiểu Clos không còn đúng. Các bài 2024–2026 của Meta có thể đọc như bốn lần trả lời cùng một câu hỏi: **ai quyết định packet đi đường nào, và ai quyết định khi nào được gửi**.

| Năm | Ai chọn đường | Ai quyết định gửi | Cái giá theo bài | Nguồn |
|---|---|---|---|---|
| 2024 (giai đoạn đầu) | Switch, path pinning theo "slice" đích | PFC giữ fabric lossless | Job xếp rời rạc làm nghẽn uplink, hiệu năng giảm hơn 30%; phải gấp đôi uplink | [[meta-2024-roce-ai-training]] |
| 2024 (E-ECMP) | Switch hash thêm trường queue pair; thư viện collective rải message lên nhiều QP | Bên nhận gửi clear-to-send trong NCCL (receiver-driven admission); DCQCN tắt hơn một năm vì cấu hình mặc định và bug firmware ở 400G | Hash vẫn mang tính xác suất, hệ số QP phải chỉnh theo workload | [[meta-2024-roce-ai-training]] |
| 2025 (DSF) | RDSW ingress cắt packet thành cell, rải trên mọi path; phần cứng ráp lại đúng thứ tự | RDSW egress cấp credit, VOQ theo cổng đích | Ở super-spine L3, entropy thấp và fat flow quay lại | [[meta-2025-disaggregated-scheduled-fabric]] |
| 2026 (MetaRoCE) | NIC chia connection thành nhiều path, mỗi path có window riêng | Bên nhận báo phần rate cho từng sender trong mỗi ACK | Mới thử ở 64 node, chưa có số tuyệt đối | [[meta-2026-metaroce-rdma-transport]] |

*Nhận định của wiki.* Đọc theo cột thì thấy hai xu hướng chạy song song:

- **Đơn vị cân bằng nhỏ dần**: từ flow (5-tuple) xuống queue pair, rồi cell trong fabric, rồi packet trên từng path của NIC. Lý do được DSF nêu thẳng: mọi cách chia theo hash của flow đều va chạm khi số flow ít.
- **Quyền quyết định gửi dời về bên nhận**: clear-to-send trong NCCL (2024), credit ở RDSW egress (2025), rate hint trong ACK (2026). Bên nhận biết mình nhận được bao nhiêu, nên giữ lượng dữ liệu đang bay ở mức không gây nghẽn; theo bài 2024, trong bốn năm CTSW chưa từng gửi PFC kéo dài về RTSW dù DCQCN đã tắt.

Đây là cùng một ý với backpressure trong [[load-shedding-va-backpressure]], chỉ khác là nó chạy trong NIC và switch ở tốc độ microsecond.

Có một chi tiết dễ bỏ qua: logic thứ tự packet đi từ switch (DSF ráp cell bằng phần cứng) sang NIC (MetaRoCE: mỗi packet mang địa chỉ đích trong memory, NIC ghi thẳng, không cần reorder buffer). Ở Prometheus (2026), fabric mỗi toà nhà ban đầu là DSF, rồi chuyển sang Non-Scheduled Fabric khi NIC tự sắp lại được packet ([[meta-2026-prometheus-gigawatt-supercluster]]). Khi endpoint đủ thông minh, fabric được làm đơn giản lại.

## 3. Topology và placement: đặt job đúng chỗ rẻ hơn mua thêm bandwidth

Network tốt tới đâu thì traffic leo lên tầng trên của fabric vẫn đắt và chậm hơn. Các nguồn cho thấy Meta xử lý chuyện này ở scheduler và ở cách chia model, không chỉ ở phần cứng:

1. **Scheduler xếp job theo topology.** Hiệu năng AllGather của cluster 24K GPU lúc đầu kém và dao động so với cluster nhỏ; xếp job theo topology network giảm latency và traffic lên tầng trên, sau đó cluster lớn đạt mức cluster nhỏ ([[meta-2024-genai-infrastructure]]). Khi chia node vào các AI Zone, scheduler tìm "minimum cut" để giảm traffic chéo zone ([[meta-2024-roce-ai-training]]).
2. **Mỗi kiểu parallelism gắn vào một tầng topology.** Model, data và pipeline parallelism được đặt vào các tầng khác nhau; collective dùng recursive doubling hoặc halving theo topology thay cho ring ([[meta-2024-llm-training-at-scale]]).
3. **Oversubscription có chủ ý ở tầng trên.** Tầng ATSW nối các CTSW trong một toà nhà oversubscribed có chủ ý (2024); DSF dùng 4,5:1 lên super-spine vì cách shard model khiến ít traffic đi qua đó (2025); BAG ở Prometheus cũng khoảng 4,5:1 (NSF là 4,98:1) ([[meta-2024-roce-ai-training]], [[meta-2025-disaggregated-scheduled-fabric]], [[meta-2026-prometheus-backend-aggregation]]).
4. **Khoảng cách là ràng buộc vật lý.** BAG đặt phân tán để giữ đoạn ngắn cho switch buffer nông, còn đoạn BAG–BAG dài dùng deep buffer để có headroom cho PFC ([[meta-2026-prometheus-backend-aggregation]]). Site AI Backbone được chọn trong bán kính giới hạn vì latency giữa endpoint ảnh hưởng hiệu năng cluster ([[meta-2025-10x-backbone]]).

*Nhận định của wiki.* Bốn điểm trên cùng một logic: **thiết kế network và placement là một bài toán, không phải hai**. Oversubscription 4,5:1 chỉ đúng khi scheduler giữ được phần lớn traffic dưới tầng đó. Nếu placement xấu đi (job rời rạc, như bài 2024 mô tả), giả định về traffic không còn đúng và uplink nghẽn.

## 4. Storage: hai kiểu tải, và tail của read path

Storage cho training trong các nguồn có hai bài toán khác hẳn nhau, và Meta tách chúng từ sớm:

- **Checkpoint và data loading**: hàng nghìn GPU ghi hoặc nạp cùng lúc. Năm 2024, Meta dùng API FUSE tự viết trên một bản Tectonic tối ưu cho flash; checkpoint trên hàng nghìn rank còn vài trăm millisecond ([[meta-2024-genai-infrastructure]]).
- **Code của developer**: phải thấy ngay code vừa sửa trên mọi node khi debug job lớn, nên dùng NFS song song làm cùng Hammerspace ([[meta-2024-genai-infrastructure]]).

Năm 2026, bài toán dời sang **dataset và tail latency**. Stack BLOB storage cũ chồng nhiều layer, mỗi layer có metadata riêng, nên một `getObject` cộng lại hàng trăm ms ([[meta-2026-ai-storage-blueprint]]). Read path mới bỏ chuỗi tra cứu đó:

1. **SDK** xin read plan từ API server.
2. **API server** tra một metadata store có schema phẳng trên ZippyDB, O(1) mỗi chunk.
3. **BlockClient trong SDK** đọc thẳng storage server của Tectonic, không qua proxy.
4. **Cache tầng** (memory và flash trên GPU host, rồi flash theo region, HDD toàn cầu là source of truth) cùng API `prefetch()` thay cho việc copy snapshot dataset sang region có GPU.

Phần đuôi được xử lý riêng bằng hedged read và dynamic concurrency control tự giảm song song khi có tín hiệu congestion lúc ghi checkpoint ([[meta-2026-ai-storage-blueprint]]). Kết quả theo bài: data cache hit rate trung bình 80%, read plan cache trả metadata trong 1–2 ms. Cái giá: đọc qua cache tầng có thể chậm hơn snapshot đặt cạnh GPU, nên job lớn kéo dài nhiều tuần vẫn copy snapshot.

*Nhận định của wiki.* Đây là định luật straggler áp vào storage: khi mọi GPU chờ nhau, số lần tra metadata trên read path là số cơ hội để một lần tra chậm kéo cả bước. Gộp metadata là giảm số "xúc xắc" phải gieo, và hedged read là gieo thêm một lần để lấy kết quả nhanh hơn. Xem thêm [[tach-compute-va-storage]] về chuyện tách storage khỏi compute ở các công ty khác.

## 5. Độ tin cậy: phục hồi theo phạm vi lỗi

Đây là mảng có nhiều số nhất, và cũng là mảng mà cách nghĩ đổi rõ nhất giữa 2024 và 2026.

**2024: giữ capacity dự phòng và đếm lỗi.** Meta giữ capacity dự phòng để restart job ngay, theo dõi các lỗi hay gặp (GPU rơi khỏi PCIe, UCE của DRAM và SRAM, cáp network) ([[meta-2024-llm-training-at-scale]]). Lúc train Llama 3, hơn 66% lần gián đoạn do phần cứng ([[meta-2025-do-tin-cay-phan-cung-ai]]).

**2026: mỗi phạm vi lỗi một cách phục hồi.** NVL72 tăng blast radius lên 9 lần so với NVL8, nên Prometheus thiết kế phục hồi theo bậc ([[meta-2026-prometheus-gigawatt-supercluster]]):

1. **Một GPU hỏng**: spare trong rack thay ngay, job restart từ checkpoint, không chờ sửa phần cứng.
2. **Lỗi gọn trong một data-parallel replica**: PAFT đưa replica đó offline, các replica còn lại train tiếp; replica khởi động lại trên host spare rồi resync.
3. **Lỗi lớn hơn một replica**: cả job quay về checkpoint gần nhất (ghi async, delta checkpoint, staging trong memory).
4. **Lỗi cả rack**: lấy từ khoảng 2% rack dự phòng.

Kết quả theo bài: giữa 2025, gián đoạn lên tới gần 1.000 lần mỗi 8.000 GPU mỗi ngày; sau một năm giảm 99%. Goodput hơn 85% cho pre-training, MTBI sau sửa firmware hơn 54.000 GPU-giờ. Con số này không tới từ một kỹ thuật mà từ việc **tách từng lần dừng theo root cause và giao chủ cho từng loại**: NVLink signal integrity, memory HBM, NVLink switch, firmware; đội NVIDIA ngồi tại site, Meta lo scheduling và hạ tầng, NVIDIA lo firmware và memory.

**Lỗi im lặng cần phát hiện liên tục.** Chuỗi bài về SDC cho thấy cùng một ý tưởng được mang từ CPU sang accelerator. Năm 2022, Meta kết hợp Fleetscanner (test gắn vào sự kiện bảo trì) với Ripple (test chạy cạnh workload trong production); ripple tìm được khoảng 70% lỗi chung trong 15 ngày, opportunistic cần khoảng 6 tháng ([[meta-2022-silent-errors]]). Năm 2025, với accelerator, Meta ước SDC xảy ra khoảng 1 trên 1.000 thiết bị, và thêm các kỹ thuật riêng cho training: reductive triage (binary search bằng các lần train nhỏ để tìm node lỗi), deterministic training, hyper-checkpointing, gradient clipping chặn NaN lan, shadow node chạy lặp bước train ([[meta-2025-do-tin-cay-phan-cung-ai]]).

**Bảo trì là nguồn gián đoạn có kế hoạch.** Hơn 30 loại maintenance và hơn 50 component cần update ([[meta-2024-maintaining-ai-capacity]]). Maintenance train rút một maintenance domain nhỏ, áp mọi upgrade rồi trả lại; host stack (driver, firmware) đổi dần, còn job stack (container, CUDA) luôn giống nhau trên mọi host; OpsPlanner serialize các thao tác chồng nhau, khoảng một triệu thao tác mỗi ngày. Hai năm sau, firmware và driver được đẩy tới hơn 100.000 GPU trong vài giờ, P90 nâng cấp một pod từ hơn 7 giờ xuống 2 giờ ([[meta-2026-prometheus-gigawatt-supercluster]]).

Xem thêm [[kiem-thu-do-tin-cay]] và [[quan-ly-fleet-va-migrate-code]] cho các mốc tương tự ngoài AI.

## 6. Observability: tìm straggler trước khi tối ưu kernel

Ở quy mô này, việc khó nhất thường không phải sửa mà là **tìm ra GPU nào** đang làm cả job đứng. Năm 2024, Meta phải làm thêm desync debug và flight recorder cho collective ([[meta-2024-genai-infrastructure]]). Năm 2025, Zoomer tự profile training quanh iteration 550–555 (để bắt trạng thái ổn định), gom metric GPU, trace kernel và collective, CPU và host vào một timeline trên hàng nghìn rank, rồi tìm straggler và critical path ([[meta-2025-zoomer]]). Một kết quả theo bài: benchmark 32k GPU nhanh thêm 30% nhờ sửa broadcast.

Theo bài Zoomer, một job phân tán chậm có thể do một rank chậm (sharding lệch hoặc phần cứng) mà metric riêng lẻ không chỉ ra. *Nhận định của wiki:* vì vậy các tool trong nguồn đều đặt các rank cạnh nhau trên một timeline thay vì xem từng máy. Xem [[observability-va-monitoring]].

## 7. Phép tính minh hoạ

*Minh hoạ của wiki, dùng số của Meta trong [[meta-2026-prometheus-gigawatt-supercluster]]; không phải cách Meta tự tính.*

**MTBI theo GPU-giờ đổi ra giờ của một job.** Nếu MTBI là 47.000 GPU-giờ và lỗi rải đều theo GPU, thì một job 32.768 GPU gặp gián đoạn trung bình mỗi 47.000 / 32.768 ≈ 1,4 giờ. Ở mức hơn 54.000 GPU-giờ là khoảng 1,6 giờ; ở mục tiêu khoảng 100.000 GPU-giờ là khoảng 3 giờ. Con số cho thấy vì sao checkpoint phải async và rẻ: nếu mỗi lần ghi checkpoint dừng job vài phút, một khoảng 1,4 giờ không chịu được nhiều lần như vậy. Bài không nêu goodput mất bao nhiêu do checkpoint, nên đây chỉ là trực giác.

**Spare 13% tách thành hai phần.** Job 32.768 GPU chạy 64 GPU mỗi rack thì cần 512 rack. Meta cấp 523 rack (37.656 GPU), tức 11 rack dư, khoảng 2%. Phần còn lại là 8 trên 72 GPU mỗi rack, khoảng 11%. Cộng lại là khoảng 13% như bài nêu. Cách chia này cho thấy ý đồ: phần lớn dự phòng nằm **bên trong** failure domain, nơi thay thế nhanh nhất.

## 8. Bảng chẩn đoán: từ triệu chứng về nguyên nhân

*Tổng hợp của wiki từ các nguồn; mỗi dòng ghi nguồn mô tả triệu chứng đó.*

| Triệu chứng | Nguyên nhân hay gặp trong nguồn | Hướng xử lý đã dùng | Mở đọc |
|---|---|---|---|
| Cluster lớn chạy collective chậm và dao động hơn cluster nhỏ cùng phần cứng | Job đặt không theo topology, traffic leo lên tầng trên | Scheduler theo topology, minimum cut khi chia zone | [[meta-2024-genai-infrastructure]], [[meta-2024-roce-ai-training]] |
| Fabric còn capacity nhưng vài uplink nghẽn | Entropy thấp, ECMP dồn elephant flow vào cùng link | Thêm trường vào hash, nhiều QP, hoặc rải cell hay packet | [[meta-2024-roce-ai-training]], [[meta-2025-disaggregated-scheduled-fabric]] |
| Một link hỏng ở xa làm nghẽn cả spine | Input bandwidth vượt output sau khi mất link | Input Balanced Mode báo các tầng trên giảm theo tỉ lệ | [[meta-2025-disaggregated-scheduled-fabric]] |
| Bước train chậm dù GPU rảnh, I/O p50 vẫn đẹp | Tail của read path: nhiều lần tra metadata, node storage chậm | Gộp metadata, client đọc thẳng, hedged read, cache tầng | [[meta-2026-ai-storage-blueprint]] |
| Job restart liên tục, mỗi lần mất cả rack | Failure domain lớn (NVL72), chờ sửa phần cứng | Spare trong rack, phục hồi theo phạm vi lỗi | [[meta-2026-prometheus-gigawatt-supercluster]] |
| Loss đột ngột thành NaN, hoặc model "tiến bộ" mà chất lượng không lên | Silent data corruption trên một accelerator | Gradient clipping, reductive triage, shadow node | [[meta-2025-do-tin-cay-phan-cung-ai]] |
| Job hỏng sau đợt upgrade dù code không đổi | Khác biệt phần mềm giữa host | Job stack nhất quán trong container, host stack đổi dần qua maintenance train | [[meta-2024-maintaining-ai-capacity]] |
| Không biết job chậm vì đâu | Straggler giữa các rank | So timeline giữa rank, profile sau khi job ổn định | [[meta-2025-zoomer]] |

## 9. Checklist cho hệ thống của bạn

*Của wiki: chuyển bài học của Meta sang hệ thống nhỏ hơn có bước barrier (batch job phân tán, MapReduce, fan-out chờ đủ response). Mỗi dòng ghi nguồn gốc ý tưởng.*

- [ ] Đo **p99 và max** của từng bước trước barrier, không chỉ trung bình; bước chậm nhất là tốc độ của cả job ([[meta-2026-ai-storage-blueprint]]).
- [ ] Đếm số lần tra cứu trên read path của mỗi task; mỗi lần là một cơ hội cho tail ([[meta-2026-ai-storage-blueprint]]).
- [ ] Khi traffic chỉ có ít flow rất lớn, kiểm xem load balancer hay ECMP có thật sự rải đều không ([[meta-2024-roce-ai-training]]).
- [ ] Để bên nhận cấp phép gửi khi bạn kiểm soát cả hai đầu ([[meta-2024-roce-ai-training]], [[meta-2026-metaroce-rdma-transport]]).
- [ ] Đặt task gần dữ liệu và gần nhau theo topology trước khi mua thêm bandwidth ([[meta-2024-genai-infrastructure]]).
- [ ] Viết ra bảng "phạm vi lỗi → cách phục hồi" thay cho một lệnh restart cả job ([[meta-2026-prometheus-gigawatt-supercluster]]).
- [ ] Giữ spare ở gần nơi lỗi xảy ra và đo biên dư bằng phần trăm ([[meta-2026-prometheus-gigawatt-supercluster]]).
- [ ] Tách phần đóng gói theo job (luôn giống nhau) khỏi phần theo host (đổi dần) ([[meta-2024-maintaining-ai-capacity]]).
- [ ] Phân loại từng lần dừng theo root cause và giao chủ, thay vì theo dõi một con số tổng ([[meta-2026-prometheus-gigawatt-supercluster]]).
- [ ] Có ít nhất một tín hiệu bắt được kết quả sai mà không lỗi (checksum, chạy lặp mẫu, phân phối output) ([[meta-2022-silent-errors]], [[meta-2025-do-tin-cay-phan-cung-ai]]).

## 10. Lộ trình đọc

Thứ tự gợi ý của wiki, mỗi chặng trả lời một câu hỏi:

1. **Vì sao training lớn khó?** [[meta-2024-llm-training-at-scale]] → [[meta-2024-genai-infrastructure]]. Hai bài 2024 đặt bài toán: job ít mà lớn, lỗi tăng theo quy mô, dựng cả RoCE lẫn InfiniBand để đo.
2. **Network cho traffic entropy thấp.** [[meta-2024-roce-ai-training]] → [[meta-2025-disaggregated-scheduled-fabric]] → [[meta-2026-metaroce-rdma-transport]]. Đọc theo bảng ở mục 2: ai chọn đường, ai quyết định gửi.
3. **Ra khỏi một toà nhà.** [[meta-2026-prometheus-backend-aggregation]] ↔ [[meta-2025-10x-backbone]]. Khoảng cách, buffer, scale up hay scale out.
4. **Storage và tail.** [[meta-2026-ai-storage-blueprint]]. Đọc cùng [[tach-compute-va-storage]].
5. **Lỗi im lặng.** [[meta-2022-silent-errors]] → [[meta-2025-do-tin-cay-phan-cung-ai]]. Từ CPU sang accelerator.
6. **Vận hành fleet GPU.** [[meta-2024-maintaining-ai-capacity]] → [[meta-2025-zoomer]].
7. **Ghép tất cả lại.** [[meta-2026-prometheus-gigawatt-supercluster]]. Đọc cuối, vì bài này dùng hầu hết các ý ở trên trong một cluster.

## Câu hỏi mở

- Mọi số liệu do chính Meta tự đo; không nguồn nào so RoCE với InfiniBand bằng số, dù bài 2024 nói hai bên tương đương sau khi tinh chỉnh.
- MetaRoCE mới thử ở 64 node. Rate hint từ bên nhận có còn hết incast trong một hai round trip ở quy mô một toà nhà không thì bài chưa trả lời.
- Bài Prometheus không nêu goodput mất bao nhiêu do checkpoint; phép tính ở mục 7 chỉ là trực giác của wiki.
- Receiver-driven admission trong NCCL phụ thuộc tỉ lệ throughput giữa GPU và network (theo bài 2024). Với GB300 800G mỗi GPU thì cơ chế đó còn dùng hay đã nhường cho MetaRoCE: chưa nguồn nào nói.
- Ngoài Meta, wiki chưa có nguồn về training cluster cỡ này để đối chiếu.

## Liên hệ

- Concept: [[nen-tang-ml]] · [[load-shedding-va-backpressure]] · [[tach-compute-va-storage]] · [[kiem-thu-do-tin-cay]] · [[he-thong-do-tre-thap]] · [[observability-va-monitoring]] · [[quan-ly-fleet-va-migrate-code]]
- Công ty: [[meta]] · Lộ trình tổng: [[overview]] (thứ tự đọc 120)

## Nguồn và ghi công

Mọi nguồn là bài trên Engineering at Meta (engineering.fb.com); wiki chỉ dẫn lại ý chính bằng lời của mình. Đọc bài gốc để có đầy đủ ngữ cảnh.

| Năm | Trang wiki | Bài gốc |
|---|---|---|
| 2022 | [[meta-2022-silent-errors]] | [Detecting silent errors in the wild](https://engineering.fb.com/2022/03/17/production-engineering/silent-errors/) |
| 2024 | [[meta-2024-genai-infrastructure]] | [Building Meta's GenAI Infrastructure](https://engineering.fb.com/2024/03/12/data-center-engineering/building-metas-genai-infrastructure/) |
| 2024 | [[meta-2024-llm-training-at-scale]] | [How Meta trains large language models at scale](https://engineering.fb.com/2024/06/12/data-infrastructure/training-large-language-models-at-scale-meta/) |
| 2024 | [[meta-2024-maintaining-ai-capacity]] | [Maintaining large-scale AI capacity at Meta](https://engineering.fb.com/2024/06/12/production-engineering/maintaining-large-scale-ai-capacity-meta/) |
| 2024 | [[meta-2024-roce-ai-training]] | [RoCE networks for distributed AI training at scale](https://engineering.fb.com/2024/08/05/data-center-engineering/roce-network-distributed-ai-training-at-scale/) |
| 2025 | [[meta-2025-do-tin-cay-phan-cung-ai]] | [How Meta keeps its AI hardware reliable](https://engineering.fb.com/2025/07/22/data-infrastructure/how-meta-keeps-its-ai-hardware-reliable/) |
| 2025 | [[meta-2025-10x-backbone]] | [10X Backbone](https://engineering.fb.com/2025/10/16/data-center-engineering/10x-backbone-how-meta-is-scaling-backbone-connectivity-for-ai/) |
| 2025 | [[meta-2025-disaggregated-scheduled-fabric]] | [Disaggregated Scheduled Fabric](https://engineering.fb.com/2025/10/20/data-center-engineering/disaggregated-scheduled-fabric-scaling-metas-ai-journey/) |
| 2025 | [[meta-2025-zoomer]] | [Zoomer](https://engineering.fb.com/2025/11/21/data-infrastructure/zoomer-powering-ai-performance-meta-intelligent-debugging-optimization/) |
| 2026 | [[meta-2026-prometheus-backend-aggregation]] | [Building Prometheus: backend aggregation](https://engineering.fb.com/2026/02/09/data-center-engineering/building-prometheus-how-backend-aggregation-enables-gigawatt-scale-ai-clusters/) |
| 2026 | [[meta-2026-ai-storage-blueprint]] | [Meta's AI Storage Blueprint at Scale](https://engineering.fb.com/2026/07/01/data-infrastructure/metas-ai-storage-blueprint-at-scale/) |
| 2026 | [[meta-2026-metaroce-rdma-transport]] | [MetaRoCE](https://engineering.fb.com/2026/08/24/networking-traffic/metaroce-rdma-transport-ai-ethernet/) |
| 2026 | [[meta-2026-prometheus-gigawatt-supercluster]] | [Inside Prometheus](https://engineering.fb.com/2026/10/19/data-center-engineering/inside-prometheus-meta-gigawatt-scale-supercluster/) |
