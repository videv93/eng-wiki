---
type: "company"
name: "Coinbase"
years: "2026–2026"
sources: 3
---
# Coinbase

## Mạch tiến hoá
Năm 2026, mất một AZ của AWS us-east-1 (hỏng hệ làm lạnh) biến thành khoảng 8 giờ gián đoạn: matching engine Raft dồn trong một placement group mất quorum mà không có failover tự động, còn Kafka managed (MSK) không bầu lại leader được [[coinbase-2026-postmortem-thang-5]]. Tháng 7/2026, một thay đổi cấu hình trùng tên resource làm sập ingress gateway của cụm Kubernetes dùng chung khoảng 50 phút; công cụ deploy cũng đi qua gateway đó nên rollback phải dùng đường break-glass [[coinbase-2026-postmortem-thang-7]]. Cũng năm 2026, Coinbase chuyển hơn 300 namespace Temporal từ một cụm tự host dùng chung sang Temporal Cloud, qua một pha trung gian tự vận hành [[coinbase-2026-temporal-cloud]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 3. Quy mô lớn | Mất AZ use1-az4: matching engine mất quorum, MSK kẹt; khoảng 8 giờ gián đoạn, 12 giờ để hồi phục hết. | [[coinbase-2026-postmortem-thang-5]] |
| 2026 | 3. Quy mô lớn | Sự cố 14/7: config trùng tên resource làm sập Istio ingress gateway khoảng 50 phút; rollback vướng phụ thuộc vòng. | [[coinbase-2026-postmortem-thang-7]] |
| 2026 | 4. Điều chỉnh | Hơn 300 namespace Temporal tự host sang Temporal Cloud: drain and switch, dual workers, định tuyến theo %. | [[coinbase-2026-temporal-cloud]] |

## Concept liên quan
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[migration-khong-downtime]]
- [[nen-tang-noi-bo-cho-service]]
- [[su-co-va-postmortem]]
- [[xac-thuc-va-phan-quyen]]
