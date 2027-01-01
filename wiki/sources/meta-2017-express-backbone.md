---
type: "source"
company: "Meta"
year: 2017
year_note: "Ngày đăng 2017-05-01 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 75, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2017/05/01/data-center-engineering/building-express-backbone-facebook-s-new-long-haul-network/"
tags: "Express Backbone, EBB, Classic Backbone, WAN, Traffic engineering, MPLS, Segment routing, LSP, Open/R, sFlow, Traffic matrix, BGP, RSVP-TE, Plane, A/B test"
concepts: ["do-tin-cay-va-multi-region", "deploy-va-release-an-toan", "dns-va-network"]
fulltext: true
---
# Building Express Backbone: Facebook's new long-haul network (2017)

**[[meta]] · 2017 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2017/05/01/data-center-engineering/building-express-backbone-facebook-s-new-long-haul-network/)

> Theo Facebook, 2017. Routing platform: [[meta-2016-open-r]]. Bài sau: [[meta-2018-backbone-zero-touch-provisioning]], [[meta-2025-10x-backbone]].

## Bối cảnh
- Mười năm, data center của Facebook ở Mỹ và châu Âu nối qua một WAN backbone (classic backbone, CBB), chở cả traffic tới user lẫn traffic server-to-server.
- Bandwidth cho replication ảnh, video giữa data center tăng nhanh, làm khó CBB; traffic machine-to-machine thường tới thành burst lớn, có thể ảnh hưởng traffic user. Facebook tách traffic giữa data center sang network riêng, Express Backbone (EBB); bản đầu xong trong chưa tới một năm.

## Thay đổi chính
- **Mượn pattern của data center fabric:** số prefix nhỏ (cỡ vài nghìn) để dùng thiết bị commodity; topology chia bốn plane song song. Mục tiêu: deploy dần theo từng phần capacity, tránh traffic engineering phân tán kiểu RSVP-TE Auto-Bandwidth, giữ state gọn bằng MPLS segment routing ở biên.
- **Ba vòng, vòng nào cũng lùi được về mô hình cơ bản:** IGP cộng iBGP full mesh; thêm traffic matrix estimator và central controller; rồi thay IGP bằng Open/R. Các plane nhận traffic bằng nhau nên A/B test được giữa plane.
- **Mỗi chu kỳ controller:**
  1. Estimator gom sample sFlow theo cặp data center và traffic class, làm mượt theo thời gian.
  2. Controller dựng snapshot từ topology (message bus của Open/R) và traffic matrix.
  3. Path allocation (pluggable theo class, ví dụ giảm latency hoặc giảm nghẽn) tạo một LSP mesh mỗi class; mỗi LSP có path chính và path backup khác path nhất.
  4. Driver gửi label stack xuống LSP agent; nhờ segment routing chỉ cần lập trình router headend.
- **Lỗi xử lý tại chỗ:** LSP agent thấy LSP bị ảnh hưởng thì failover sang path backup, thường trong vài trăm ms.

## Vì sao
- Hybrid tách hai nhịp: agent cục bộ dời traffic ngay khi thấy nghẽn hay lỗi, nên controller có thời gian tính path tối ưu mà không phải phản ứng gấp. Chỉ lập trình headend nên đơn giản và robust hơn.
- Cái giá: thêm controller, estimator, agent; phải debug state không nhất quán giữa các thành phần, packet loss, LSP hỏng. Theo Facebook, scheduling tập trung cuối cùng vẫn đơn giản và hiệu quả.

## Bài học cho SWE
- Khi traffic nội bộ dạng burst dùng chung đường với traffic user thì tách network để tối ưu riêng (vì burst machine-to-machine có thể ảnh hưởng reliability).
- Khi xây lại hạ tầng lõi theo nhiều vòng thì giữ đường lùi về mô hình cơ bản và chia capacity thành plane bằng nhau (vì đó là đệm an toàn để thử nghiệm, A/B, rollback nhanh).

## Liên quan
- [[dns-va-network]]
- [[do-tin-cay-va-multi-region]] · [[deploy-va-release-an-toan]]
- [[meta-2014-data-center-fabric]] · [[meta-2017-edge-fabric]] · [[meta-2022-network-entitlement]]
