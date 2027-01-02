---
type: "source"
company: "Meta"
year: 2014
year_note: "Ngày đăng 2014-11-14 (trong URL). Bài ngoài sheet; thiết kế đầu tiên triển khai ở data center Altoona."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2014/11/14/production-engineering/introducing-data-center-fabric-the-next-generation-facebook-data-center-network/"
tags: "Data center fabric, Pod, Spine plane, Clos, BGP, ECMP, Cluster limits, Oversubscription, Automation, Altoona"
concepts: ["do-tin-cay-va-multi-region", "tu-dong-hoa-van-hanh", "dns-va-network"]
fulltext: true
---
# Introducing data center fabric: the next-generation Facebook data center network (2014)

**[[meta]] · 2014 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2014/11/14/production-engineering/introducing-data-center-fabric-the-next-generation-facebook-data-center-network/)

> Số liệu và nhận định ghi "theo Facebook". Bài về network trong data center; không nói về ứng dụng.

## Bối cảnh
- Theo bài, traffic "máy với máy" trong data center lớn hơn traffic ra internet nhiều bậc và đang tăng gấp đôi trong dưới một năm.
- Network cũ chia theo **cluster**: vài trăm tủ server nối vào các cluster switch cỡ lớn (kiến trúc layer 3 "four-post", 3+1 redundancy, gấp 10 lần capacity thiết kế trước). Giới hạn: kích thước cluster bị chặn bởi mật độ port của switch, chỉ vài vendor bán thiết bị cỡ đó, chúng khó vận hành và khi hỏng ảnh hưởng một vùng rộng. Bandwidth giữa các cluster bị oversubscribe nên ứng dụng bị ép giao tiếp trong cluster, trong khi ứng dụng muốn scale bằng phân tán.

## Thay đổi chính
- **Bỏ cluster, biến cả toà nhà thành một network:** chia thành các **pod** nhỏ giống nhau (48 rack, mỗi pod 4 fabric switch, mỗi TOR có 4 uplink 40G) và nối mọi pod bằng **4 spine plane** độc lập, mỗi plane tới 48 switch. Mỗi cổng xuống TOR có một cổng lên tương ứng, nên có thể scale tới gần non-blocking.
- **Mở rộng theo từng chiều:** cần compute thì thêm pod; cần capacity trong fabric thì thêm spine ở mọi plane; cần ra ngoài thì thêm edge pod (mỗi pod 7,68 Tbps). Không bắt buộc non-blocking ngay từ ngày đầu, có thể bắt đầu thiếu spine rồi bổ sung.
- **Routing đơn giản:** chỉ BGP4 với số tính năng tối thiểu, toàn layer 3, dual stack IPv4/IPv6, ECMP hash theo flow; thêm một BGP controller tập trung có thể ghi đè đường ("distributed control, centralized override"). Link giữa switch 40G còn server 10G để "elephant flow" không chiếm hết đường.
- **Phần vật lý và vận hành:** spine và edge nằm ở phòng riêng giữa toà nhà, trunk cáp giống nhau, mỗi spine plane là một failure domain có thể rút ra bất cứ lúc nào; port map do phần mềm sinh và kiểm. Cấu hình ở mức fabric, các thiết lập thiết bị sinh từ vài tham số cao; thiết bị mới tự được phát hiện vai trò; giám sát chủ yếu dựa baseline, outlier, audit chủ động và auto-remediation thay vì nhìn đồ thị.
- **Chuyển đổi trong suốt:** giữ khái niệm "cluster" ở mức logic (một tập pod, đặt ở đâu cũng được), nên các hệ thống khác không phải đổi gì. Altoona có capacity trong toà nhà gấp 10 lần thiết kế cluster tương đương, và triển khai nhanh hơn.

## Vì sao
- Thiết bị nhỏ, đồng nhất, mua từ nhiều nguồn thì đơn giản, dễ thay và dễ tự động hoá; nhiều đường song song làm từng link hay switch ít quan trọng, nên network sống được qua nhiều lỗi cùng lúc.

## Bài học cho SWE
- Đơn vị triển khai ("cluster") từng sinh ra từ giới hạn phần cứng, cần xem lại khi giới hạn đó không còn; giữ interface logic cũ giúp chuyển đổi mà không bắt các team khác đổi theo.
- Chuẩn hoá thành vài khối giống nhau để automation viết một lần, và để giám sát tập trung vào hành vi tổng thể.

## Liên quan
- [[dns-va-network]]
- [[do-tin-cay-va-multi-region]] · [[tu-dong-hoa-van-hanh]]
- [[meta-2014-link-imbalance-metastable]] (path/link imbalance trong fabric) · [[meta-2021-outage-4-thang-10]] (backbone)
