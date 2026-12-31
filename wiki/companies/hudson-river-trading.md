---
type: "company"
name: "Hudson River Trading"
years: "2021–2026"
sources: 15
---
# Hudson River Trading

## Mạch tiến hoá
Công ty giao dịch thuật toán (HRT), phần lớn hạ tầng on-premises, nhiều site trên thế giới. Năm 2021 họ scale Prometheus bằng shard chỉ ingest cộng query node đọc remote, vì federation mất khả năng tổng hợp ad-hoc trên cả cluster nghiên cứu [[hrt-2021-scaling-prometheus]]; tới 2025 giám sát chạy trên VictoriaMetrics với hàng nghìn alert, được viết lại bằng một DSL Python có kiểu [[hrt-2025-heraclesql-alerts]]. Ở hot path, năm 2022 họ giải thích huge page và TLB cùng các bẫy của THP và hugetlbfs [[hrt-2022-huge-pages-phan-1]] [[hrt-2022-huge-pages-phan-2]]. Về nghiên cứu, các researcher viết về cách chọn dữ liệu (tránh lookahead, dữ liệu đã "priced in") [[hrt-2022-how-hrt-thinks-about-data]], về việc paper ML hiếm khi áp dụng thẳng và backtest dễ tự lừa ở miền nhiễu cao [[hrt-2022-ml-benchmarks-trading]], và về factor model làm khung đo rủi ro và quy PnL [[hrt-2023-modeling-equities-returns]]. Hạ tầng phía sau thì đổi mạnh: fork CPython với lazy import từ hackathon 2023 tới mặc định toàn công ty 2025 [[hrt-2025-python-fork-lazy-imports]], filesystem Blobby tự xây cho hàng trăm PB thay Lustre/NFS/appliance [[hrt-2025-distributed-filesystem-research]], và năm 2026 quy bandwidth WAN giữa các site cho từng workflow bằng eBPF [[hrt-2026-research-bandwidth]]. Ở phía phần cứng, năm 2021 họ kiểm chứng FPGA bằng cocotb và Verilator để test viết bằng Python và không bị license giới hạn [[hrt-2021-verify-custom-hardware]]; năm 2026 thêm language server SystemVerilog open source [[hrt-2026-systemverilog-language-server]]. Codebase Python được gỡ tangle bằng dependency graph và luật trong CI năm 2023 [[hrt-2023-dependency-graph-python]], rồi dựa vào type annotation để đổi logic dùng chung an toàn [[hrt-2024-python-type-annotations]]. Năm 2025, GUI vận hành dùng SharedWorker để nhiều tab chia nhau một lần nạp dữ liệu [[hrt-2025-hrtworker-sharedworker]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2021 | 3. Quy mô lớn | Prometheus: shard chỉ ingest + query node remote read, recording rule theo shard, HA qua Consul, remote read đồng thời lên upstream; khoảng 150 triệu series. | [[hrt-2021-scaling-prometheus]] |
| 2021 | 3. Quy mô lớn | Kiểm chứng FPGA bằng co-simulation cocotb + Verilator: dùng lại code C++/Python, hàng nghìn mô phỏng mỗi developer, cùng test chạy trong lab. | [[hrt-2021-verify-custom-hardware]] |
| 2022 | 2. Tăng trưởng | (Bài quan điểm) Heuristic chọn dataset cho chiến lược: liên quan, độc nhất, tránh lookahead, cỡ mẫu/nhiễu; market data, alternative data, biến đổi dữ liệu. | [[hrt-2022-how-hrt-thinks-about-data]] |
| 2022 | 3. Quy mô lớn | (Bài quan điểm, HRT AI Lab) Đánh giá paper ML theo đơn giản/tái lập/tổng quát; backtest chuẩn hoá nội bộ, dễ tự lừa ở miền tín hiệu/nhiễu thấp. | [[hrt-2022-ml-benchmarks-trading]] |
| 2022 | 3. Quy mô lớn | Huge page phần 1: TLB 4 KiB phủ khoảng 8 MiB, 2 MiB phủ khoảng 4 GiB; truy cập ngẫu nhiên nhanh 4,5 lần. | [[hrt-2022-huge-pages-phan-1]] |
| 2022 | 3. Quy mô lớn | Huge page phần 2: THP always/madvise, hugetlbfs và SIGBUS sau fork, allocator, code trên huge page, cấu trúc iTLB/dTLB. | [[hrt-2022-huge-pages-phan-2]] |
| 2023 | 3. Quy mô lớn | (Bài giảng) Factor model: hiệp phương sai m×n thay n², tối ưu Sharpe, alpha song song/trực giao, quy PnL theo tilt và timing. | [[hrt-2023-modeling-equities-returns]] |
| 2023→2025 | 4. Điều chỉnh | Fork CPython + lazy import (từ Cinder): hackathon Q1/2023, khoảng 50% monorepo Q2/2024, gộp vào nâng cấp 3.12, mặc định toàn công ty Q2/2025 (bài 8/2025). | [[hrt-2025-python-fork-lazy-imports]] |
| 2023 | 4. Điều chỉnh | Codebase Python nghiên cứu bị tangle (import trên 30 s): Tangle Tools dựng dependency graph, max-flow chỉ chỗ cắt, refactor bằng libcst, luật phụ thuộc trong CI. | [[hrt-2023-dependency-graph-python]] |
| 2024 | 4. Điều chỉnh | Type annotation + mypy cho logic nghiệp vụ dùng chung (lịch thị trường): đổi API thì type checker chỉ ra chỗ gọi bị ảnh hưởng. | [[hrt-2024-python-type-annotations]] |
| 2025 | 3. Quy mô lớn | Blobby: filesystem phân tán tự xây (append-only, erasure coding 6+3, copyset, FoundationDB metadata sau proxy, prober) thay Lustre/NFS/appliance. | [[hrt-2025-distributed-filesystem-research]] |
| 2025 | 3. Quy mô lớn | HeraclesQL: DSL Python sinh MetricsQL cho hàng nghìn alert trên VictoriaMetrics; meta-alert absent() tự sinh từ AST; đã open source. | [[hrt-2025-heraclesql-alerts]] |
| 2025 | 3. Quy mô lớn | HRTWorker bọc SharedWorker để nhiều tab GUI vận hành dùng chung một lần nạp dữ liệu realtime. | [[hrt-2025-hrtworker-sharedworker]] |
| 2026 | 3. Quy mô lớn | Bandwidth WAN giữa các site: eBPF (tcp_recvmsg, NFS) + log DupeDog/Cashy + bộ đếm switch để quy byte cho từng workflow; thủ phạm là job đọc thẳng filer xa. | [[hrt-2026-research-bandwidth]] |
| 2026 | 4. Điều chỉnh | slang-server: language server SystemVerilog open source, indexer nhanh khoảng 10 lần; cùng test chạy trên Verilator và simulator thương mại. | [[hrt-2026-systemverilog-language-server]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[ci-va-build-quy-mo-lon]]
- [[doi-ngon-ngu-va-runtime]]
- [[he-thong-do-tre-thap]]
- [[kiem-thu-do-tin-cay]]
- [[kien-truc-frontend]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nghien-cuu-dinh-luong-va-backtest]]
- [[object-storage-va-file-system]]
- [[observability-va-monitoring]]
- [[quan-ly-fleet-va-migrate-code]]
- [[realtime-va-fan-out]]
- [[tach-compute-va-storage]]
