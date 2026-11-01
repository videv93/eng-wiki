---
type: "source"
company: "Meta"
year: 2020
year_note: "Ngày đăng 2020-10-22 (trong URL); chung kết UEFA Champions League tháng 8/2020. Lấy cho dòng thời gian của Meta (đợt 61)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2020/10/22/video-engineering/live-streaming/"
tags: "Live streaming, Ingestion, Failover, Thundering herd, Request coalescing, Edge cache, ISP interconnect"
concepts: ["hot-partition-va-thundering-herd", "realtime-va-fan-out", "failover-va-replica"]
fulltext: true
---
# How we scale Live streaming for millions of viewers simultaneously (2020)

**[[meta]] · 2020 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2020/10/22/video-engineering/live-streaming/)

> Số liệu là "theo Facebook", năm 2020.

## Bối cảnh
- Facebook Live phục vụ cả video do user quay lẫn chương trình phát sóng chuyên nghiệp (La Liga, UEFA). Người xem kiểu TV không chấp nhận mất tiếng hay hình vài giây. Chung kết Champions League tháng 8/2020 đạt đỉnh 7,2 triệu người xem đồng thời.

## Thay đổi chính
- **Ingest như đài TV:** encoder do Facebook quản lý ở một broadcast facility, nối tới data center bằng đường riêng, tách biệt về địa lý (cáp quang kép hoặc cáp quang + vệ tinh). Nhận cả stream chính lẫn dự phòng, failover tay hoặc tự động.
- Redundancy ở mọi chặng: transport, ingest, xử lý, phân phối, playback. Những thứ vốn chấp nhận được (máy restart, network lỗi) phải được giảm thiểu suốt hơn bốn giờ của một trận.
- **Fan-out:** thông báo "đang live" làm hàng triệu người vào cùng lúc; edge cache miss dồn về backend (thundering herd). Chống bằng request coalescing và sharding cache.
- **Làm việc với ISP:** ở Rio de Janeiro, nâng interconnect với một ISP từ 20 lên 120 Gbps, giữ traffic trong network của ISP và trong nước.

## Vì sao
- Một broadcast lớn chỉ tin cậy bằng khâu yếu nhất. Chặng cuối qua sóng di động vẫn là giới hạn; hướng tới LTE-Broadcast. Giao thừa là bài toán ngược: rất nhiều stream nhỏ cùng lúc, cần tối ưu xử lý, I/O, storage thay vì cache.

## Bài học cho SWE
- Sự kiện có thông báo đồng loạt cần request coalescing ở cache trước khi có traffic.
- Một stream quan trọng cần đường dự phòng độc lập về vật lý và failover đã được tập.

## Liên quan
- [[hot-partition-va-thundering-herd]] · [[realtime-va-fan-out]] · [[failover-va-replica]]
- [[meta-2020-quic]]
