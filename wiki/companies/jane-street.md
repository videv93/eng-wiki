---
type: "company"
name: "Jane Street"
years: "2014–2026"
sources: 17
---
# Jane Street

## Mạch tiến hoá
Công ty giao dịch định lượng và market making, viết gần như mọi thứ bằng OCaml. Blog không kể chiến lược, nhưng kể khá nhiều về hạ tầng quanh chúng. Ở tầng công cụ, từ 2012 họ tự viết build system Jenga; năm 2014 build-bot "không bao giờ làm vỡ build" đã nghẽn tới 24 giờ và được gỡ bằng đầu cơ, gộp batch, đổi quy trình review và release phân cấp [[janestreet-2014-never-break-the-build]]. Jbuilder (2016), vốn chỉ là shim cho người ngoài, thành Dune; sau nhiều năm chạy hai build system, họ chuyển repo 70 triệu dòng sang Dune khi có đội đủ người [[janestreet-2025-build-system-ocaml]]. Ở hot path, năm 2015 họ sửa GC của OCaml để ứng dụng tự lên lịch GC lúc rảnh thay vì pool mọi object, tail latency giảm 3 lần [[janestreet-2015-lower-latency-gc]]; năm 2021 magic-trace dùng Intel Processor Trace để thấy từng lần gọi hàm ở thang nanosecond [[janestreet-2022-magic-trace]]. Ở phía nghiên cứu, môi trường Python cho notebook đi từ Conda dùng chung trên NFS (2018) sang XAR bất biến theo revision [[janestreet-2023-python-xar]]; một monolith tín hiệu từ khoảng 2012 được thay bằng engine feature Flex Model (bắt đầu 2019, live 2022), cùng code cho lịch sử và live, không cấp phát trên hot path [[janestreet-2026-flex-model-feature-engineering]]. Năm 2026 họ tự viết object store Depot và một FUSE server để công cụ cũ đọc được [[janestreet-2026-fuse-storage-backend]], đánh index message bus Aria khi tip recovery làm server lên 100% CPU [[janestreet-2026-message-bus-indexing]], lần ra sáu bug (cả glibc) sau các lần bảo trì network làm relay Kafka sập [[janestreet-2026-network-maintenance-6-bugs]], và thử model sinh dữ liệu sổ lệnh trong một dự án thực tập [[janestreet-2026-diffusion-market-data]]. Các bài cũ hơn cho thấy cùng một thói quen đo kỹ trước khi đổi: năm 2018 một researcher kể cách xáo trộn tập huấn luyện lớn hơn RAM bằng hai lượt tuần tự [[janestreet-2018-shuffle-big-dataset]]; năm 2020 họ chuyển allocator sang best-fit sau khi so cả đường cong không gian–thời gian [[janestreet-2020-memory-allocator-showdown]] và đưa profile bộ nhớ lấy mẫu Memtrace vào production [[janestreet-2020-memtrace]]. Năm 2025 nhánh compiler production được đặt tên OxCaml [[janestreet-2025-introducing-oxcaml]], và tới 2026 mode của nó được dùng để cầu nối Python giải phóng data frame đúng lúc [[janestreet-2026-oxcaml-refcount-python]]. Cũng năm 2025, một bug giao thức trong kernel làm hệ dữ liệu giao dịch Gord thỉnh thoảng nhận lỗi quyền trên NFS [[janestreet-2025-higgs-bugson-linux-kernel]], và Aria thêm Antithesis vào bộ test vốn đã dày [[janestreet-2025-tested-to-battle-tested]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2012→2025 | 4. Điều chỉnh | Build system: Jenga (2012) → Jbuilder (2016) thành Dune ngoài cộng đồng → chuyển repo 70 triệu dòng OCaml sang Dune; build gần như toàn cache nhanh 2–3 lần (bài 1/2025). | [[janestreet-2025-build-system-ocaml]] |
| 2012→2022 | 4. Điều chỉnh | Monolith tín hiệu (khoảng 2012, file 17k dòng) → Flex Model: bắt đầu 2019 ở Hồng Kông, live 2022 với một chiến lược; handler + eval, planner, `[@zero_alloc]`, OxCaml giảm tail latency khoảng 25% (bài 10/2026). | [[janestreet-2026-flex-model-feature-engineering]] |
| 2014 | 2. Tăng trưởng | Build-bot test trước khi tích hợp nghẽn tới 24 giờ (build cả cây trên 2 giờ): đầu cơ, gộp batch, Jenga incremental, review trước khi tích hợp (hàng trăm → 30–40 request/tuần), release phân cấp trong Iron. | [[janestreet-2014-never-break-the-build]] |
| 2015 | 3. Quy mô lớn | GC OCaml low latency cùng Damien Doligez: aging, incremental hơn, tách major slice khỏi minor GC, ứng dụng tự lên lịch GC lúc rảnh; tail latency giảm 3 lần. | [[janestreet-2015-lower-latency-gc]] |
| 2018 | 4. Điều chỉnh | Python cho notebook: Conda dùng chung trên NFS (khởi động vài phút) → XAR một file, liên kết tĩnh thư viện nội bộ + binding OCaml, tag nightly/stable, code core/leaf (bài 4/2023). | [[janestreet-2023-python-xar]] |
| 2018 | 3. Quy mô lớn | Xáo trộn tập huấn luyện lớn hơn RAM (220 triệu mẫu) bằng hai lượt tuần tự gộp vào tiền xử lý: khoảng một ngày thay vì khoảng 2,75 năm nếu đọc ngẫu nhiên. | [[janestreet-2018-shuffle-big-dataset]] |
| 2020 | 3. Quy mô lớn | Chuyển allocator OCaml next-fit → best-fit; so bằng đường cong không gian–thời gian khi quét `space_overhead`, đo bằng RSS. | [[janestreet-2020-memory-allocator-showdown]] |
| 2020 | 3. Quy mô lớn | Memtrace: profile bộ nhớ lấy mẫu (OCaml 4.11) chạy được trong production, thay Spacetime ghi mọi lần cấp phát. | [[janestreet-2020-memtrace]] |
| 2021 | 3. Quy mô lớn | magic-trace: Intel Processor Trace chụp 10 ms trước một hàm, attach bằng hardware breakpoint, xem từng lần gọi ở thang ns; tìm regression 100 ns do mất inline (bài 1/2022). | [[janestreet-2022-magic-trace]] |
| 2025 | 4. Điều chỉnh | Đặt tên OxCaml cho nhánh compiler production: tập cha của OCaml, phần mở rộng hiệu năng không hứa ổn định, hướng về upstream. | [[janestreet-2025-introducing-oxcaml]] |
| 2025 | 3. Quy mô lớn | Bug kernel NFS/Kerberos làm hệ dữ liệu giao dịch Gord thỉnh thoảng nhận `-EACCES`; tái hiện bằng FUSE + bpftrace, hai bản vá vào Linux 6.16. | [[janestreet-2025-higgs-bugson-linux-kernel]] |
| 2025 | 3. Quy mô lớn | Thêm Antithesis cho Aria bên cạnh network mô phỏng, fuzz, chaos; bắt bug trả dữ liệu hỏng khi phục vụ client vùng khác sau restart từ snapshot. | [[janestreet-2025-tested-to-battle-tested]] |
| 2026 | 3. Quy mô lớn | Aria (message bus, nhiều TB/ngày): index theo topic partition + block pool cho tip recovery, chia subtree store theo khối lượng topic; CPU giảm 30% ở staging. | [[janestreet-2026-message-bus-indexing]] |
| 2026 | 3. Quy mô lớn | Bảo trì network 4–7/2026 làm lộ sáu bug quanh relay Kafka (glibc res_init, rò socket, timeout Async không bao DNS từ 2012, retry không huỷ, lookup trùng, giới hạn FD giảm 8 lần); thundering herd 474.033 kết nối. | [[janestreet-2026-network-maintenance-6-bugs]] |
| 2026 | 3. Quy mô lớn | Object store Depot thay Isilon/VAST cho nghiên cứu; FUSE server chỉ đọc tự cài giao thức bằng OCaml, bỏ copy buffer: 30 MiB/s → 1,3 GiB/s. | [[janestreet-2026-fuse-storage-backend]] |
| 2026 | 4. Điều chỉnh | (Dự án thực tập nghiên cứu) Model sinh sự kiện sổ lệnh bằng autoregressive diffusion trên bốn năm cổ phiếu Mỹ; flow matching thay DDPM, atom smoothing; chưa đủ chính xác. | [[janestreet-2026-diffusion-market-data]] |
| 2026 | 4. Điều chỉnh | Mode `local`/`unique` của OxCaml cho cầu nối PyOCaml: object Python lớn được giải phóng ngay thay vì chờ GC của OCaml. | [[janestreet-2026-oxcaml-refcount-python]] |

## Concept liên quan
- [[ci-va-build-quy-mo-lon]]
- [[deploy-va-release-an-toan]]
- [[dns-va-network]]
- [[doi-ngon-ngu-va-runtime]]
- [[event-driven-va-message-queue]]
- [[he-thong-do-tre-thap]]
- [[hot-partition-va-thundering-herd]]
- [[kiem-thu-do-tin-cay]]
- [[nen-tang-ml]]
- [[nghien-cuu-dinh-luong-va-backtest]]
- [[observability-va-monitoring]]
- [[pipeline-du-lieu-va-analytics]]
- [[quan-ly-fleet-va-migrate-code]]
- [[su-co-va-postmortem]]
- [[tach-compute-va-storage]]
- [[timeout-va-tail-latency]]
- [[xac-thuc-va-phan-quyen]]
