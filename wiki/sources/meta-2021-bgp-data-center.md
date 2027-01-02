---
type: "source"
company: "Meta"
year: 2021
year_note: "Ngày đăng 2021-05-13 (trong URL); bài research-in-brief tóm paper NSDI 2021. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 65)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2021/05/13/data-center-engineering/bgp/"
tags: "BGP, Data center routing, AS number, Route summarization, Routing policy, Backup path, BGP agent, Canary, Emulation, NSDI"
concepts: ["deploy-va-release-an-toan", "do-tin-cay-va-multi-region", "dns-va-network"]
fulltext: true
---
# Running Border Gateway Protocol in large-scale data centers (2021)

**[[meta]] · 2021 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2021/05/13/data-center-engineering/bgp/)

> Bài tóm paper NSDI 2021; bài blog không có số liệu.

## Bối cảnh
- Facebook dùng BGP làm routing trong data center, trên topology fabric ([[meta-2014-data-center-fabric]]). BGP được làm cho internet, nên dùng trong data center cần thiết kế cùng topology, config, switch software và pipeline vận hành.

## Thay đổi chính
1. **AS numbering** thống nhất, dùng lại giữa các fabric; route summarization phân cấp ở mọi tầng để forwarding table trên phần cứng nhỏ.
2. **Policy** giới hạn phạm vi lan route, định sẵn backup path, cho phép rút traffic khỏi thiết bị lỗi và giữ service reachable khi instance thêm, bớt, di chuyển.
3. **BGP agent tự viết**, chỉ đủ feature cần dùng nhưng đúng spec, đẩy qua unit test, emulation, canary và pipeline nhiều pha.

## Vì sao
- Agent tự viết cho phép cập nhật BGP thường xuyên như mọi software khác. Bài không nêu cái giá của việc tự giữ agent.

## Bài học cho SWE
- Khi chạy BGP trong data center, đưa agent qua emulation và canary như service thường, vì routing đổi thường xuyên theo scale.

## Liên quan
- [[dns-va-network]]
- [[deploy-va-release-an-toan]] · [[do-tin-cay-va-multi-region]]
- [[meta-2014-data-center-fabric]] · [[meta-2016-open-r]] · [[meta-2018-fabric-aggregator]]
