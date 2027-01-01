---
type: "source"
company: "Hulu"
year: 2021
year_note: "Ngày đăng 2021-01-22 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://medium.com/hulu-tech-blog/building-hulus-dynamic-anycast-dns-infrastructure-985a7a11fd30"
tags: "DNS, Anycast, BGP, dnsdist, PowerDNS, Unbound"
concepts: ["dns-va-network", "service-mesh-va-load-balancing"]
fulltext: true
---
# DNS bỏ load balancer, dùng lại, rồi bỏ hẳn (Hulu, 2021)

**[[hulu]] · 2021 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://medium.com/hulu-tech-blog/building-hulus-dynamic-anycast-dns-infrastructure-985a7a11fd30)

> Theo Hulu, 2021.

## Bối cảnh
Hulu có tám DNS server ở hai data center. Mọi máy ghi cứng IP của chúng trong cấu hình, vì Hulu không muốn DNS phụ thuộc vào load balancer.

Cái giá hiện ra dần: IP đã nằm trong thiết bị network và storage thì gần như không gỡ được, nên server cũ vẫn phải nuôi. Mỗi data center chỉ có bốn server, không thêm được. Thêm một domain nội bộ thì phải sửa từng máy.

## Hai lần đổi
| | Lần 1: load balancer | Lần 2: anycast |
|---|---|---|
| Client trỏ tới | Bốn IP ảo | Một IP, giống nhau ở mọi nơi |
| Được gì | Thêm và thay server dễ | Không còn cần load balancer; tới server gần nhất |
| Hỏng thế nào | Load balancer gặp lỗi, **cả bốn IP trong một data center mất cùng lúc** | Máy lỗi tự rút khỏi network |

Ở thiết kế mới, mỗi query đi như sau:

1. Network đưa query tới máy dnsdist gần nhất đang quảng bá IP chung qua BGP.
2. dnsdist chuyển cho một DNS server trong cùng data center.
3. Một script trên máy dnsdist liên tục thử phân giải một record. Kết quả sai thì nó tắt routing daemon, và máy ngừng nhận query.

## Control plane
Cấu hình chuyển vào một database có API. Mỗi máy hỏi API 30 giây một lần, tự cập nhật mà không restart, và báo lại tình trạng của mình.

Nhờ vậy, khi một data center mất đường ra internet, Hulu đổi backend một chỗ là DNS của cả nơi đó chạy sang data center khác. Health check trên từng máy không xử lý được kiểu hỏng này.

Theo Hulu, DNS nay gần 100% availability. Bài không nêu số query hay thời gian failover.

## Bài học cho SWE
- Khi nhiều thiết bị phải ghi cứng một địa chỉ thì để địa chỉ đó trỏ tới thứ dời được (vì địa chỉ đã phát ra thì rất khó thu về).
- Khi chia thành nhiều IP để dự phòng thì xem chúng có chung một hệ phía sau không (vì bốn IP trên một load balancer vẫn mất cùng lúc).

## Liên quan
- [[dns-va-network]]
- [[service-mesh-va-load-balancing]]
- [[github-2017-dns-infrastructure]] · [[meta-2021-outage-4-thang-10]] (mặt trái của việc tự rút khỏi network)
