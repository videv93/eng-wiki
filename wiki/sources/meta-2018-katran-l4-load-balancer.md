---
type: "source"
company: "Meta"
year: 2018
year_note: "Ngày đăng 2018-05-22 (trong URL); thế hệ L4LB đầu dựa trên IPVS chạy hơn bốn năm trước đó. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 64)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2018/05/22/open-source/open-sourcing-katran-a-scalable-network-load-balancer/"
tags: "Katran, L4 load balancer, XDP, eBPF, IPVS, ExaBGP, ECMP, Maglev hash, Consistent hashing, IP-in-IP, Direct server return, RSS, PoP"
concepts: ["nen-tang-noi-bo-cho-service", "chi-phi-ha-tang", "service-mesh-va-load-balancing"]
fulltext: true
---
# Open-sourcing Katran, a scalable network load balancer (2018)

**[[meta]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2018/05/22/open-source/open-sourcing-katran-a-scalable-network-load-balancer/)

> Theo Facebook, năm 2018. Bài công bố open source forwarding plane của L4 load balancer; không có số pps cụ thể.

## Bối cảnh
- Mỗi PoP và data center công bố một VIP ra internet; L4 load balancer (L4LB) chia packet tới VIP cho các backend server, nơi kết thúc TCP. L4LB nằm trên đường của mọi packet vào, nên quyết định latency và số backend scale được.
- Cách truyền thống là hardware có ASIC/FPGA, nhưng nó cứng nhắc. Facebook cần L4LB chạy trên Linux server thường, chạy chung với service khác, bảo trì ít gián đoạn và debug được bằng tool chuẩn như tcpdump.

## Thay đổi chính
**Thế hệ 1** (dùng hơn bốn năm, thay hardware trong vài tháng) ghép từ open source:
1. **ExaBGP** công bố VIP cho switch phía trước; switch chia packet giữa các L4LB bằng ECMP.
2. **L4LB** chọn backend bằng consistent hash trên 5-tuple, nên L4LB nào nhận packet cũng chọn cùng backend, không phải sync state giữa các L4LB.
3. **IPVS** đóng gói IP-in-IP để L4LB và backend nằm khác rack; backend trả lời thẳng client (direct server return).
4. **Control plane** tự viết lo health check và cấu hình VIP.

**Katran (thế hệ 2)** giữ kiến trúc trên, viết lại forwarding plane:
- **XDP + BPF program** xử lý packet ngay sau NIC, trước kernel; program không dùng lock, dùng BPF map theo CPU, nên hiệu năng tăng tuyến tính theo số RX queue.
- **Maglev hash mở rộng** chịu được backend hỏng, chia tải đều hơn và cho phép trọng số khác nhau (dùng khi trộn hardware mới và cũ); code đủ nhỏ để nằm trong L1 cache.
- **Bảng 5-tuple → backend thành LRU cache** có kích thước cấu hình được, kèm công tắc "compute only" bỏ hẳn cache khi host thiếu bộ nhớ.
- **Encapsulation hợp với RSS:** mỗi flow dùng một outer source IP riêng để NIC rải flow ra nhiều CPU.

## Vì sao
- Thế hệ 1 không chạy chung được với backend: L4LB ngốn CPU, chạy chung host làm tăng khả năng hỏng, nên phải tách ra một nhóm máy nhỏ hơn số backend; nhóm đó dễ quá tải khi tải tăng đột ngột, và packet còn phải qua cả Linux network stack.
- Với XDP, packet được xử lý trước stack. Không như kernel bypass kiểu DPDK, không có busy loop: không có packet thì gần như không tốn CPU, nên Katran chạy chung với backend trong PoP mà không làm chậm ứng dụng. Nhiều L4LB hơn trên mỗi backend giúp chịu tải đột biến, host hỏng và bảo trì tốt hơn.
- Facebook thấy tính hash thường rẻ hơn tra bảng state khi lookup phải đi tới last level cache, nên state chỉ là cache tối ưu, không cần cho tính đúng.

## Bài học cho SWE
- Khi một component phải nằm trên mọi request, chọn thiết kế không giữ state chung (consistent hash) để thêm bớt instance tự do, vì state cục bộ khi đó chỉ là tối ưu có thể bỏ.
- Khi muốn chạy hạ tầng network chung host với ứng dụng, xử lý packet ở điểm sớm nhất mà không chiếm trọn CPU, vì busy loop của kernel bypass sẽ tranh tài nguyên với ứng dụng.
- Cái giá theo bài: chỉ chạy DSR, cần network L3, không forward packet bị phân mảnh hay có IP options, packet tối đa 3,5 KB.

## Liên quan
- [[service-mesh-va-load-balancing]]
- [[nen-tang-noi-bo-cho-service]] · [[chi-phi-ha-tang]]
- [[meta-2014-proxygen]] · [[meta-2020-quic]]
