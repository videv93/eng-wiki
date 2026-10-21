---
type: "company"
name: "Optiver"
years: "2025–2026"
sources: 6
---
# Optiver

## Mạch tiến hoá
Công ty market making (quyền chọn và nhiều loại tài sản khác) trên nhiều sàn. Theo Optiver, độ dài vòng nghiên cứu là chỉ tiêu cốt lõi; nền tảng nghiên cứu chạy hybrid on-prem và cloud với vị trí chạy quyết định trước để tránh data gravity, và một GraphRunner giữ DAG trong process của researcher (bài 12/2025) [[optiver-2025-research-at-scale]]. Năm 2026 họ phát thay đổi của các bảng cấu hình/giá nhỏ trong Postgres tới hàng nghìn process bằng logical decoding và một tầng fan-out riêng [[optiver-2026-postgres-beyond-storage]], dựng observability cho CI GitHub Actions vì runner gắn phần cứng (FPGA, bare metal) không autoscale được [[optiver-2026-ci-visibility]], và một researcher mảng HFT giải thích vì sao họ chuyển dần từ feature thủ công sang học feature từ dữ liệu sổ lệnh Level 3 [[optiver-2026-market-data-deep-learning]]. Cũng năm 2026, một trưởng nhóm ở Thượng Hải kể stack HFT qua ba thế hệ, từ đồ thị trực quan qua DSL biên dịch tới native end-to-end, với chi phí lặp được coi ngang latency [[optiver-2026-latency-and-iteration]], và đội platform cho agent viết component kết nối sàn mới qua một quy trình nhiều pha có cổng kiểm chứng [[optiver-2026-agentic-sdlc]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2025 | 3. Quy mô lớn | Nền tảng nghiên cứu: hơn 100.000 job feature, hybrid on-prem/cloud với vị trí quyết định trước, catalog dữ liệu chung, GraphRunner định tuyến từng node. | [[optiver-2025-research-at-scale]] |
| 2026 | 3. Quy mô lớn | PG feed: ghi thẳng Postgres, logical decoding plugin tự viết, một slot fan-out tới hàng nghìn subscriber theo bảng, khâu snapshot Repeatable Read với luồng WAL. | [[optiver-2026-postgres-beyond-storage]] |
| 2026 | 3. Quy mô lớn | CI GitHub Actions trên runner bare metal/FPGA: dựng trạng thái từ webhook, p90 queue time, utilisation theo lớp phần cứng, metadata build để đo nâng cấp compiler/OS. | [[optiver-2026-ci-visibility]] |
| 2026 | 4. Điều chỉnh | (Bài của researcher HFT) Từ feature thủ công sang học feature từ dữ liệu Level 3; tín hiệu/nhiễu thấp, không dừng, lấy mẫu không đều, chuỗi dài; inference trong ngân sách latency. | [[optiver-2026-market-data-deep-learning]] |
| 2026 | 4. Điều chỉnh | Stack HFT châu Á qua ba thế hệ: đồ thị trực quan → DSL biên dịch → native end-to-end (năm từng thế hệ không nêu). | [[optiver-2026-latency-and-iteration]] |
| 2026 | 4. Điều chỉnh | Agent viết component quản lý phiên cho sàn mới, chạy theo pha có cổng kiểm chứng; theo Optiver thời gian ra thị trường giảm 75%. | [[optiver-2026-agentic-sdlc]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[ci-va-build-quy-mo-lon]]
- [[coding-agent-trong-engineering]]
- [[event-driven-va-message-queue]]
- [[giao-dich-phan-tan]]
- [[he-thong-do-tre-thap]]
- [[load-test-va-capacity]]
- [[nen-tang-ml]]
- [[nghien-cuu-dinh-luong-va-backtest]]
- [[observability-va-monitoring]]
- [[realtime-va-fan-out]]
