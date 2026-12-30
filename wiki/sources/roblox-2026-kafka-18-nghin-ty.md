---
type: "source"
company: "Roblox"
year: 2026
year_note: "Ngày trong metadata: 2026-09-04."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://about.roblox.com/newsroom/2026/09/how-roblox-scaled-kafka-platform-over-18-trillion-messages-a-day"
tags: "Kafka, RAID, SSD, Page cache, Standby cluster"
concepts: ["event-driven-va-message-queue", "chi-phi-ha-tang"]
fulltext: true
---
# Kafka hơn 18 nghìn tỉ message mỗi ngày: chia cluster theo nhu cầu, rồi tới ổ đĩa (Roblox, 2026)

**[[roblox]] · 2026 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://about.roblox.com/newsroom/2026/09/how-roblox-scaled-kafka-platform-over-18-trillion-messages-a-day)

> Số liệu là theo Roblox, 2026.

## Bối cảnh
Trong hai năm, message queue của Roblox tăng hơn 2,5 lần mỗi năm. Năm 2026 nó xử lý hơn 300 triệu message mỗi giây, availability 99,995%. Matchmaking cần latency đầu cuối dưới 10 ms, còn event phân tích chậm vài giây cũng được.

## Chia cluster theo nhu cầu
Cấu hình broker khó chỉnh riêng cho từng use case. Vì vậy traffic được gom theo yêu cầu latency hay throughput, và mỗi cluster được chỉnh cho nhóm của nó.

## Bottleneck là disk I/O
1. Ban đầu broker chạy HDD với RAID10, mỗi lần ghi tốn hai lần ghi đĩa.
2. Broker được chuyển sang SSD nhiều nhất có thể, throughput đĩa tăng **10 lần**. Bottleneck dời sang network hoặc dung lượng.
3. Máy còn dùng HDD thì chuyển sang RAID0, năng lực ghi khoảng gấp đôi.
4. Benchmark từng loại máy rồi đặt trần đọc và ghi cho broker.

## Khi mất cả một cluster
1. Người vận hành xác định phạm vi cần chuyển.
2. Công cụ tạo hàng loạt topic và ACL trên **cluster dự phòng**.
3. Control plane đổi cấu hình, client poll thấy thì kết nối lại.

Cluster dự phòng để trống sẵn, vì dồn traffic sang một cluster đang phục vụ sẽ làm phiền các use case ở đó.

## Cái giá
RAID0 mất lớp bảo vệ trong từng máy. Roblox bù bằng cách tăng `acks` và số bản sao cho các use case quan trọng, có cả bản sao ở region khác. Bài không nêu số node, chi phí hay thời gian failover đo được.

## Bài học cho SWE
- Khi hệ đã replicate giữa các máy thì xem lại lớp dự phòng trong từng máy (vì nó tốn I/O mà layer trên bù được, miễn là `acks` và số bản sao đủ).
- Khi cần chỗ để failover thì giữ sẵn năng lực trống (vì chuyển sang cluster đang bận chỉ dời incident đi).

## Liên quan
- [[event-driven-va-message-queue]] · [[chi-phi-ha-tang]]
- [[linkedin-2015-kafka-at-scale]] · [[ebay-2020-kafka-dr]] (các phương án khi mất một cluster Kafka)
