---
type: concept
name: Hệ thống low latency
sources: [lmax-2011-lmax-architecture, janestreet-2015-lower-latency-gc, janestreet-2026-flex-model-feature-engineering, janestreet-2022-magic-trace, hrt-2022-huge-pages-phan-1, hrt-2022-huge-pages-phan-2, janestreet-2026-message-bus-indexing, optiver-2026-market-data-deep-learning, hrt-2021-verify-custom-hardware, hrt-2026-systemverilog-language-server, janestreet-2025-introducing-oxcaml, optiver-2026-latency-and-iteration, meta-2020-quic, meta-2025-llm-inference-parallelism, meta-2026-metaroce-rdma-transport, meta-2011-doppler-internet-radar, meta-2018-dns-over-tls, meta-2019-copa, meta-2022-cloud-gaming-infrastructure, meta-2023-av1-reels, meta-2024-simple-precision-time-protocol-sptp-meta, meta-2024-optimizing-rtc-bandwidth-estimation-machine-learning, meta-2025-enhancing-hdr-on-instagram-for-ios-with-dolby-vision, meta-2026-rrcclx-innovating-gpu-communications-amd-platforms-meta, meta-2026-adopting-av1-for-real-time-communication-rtc-meta, meta-2026-intelligent-delivery, meta-2026-f3-lightning, uber-2016-geofence-go, grab-2020-pharos, cloudflare-2020-bloom-filter-cham, allegro-2024-kafka-tail-latency-ebpf, bytedance-2021-kitex-netpoll-serialization, alibaba-2018-slb-dpdk, uber-2022-dynamic-subsetting, zalando-2026-client-side-load-balancing, uber-2019-quic, dropbox-2023-http3-search, linkedin-2013-numa-zone-reclaim, linkedin-2015-p99-microburst]
---
# Hệ thống low latency

## Bài toán
Ở sàn giao dịch và công ty market making, mỗi giao dịch làm thay đổi thị trường cho giao dịch sau, và ai phản ứng chậm hơn thì thua. Yêu cầu không chỉ là latency trung bình thấp mà **latency ổn định ở đuôi**, ở thang micro giây tới nanosecond, kể cả trong những đợt dồn hàng trăm giao dịch trong một micro giây [[lmax-2011-lmax-architecture]]. Ở thang đó, những thứ thường bị bỏ qua thành chi phí chính:
- **Phối hợp giữa các thread:** lock, queue, context switch vào kernel làm mất cache.
- **Bộ nhớ:** GC pause, cấp phát trên hot path, trượt TLB, dịch địa chỉ.
- **Nhánh và cache CPU:** nhánh phụ thuộc dữ liệu thị trường gần như ngẫu nhiên, CPU đoán sai.
- **Đo lường:** profiler lấy mẫu mỗi 250 µs không thấy được sự kiện dài vài trăm nanosecond.

Trang này gom cách các công ty giao dịch thiết kế và đo hot path. Latency ở hệ web thông thường (cache, fan-out, batching) ở [[cache-va-invalidation]], [[batching-va-round-trip]]; GC và đổi runtime nói chung ở [[doi-ngon-ngu-va-runtime]]; hạ tầng nghiên cứu phía sau chiến lược ở [[nghien-cuu-dinh-luong-va-backtest]].

