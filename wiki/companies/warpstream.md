---
type: "company"
name: "WarpStream"
years: "2025–2026"
sources: 2
---
# WarpStream

## Mạch tiến hoá
Kafka "diskless" trên object storage. Năm 2025 ra mắt cụm đa region: agent ghi quorum 3 bucket ở 3 region, control plane trên DynamoDB Global Tables hoặc Spanner đa region với một leader được bầu; mất trọn một region mà không mất record nào (RPO=0) [[warpstream-2025-chiu-su-co-region]]. Năm 2026 WarpStream mô tả cách chuyển producer từ Kafka sang không downtime: Agent làm proxy về cụm cũ, rồi cutover từng topic trong vài giây (bài nhà cung cấp) [[warpstream-2026-orbit-kafka-migration]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2025 | 3. Quy mô lớn | Multi-Region Cluster: quorum 3 bucket, control plane đa region nhất quán mạnh, leader theo latency; latency tăng 80–100 ms. | [[warpstream-2025-chiu-su-co-region]] |
| 2026 | 4. Điều chỉnh | Orbit Auto Migration: proxy chuyển tiếp produce về cụm Kafka cũ, cutover từng topic bằng máy trạng thái và lease. | [[warpstream-2026-orbit-kafka-migration]] |

## Concept liên quan
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[migration-khong-downtime]]
