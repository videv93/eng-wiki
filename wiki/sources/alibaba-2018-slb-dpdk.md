---
type: "source"
company: "Alibaba"
year: 2018
year_note: "Năm lấy từ danh sách nguồn; bài kể Double 11 năm 2016 và 2017."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.alibabacloud.com/blog/high-performance-dpdk-based-server-load-balancing-for-alibaba-singles-day-shopping-festival_593984"
tags: "L4 load balancer, DPDK, ECMP, Session sync"
concepts: ["service-mesh-va-load-balancing", "he-thong-do-tre-thap", "failover-va-replica"]
fulltext: true
---
# L4 load balancer trên DPDK cho Double 11 (Alibaba, 2018)

**[[alibaba]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.alibabacloud.com/blog/high-performance-dpdk-based-server-load-balancing-for-alibaba-singles-day-shopping-festival_593984)

> Theo Alibaba, tóm lược một bài nói ở DPDK Summit.

## Bối cảnh
Server Load Balancer (SLB) đứng ở cửa vào của Alibaba. Đúng 0 giờ Double 11 năm 2017, giao dịch lên tới 325.000 mỗi giây và thanh toán 256.000 mỗi giây. SLB phải chịu được cú tăng đó, chịu được hỏng máy, và nâng cấp được mà không đứt kết nối.

## Mỗi CPU một việc, không lock
SLB thế hệ mới chạy trên DPDK, nhận và gửi packet ở user space. Điều khó là giữ hai chiều của một kết nối trên cùng một CPU:

1. NIC dùng RSS chia packet từ client ra các CPU.
2. Mỗi CPU có **local address riêng**. SLB thay địa chỉ nguồn bằng địa chỉ này rồi mới gửi tới backend.
3. Backend trả lời về địa chỉ đó. Flow Director trên NIC đưa packet về đúng CPU đã xử lý chiều đi.

Nhờ vậy dữ liệu của kết nối nằm riêng theo CPU, forwarding plane không cần lock, và thêm CPU là thêm sức. Việc quản lý và thống kê chuyển hết sang control plane.

| Packet 64 byte | Bản trong kernel | Bản DPDK |
|---|---|---|
| Chuyển tiếp | 10 Mpps | 39 Mpps |
| Tạo kết nối | 2,7 Mcps | 6,9 Mcps |

## Giữ kết nối khi một máy rời cluster
Nhiều máy cùng công bố một VIP, switch chia bằng ECMP. Khi một máy hoặc một link hỏng, ECMP chọn lại đường. Phần lớn kết nối rơi vào máy khác, máy đó không biết chúng, và kết nối đứt.

Alibaba cho các máy trong nhóm **sync session qua multicast**. Mỗi máy chỉ gửi đi session của chính nó. Máy nhận giữ bản sao, và khi packet thật tới thì bản sao thành session chính. Multicast để switch nhân bản packet, nên máy gửi chỉ gửi một lần.

## Cái giá
Mỗi máy phải giữ thêm session của máy khác. Bài không nêu chi phí bộ nhớ, và không nói chuyện gì xảy ra với kết nối quá mới, chưa kịp sync.

## Bài học cho SWE
- Khi xử lý packet trên nhiều CPU thì giữ cả hai chiều của kết nối ở một CPU (vì dữ liệu riêng theo CPU thì khỏi cần lock).

## Liên quan
- [[service-mesh-va-load-balancing]] · [[he-thong-do-tre-thap]] · [[failover-va-replica]]
- [[github-2018-glb-director]] (bỏ hẳn state thay vì sync) · [[meta-2018-katran-l4-load-balancer]]