## Diễn tiến theo thời gian
- **2011 · LMAX:** (theo LMAX qua lời kể của Martin Fowler) loại bỏ DB giao dịch trung tâm theo kinh nghiệm Betfair; prototype actor model/SEDA cho thấy CPU tốn nhiều thời gian quản lý queue hơn chạy logic. Kết quả: toàn bộ logic nghiệp vụ **trên một thread trong RAM**, 6 triệu lệnh/giây; độ bền bằng event sourcing (snapshot đêm, ba bản xử lý song song, chuyển trong micro giây); I/O quanh nó qua **Disruptor**, ring buffer không lock theo nguyên tắc một vị trí bộ nhớ chỉ một core ghi ("mechanical sympathy"). Theo LMAX, viết test hiệu năng có ý nghĩa khó hơn viết code production. [[lmax-2011-lmax-architecture]]
- **2011 · Facebook:** Doppler join log đo phía client với log DNS server qua hostname ngẫu nhiên để có latency theo resolver, làm nền cho DNS load balancing theo network latency thay vì khoảng cách địa lý. [[meta-2011-doppler-internet-radar]]
- **2013 · LinkedIn:** tắt zone reclaim và Transparent HugePages cho database trong RAM, query chậm còn một phần tư. [[linkedin-2013-numa-zone-reclaim]]
- **2015 · Jane Street:** thay vì pool mọi object, sửa GC của OCaml cùng tác giả của nó: aging, incremental hơn, tách major slice khỏi minor GC, kế toán công việc làm mượt, để **ứng dụng tự lên lịch GC vào lúc rảnh**. Tail latency giảm 3 lần trên một ứng dụng production gần như chưa tune. [[janestreet-2015-lower-latency-gc]]
- **2015 · LinkedIn:** tách traffic nhỏ và traffic nặng ra hai NIC để request có sẵn trong cache không phải chờ. [[linkedin-2015-p99-microburst]]
- **2016 · Uber:** geofence giữ mọi vùng trong RAM của từng máy; index mới dựng riêng rồi tráo dưới read-write lock, p99 dưới 50 ms. [[uber-2016-geofence-go]]
- **2018 · Facebook:** DNS over TLS giữ latency p99 ngang UDP nhờ tái dùng kết nối và TLS session resumption; chưa dùng resumption thì latency từ p95 trở lên bị ảnh hưởng. [[meta-2018-dns-over-tls]]
- **2018 · Alibaba:** giữ hai chiều của một kết nối trên cùng CPU nên không cần lock: 39 Mpps so với 10 Mpps trong kernel. [[alibaba-2018-slb-dpdk]]
- **2019→2026 · Jane Street:** engine feature Flex Model tạo mọi cấu trúc dữ liệu lúc khởi động, hot path chỉ đọc/ghi bộ nhớ cấp sẵn, `[@zero_alloc]` do compiler kiểm và test fail nếu cấp phát; bỏ cutoff vì nhánh phụ thuộc dữ liệu thị trường đoán kém; float unboxed nhờ OxCaml giảm tail latency khoảng 25% trong một lần replay. [[janestreet-2026-flex-model-feature-engineering]]
- **2019 · Facebook:** COPA (congestion control dựa trên delay, chạy trên QUIC ở userspace) cho Facebook Live Android: so với CUBIC, RTT application P90 giảm 27% (5,4 giây còn 3,9 giây) và goodput P50 tăng 16,3%; 10% user cuối retransmit nhiều hơn, nghi network policing. [[meta-2019-copa]]
- **2019 · Uber:** QUIC thay TCP trong app, tail latency bớt 10–30%. [[uber-2019-quic]]
- **2020 · Facebook:** QUIC/HTTP/3 (implementation mvfst) tránh head-of-line blocking của TCP; với request GraphQL động trong app Facebook tail latency −20%, lỗi −6% so với HTTP/2; lúc viết hơn 75% traffic internet dùng QUIC. [[meta-2020-quic]]
- **2020 · Grab:** Pharos giữ đồ thị đường và tài xế trong RAM; query chụp gốc cây nên không chờ ghi, p99 50 ms cho tìm kiếm. [[grab-2020-pharos]]
- **2020 · Cloudflare:** một lệnh đọc bộ nhớ chiếm phần lớn CPU; giảm số lần đọc ngẫu nhiên có lợi hơn giảm dung lượng. [[cloudflare-2020-bloom-filter-cham]]
- **2021 · Jane Street:** sampling profiler vô dụng với hệ phản hồi dưới 250 µs; magic-trace dùng Intel Processor Trace chụp 10 ms trước một hàm được chọn, attach bằng hardware breakpoint, xem từng lần gọi hàm ở thang nanosecond. Tìm ra regression 100 ns do một hàm thôi được inline. [[janestreet-2022-magic-trace]]
- **2021 · HRT:** kiểm chứng FPGA bằng co-simulation: cocotb (Python) + Verilator thay testbench Verilog/UVM, dùng lại code C++/Python vốn nói chuyện với sàn; không vướng license nên mỗi developer chạy hàng nghìn mô phỏng; cùng test chạy được trên FPGA thật trong lab [[hrt-2021-verify-custom-hardware]]. Năm 2026 thêm slang-server (language server SystemVerilog, indexer nhanh khoảng 10 lần nhờ bỏ lock dùng chung và intern đường dẫn) và cùng test chạy trên Verilator lẫn simulator thương mại [[hrt-2026-systemverilog-language-server]].
- **2021 · ByteDance:** chủ động nhường goroutine trước khi chờ `epoll_wait`: TP99 giảm 64%. [[bytedance-2021-kitex-netpoll-serialization]]
- **2022 · HRT:** với trang 4 KiB, TLB khoảng 2.000 entry chỉ phủ khoảng 8 MiB; trang 2 MiB phủ khoảng 4 GiB. Benchmark truy cập ngẫu nhiên nhanh 4,5 lần [[hrt-2022-huge-pages-phan-1]]. Nhưng THP gây spike khi OS dồn hay tách trang; hugetlbfs hết pool thì process nhận SIGBUS (nguy hiểm với `fork()`); L1 dTLB có ít entry cho trang 2 MiB hơn trang 4 KiB nên có khi giữ vài trang nóng ở 4 KiB. Phải benchmark từng workload. [[hrt-2022-huge-pages-phan-2]]
- **2022 · Meta:** cloud gaming đặt GPU ở edge site gần người chơi, encode bằng GPU để frame không rời GPU memory, stream bằng WebRTC/SRTP; theo bài, edge gần giảm latency nhiều hơn chuyển pipeline sang GPU. [[meta-2022-cloud-gaming-infrastructure]]
- **2022 · Uber:** cỡ subset tự tính theo traffic; 17 trong 36 service khó nhất giảm hơn 10% CPU p99. [[uber-2022-dynamic-subsetting]]
- **2022→2023 · Dropbox:** HTTP/3 cho search, p95 bớt 146 ms còn p50 bớt chưa tới 6 ms. [[dropbox-2023-http3-search]]
- **2023 · Meta:** AV1 cho Reels: encode ABR hai giai đoạn (hardware AVC lúc upload, software AV1 khi watch time vượt ngưỡng), decode client bằng dav1d; iPhone tuần đầu giảm bit rate 12% và FB-MOS tăng khoảng 0,6. [[meta-2023-av1-reels]]
- **2024 · Meta:** SPTP: bỏ subscription và state của PTP unicast, chỉ 3 packet do client điều khiển; trên một time appliance giảm hơn 40% CPU, 70% memory, 50% network mà không giảm độ chính xác; client đối chiếu nhiều nguồn bằng clock ensemble. [[meta-2024-simple-precision-time-protocol-sptp-meta]]
- **2024 · Meta:** Thay luật tune tay của bandwidth estimation (GCC) bằng model ML nhận diện loại network (loss ngẫu nhiên hay congestion) và dự đoán congestion 4 giây tới, tham số tune offline bằng simulation; A/B test giảm connection drop và video freeze. [[meta-2024-optimizing-rtc-bandwidth-estimation-machine-learning]]
- **2024 · Allegro:** P999 3 giây của Kafka đến từ journal commit của ext4 giữ lock log; chuyển sang XFS, request vượt 65 ms giảm 82%. [[allegro-2024-kafka-tail-latency-ebpf]]
- **2025 · Jane Street:** OxCaml, nhánh compiler production, đưa layout bộ nhớ, SIMD và kiểm soát cấp phát vào type system, chỉ tốn phức tạp ở chỗ dùng. [[janestreet-2025-introducing-oxcaml]]
- **2025 · Meta:** mục tiêu token đầu dưới 350 ms, mỗi token sau dưới 25 ms; allreduce chiếm tới 30% latency nên DDA flat cho message nhỏ, DDA tree cho message lớn hơn; trên MI300X nhanh hơn RCCL 10–50% ở decode. [[meta-2025-llm-inference-parallelism]]
- **2025 · Meta:** Dolby Vision và amve cho Instagram iOS: mang metadata trong AV1 profile 10 (FFmpeg, dav1d, Shaka sửa cùng community), tự trích ở client; A/B test đầu thua vì thêm 100 kbps, bản nén 25 kbps thì thắng, từ 6/2025 mọi AV1 từ HDR iPhone có metadata. [[meta-2025-enhancing-hdr-on-instagram-for-ios-with-dolby-vision]]
- **2026 · Jane Street:** message bus Aria (state machine replication, nhiều TB/ngày): lọc tip bằng quét tuyến tính thân thiện cache từng đủ, tới khi server lên 100% CPU vì nhiều client recovery cùng lúc. Index theo topic partition + block pool dùng chung giảm 30% CPU; server chưa có index vẫn có tail latency vài giây. [[janestreet-2026-message-bus-indexing]]
- **2026 · Optiver:** model deep learning cho HFT vẫn phải nằm trong ngân sách latency production; có thể cần phần cứng inference riêng thiết kế cùng kỹ sư FPGA. [[optiver-2026-market-data-deep-learning]]
- **2026 · Optiver (năm từng thế hệ không nêu):** stack HFT ở châu Á qua ba thế hệ: đồ thị trực quan (dễ đọc, latency không cạnh tranh) → định giá bằng ngôn ngữ cấp cao biên dịch thành code nhanh (mở đường cho ML, nhưng compiler thành bottleneck và ranh giới tổ chức) → native end-to-end với abstraction gần như không tốn runtime. Theo Optiver, chi phí lặp là đầu vào thiết kế ngang latency, và mô phỏng phải trung thực với production. [[optiver-2026-latency-and-iteration]]
- **2026 · Meta:** MetaRoCE: transport RDMA rải packet qua nhiều path, mỗi packet mang địa chỉ đích nên ghi thẳng vào memory không cần reorder buffer, SACK 256 bit theo path để gửi lại đúng packet mất; fabric chỉ cần ECN và ECMP, không PFC. Theo Meta, trên 64 node giữ khoảng 86% throughput khi mất 1% gói. [[meta-2026-metaroce-rdma-transport]]
- **2026 · Meta:** RCCLX cho GPU AMD: DDA đọc trực tiếp memory giữa các rank để AllReduce message nhỏ nhanh hơn RCCL 10–50% ở decode (MI300X); low-precision collective FP8 nén 4:1, giảm latency 9–10% với lệch khoảng 0,3% trên GSM8K. [[meta-2026-rrcclx-innovating-gpu-communications-amd-platforms-meta]]
- **2026 · Meta:** AV1 cho RTC: encoder low-complexity ngang H.264, dav1d, device eligibility bằng model ML (rtc_score), đổi preset hoặc quay về H.264 theo latency và pin, rate control giữ VBV delay dưới khoảng 200 ms, temporal layer và LTR chống mất packet. [[meta-2026-adopting-av1-for-real-time-communication-rtc-meta]]
- **2026 · Meta:** Intelligent Delivery: dự đoán lợi ích biên của compute theo request, dịch traffic giữa region, gán workload cho hardware, cắt việc trên host theo tail-latency SLO. [[meta-2026-intelligent-delivery]]
- **2026 · Meta:** F3 Lightning: mỗi feature release riêng, gộp execution plan và buffer lúc khởi động; lên production nhanh hơn khoảng 3,6 lần, chi phí compute không tăng. [[meta-2026-f3-lightning]]
- **2026 · Zalando:** batch chờ lời gọi chậm nhất trong một trăm, nên bỏ chặng load balancer chung ở giữa. [[zalando-2026-client-side-load-balancing]]

