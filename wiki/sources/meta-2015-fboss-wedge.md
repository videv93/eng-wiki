---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-03-10 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 72, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2015/03/10/data-center-engineering/facebook-open-switching-system-fboss-and-wedge-in-the-open/"
tags: "FBOSS, Wedge, Network switch, ASIC, Disaggregation, Thrift API, BGP, ECMP, OpenNSL, Open Compute"
concepts: ["tu-dong-hoa-van-hanh"]
fulltext: true
---
# Facebook Open Switching System ("FBOSS") and Wedge in the open (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2015/03/10/data-center-engineering/facebook-open-switching-system-fboss-and-wedge-in-the-open/)

> Theo Facebook, 2015: bài thông báo open source FBOSS agent và đóng góp spec Wedge cho OCP, kèm giải thích thiết kế. Fabric dùng các switch này: [[meta-2014-data-center-fabric]]; FBOSS về sau: [[meta-2018-fabric-aggregator]].

## Bối cảnh
- Switch truyền thống bán kèm hardware và hệ điều hành độc quyền của vendor. Facebook và OCP muốn **disaggregate**: tách hardware network khỏi software.
- Forwarding gói tin chạy trong ASIC; software chỉ lập trình bảng forwarding và xử lý gói gửi tới chính switch (control plane).

## Thay đổi chính
- **Wedge**, switch top-of-rack một chip Broadcom Trident II, thiết kế để "giống server nhất có thể" cho dễ quản lý và phát triển software. Chassis "6-pack" chỉ là nhiều board Wedge nối bằng Ethernet trên backplane.
- **FBOSS là bộ ứng dụng chạy trên Linux thường, không phải hệ điều hành.** Switch được deploy package như mọi tier server. Ba nhóm ứng dụng:
  1. Low-level: FBOSS agent lập trình ASIC (bảng L2/L3/VLAN, ARP, IPv6 NDP, DHCP relay, LLDP) và OpenBMC quản lý nguồn, nhiệt.
  2. Automation: không có CLI cấu hình; mọi thứ qua thrift API, tool cấp cao đổi config hàng trăm, hàng nghìn switch cùng lúc.
  3. Control: ví dụ BGP, viết độc lập với hardware trên nền agent.
- **Tập tính năng tối thiểu:** chỉ L3 unicast, ECMP, route bằng BGP; không multicast, không L2 overlay, không spanning tree, không trunking. Mỗi giao thức chỉ cài phần RFC mà network Facebook cần.
- Open source được agent nhờ Broadcom công bố OpenNSL; trước đó SDK của ASIC chỉ có dưới NDA. Code routing chưa open source vì quá gắn với thiết kế data center của Facebook.

## Vì sao
- Tập tính năng hẹp giữ implementation đơn giản, nên một team developer rất nhỏ xây được. Coi switch như server cho phép dùng lại cách deploy, quản lý và tự động hoá sẵn có của fleet server.

## Bài học cho SWE
- Khi tự xây hạ tầng thay sản phẩm của vendor, chỉ làm đúng tập tính năng mà kiến trúc của mình dùng, vì tập hẹp đó cho phép một team nhỏ vận hành và hiểu hết code.
- Khi muốn quản lý một loại thiết bị theo quy mô fleet, cho nó API thay vì CLI và deploy nó như một server, vì automation khi ấy đổi được hàng nghìn thiết bị một cách nhất quán.

## Liên quan
- [[tu-dong-hoa-van-hanh]]
- [[meta-2014-data-center-fabric]] · [[meta-2018-fabric-aggregator]] · [[meta-2011-open-compute-server]]
