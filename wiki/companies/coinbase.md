---
type: "company"
name: "Coinbase"
years: "2018–2026"
sources: 6
---
# Coinbase

## Mạch tiến hoá
Năm 2026, mất một AZ của AWS us-east-1 (hỏng hệ làm lạnh) biến thành khoảng 8 giờ gián đoạn: matching engine Raft dồn trong một placement group mất quorum mà không có failover tự động, còn Kafka managed (MSK) không bầu lại leader được [[coinbase-2026-postmortem-thang-5]]. Tháng 7/2026, một thay đổi cấu hình trùng tên resource làm sập ingress gateway của cluster Kubernetes dùng chung khoảng 50 phút; công cụ deploy cũng đi qua gateway đó nên rollback phải dùng đường break-glass [[coinbase-2026-postmortem-thang-7]]. Cũng năm 2026, Coinbase chuyển hơn 300 namespace Temporal từ một cluster tự host dùng chung sang Temporal Cloud, qua một pha trung gian tự vận hành [[coinbase-2026-temporal-cloud]]. Trước đó, năm 2018, Coinbase open source deployer Odin, nền của hàng trăm deploy mỗi ngày [[coinbase-2018-odin-deployer]]. Tháng 8/2026, hàng chục công cụ admin nội bộ được thay bằng một lớp kiểm soát chung với quyền just-in-time và phê duyệt nhiều người [[coinbase-2026-control-center-van-hanh-noi-bo]]. Cũng năm 2026, công cụ nội bộ Mux cho mỗi engineer chạy nhiều coding agent song song trên worktree riêng [[coinbase-2026-mux-concurrency]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2018 | 2. Tăng trưởng | Odin: deployer Lambda + Step Function, blue/green dùng một lần, release khai báo bằng tag; hàng trăm deploy/ngày, traffic ×20 cuối 2017. | [[coinbase-2018-odin-deployer]] |
| 2026 | 3. Quy mô lớn | Mất AZ use1-az4: matching engine mất quorum, MSK kẹt; khoảng 8 giờ gián đoạn, 12 giờ để hồi phục hết. | [[coinbase-2026-postmortem-thang-5]] |
| 2026 | 3. Quy mô lớn | Incident 14/7: config trùng tên resource làm sập Istio ingress gateway khoảng 50 phút; rollback vướng circular dependency. | [[coinbase-2026-postmortem-thang-7]] |
| 2026 | 4. Điều chỉnh | Hơn 300 namespace Temporal tự host sang Temporal Cloud: drain and switch, dual workers, định tuyến theo %. | [[coinbase-2026-temporal-cloud]] |
| 2026 | 3. Quy mô lớn | Control Center: một lớp trước các backend lo authz theo khách hàng, audit khai báo, quyền just-in-time, phê duyệt nhiều người (bài 8/2026). | [[coinbase-2026-control-center-van-hanh-noi-bo]] |
| 2026 | 3. Quy mô lớn | Mux: mỗi coding agent một worktree; hơn 600 người dùng, 5.068 PR trong một tháng tới 4/2026. | [[coinbase-2026-mux-concurrency]] |

## Concept liên quan
- [[audit-log-va-compliance]]
- [[bao-mat-ha-tang-va-secret]]
- [[coding-agent-trong-engineering]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[job-queue-va-workflow]]
- [[migration-khong-downtime]]
- [[nen-tang-noi-bo-cho-service]]
- [[su-co-va-postmortem]]
- [[xac-thuc-va-phan-quyen]]