## Các lựa chọn và đánh đổi

| Trục | Lựa chọn | Ví dụ | Đánh đổi |
|---|---|---|---|
| Concurrency | Nhiều thread + queue (actor, SEDA) | LMAX prototype trước 2011 | Dễ nghĩ; tranh chấp ghi trên queue, mất cache |
| | Một thread nghiệp vụ + ring buffer một-người-ghi | LMAX 2011 | Không lock, warm cache; không được gọi dịch vụ ngoài, không rollback tự động |
| Bộ nhớ | Pool mọi object, không cấp phát | (Jane Street mô tả là cách thường làm) | Không GC pause; code khó viết, khó suy luận |
| | Sửa GC để ứng dụng tự lên lịch | Jane Street 2015 | Vẫn cấp phát được; phải sửa runtime |
| | Cấp phát hết lúc khởi động, compiler kiểm zero-alloc | Jane Street Flex Model | Hot path sạch; đồ thị không đổi được khi chạy |
| | Huge page (THP hay hugetlbfs) | HRT 2022 | Ít trượt TLB; spike khi dồn trang, SIGBUS khi hết pool |
| Đo | Sampling profiler | (HRT, Jane Street: không đủ) | Rẻ, tổng quan; mù với sự kiện ngắn và hiếm |
| | Trace phần cứng quanh một sự kiện | Jane Street magic-trace 2021 | Thấy từng lần gọi hàm; cần CPU Intel đời mới, dữ liệu khoảng 1 GB/s |
| Độ bền | DB trên hot path | Betfair (theo LMAX) | Quen thuộc; latency và tranh chấp |
| | Event sourcing + snapshot + bản sao chạy song song | LMAX 2011 | Không I/O trên hot path, replay để debug; working set phải vừa RAM |

## Quy tắc rút ra
1. **Đo trước, suy luận sau:** LMAX loại actor model nhờ prototype và benchmark; HRT bắt benchmark từng workload trước khi bật huge page. [[lmax-2011-lmax-architecture]] [[hrt-2022-huge-pages-phan-2]]
2. **Bớt phối hợp trước khi thêm song song:** một thread không phải phối hợp có thể nhanh hơn nhiều thread phải phối hợp; mỗi vị trí bộ nhớ chỉ nên có một người ghi. [[lmax-2011-lmax-architecture]]
3. **Đưa mọi chi phí bất định ra khỏi hot path:** cấp phát lúc khởi động, GC vào lúc rảnh, I/O ở thread khác. [[janestreet-2015-lower-latency-gc]] [[janestreet-2026-flex-model-feature-engineering]]
4. **Nhánh phụ thuộc dữ liệu thị trường đắt;** đôi khi chạy hết kế hoạch không cutoff lại nhanh hơn và dễ suy luận hơn. [[janestreet-2026-flex-model-feature-engineering]]
5. **Công cụ đo phải cùng thang với vấn đề:** latency dưới micro giây cần trace đầy đủ một cửa sổ ngắn, không cần thống kê lấy mẫu. [[janestreet-2022-magic-trace]]
6. **Tối ưu ở tầng OS đổi nguồn latency này lấy nguồn khác;** đo phân phối đuôi, không chỉ trung bình. [[hrt-2022-huge-pages-phan-2]]
7. **Chi phí lặp là đầu vào thiết kế ngang latency:** stack dễ thử nghiệm mọc tầng, stack tối giản làm chậm nghiên cứu; tầng biên dịch/DSL tách người viết logic khỏi runtime nhưng chính nó thành sản phẩm phải nuôi. [[optiver-2026-latency-and-iteration]]
8. **Kiểm soát hiệu năng phải an toàn và chỉ tốn ở chỗ dùng:** đưa layout, cấp phát vào type system thay vì bắt cả codebase viết kiểu hệ thống. [[janestreet-2025-introducing-oxcaml]]
9. **Hot path bằng phần cứng cần công cụ như phần mềm:** test bằng ngôn ngữ chung, simulator mở để CI song song, cùng test chạy trên mô phỏng lẫn thiết bị thật. [[hrt-2021-verify-custom-hardware]] [[hrt-2026-systemverilog-language-server]]

## Câu hỏi mở
- **FPGA và kernel bypass:** các blog chỉ nhắc (Optiver nói inference có thể cần FPGA, Jane Street có Hardcaml) mà không kể kiến trúc; chưa có nguồn mô tả đường đi một gói tin từ NIC tới lệnh gửi sàn. HRT 2021/2026 kể cách *kiểm chứng* và *công cụ* cho FPGA/ASIC ([[hrt-2021-verify-custom-hardware]], [[hrt-2026-systemverilog-language-server]]), không kể thiết kế.
- **Ba thế hệ stack của Optiver** ([[optiver-2026-latency-and-iteration]]) không có năm, số latency hay số kết quả; chưa có nguồn thứ hai kể việc viết lại stack giao dịch từ DSL biên dịch sang native.
- **Một thread hay nhiều:** LMAX 2011 chọn một thread cho logic nghiệp vụ; các nguồn 2020s (Jane Street, HRT) không nói rõ mô hình thread của hệ giao dịch live, nên chưa biết kết luận của LMAX còn đúng tới đâu.
- **Huge page cho code:** HRT 2022 liệt kê cách chạy code từ huge page nhưng cảnh báo hỏng công cụ debug và mất chia sẻ trang; chưa có số liệu production.
- Liên hệ: [[nghien-cuu-dinh-luong-va-backtest]] (phía nghiên cứu), [[doi-ngon-ngu-va-runtime]] (GC, runtime), [[event-driven-va-message-queue]] (log, state machine replication), [[failover-va-replica]] (bản sao chạy song song), [[observability-va-monitoring]].
- Liên hệ: [[timeout-va-tail-latency]] (tail latency ở hệ web và database).
