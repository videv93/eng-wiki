---
type: "source"
company: "Grab"
year: 2017
year_note: "Phần 2 đăng 2017-05-25 (`datePublished`); điều tra từ tháng 1/2017."
stage: "2. Tăng trưởng"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://engineering.grab.com/dns-resolution-in-go-and-cgo"
tags: "DNS, Go, glibc, RFC 6724, ELB"
concepts: ["dns-va-network", "service-mesh-va-load-balancing"]
fulltext: true
---
# DNS chia đều, client sắp lại, một node gánh hết (Grab, 2017)

**[[grab]] · 2017 · 2. Tăng trưởng · Độ khó: Khó** — [bài gốc](https://engineering.grab.com/dns-resolution-in-go-and-cgo)

> Theo Grab, 2017. Trang này gộp cả [phần 1](https://engineering.grab.com/troubleshooting-unusual-aws-elb-5xx-error).

## Bối cảnh
Service nhận vị trí tài xế của Grab phục vụ hơn 20.000 request mỗi giây sau AWS ELB. Giờ cao điểm, ELB trả lỗi 5xx trong 1–2 phút, và chỉ ở **một trong hai** AZ. Backend thì khoẻ, không báo lỗi gì.

ELB gồm nhiều node. DNS trả về IP của các node theo thứ tự xoay vòng, và tải chia đều là nhờ client lấy IP đầu tiên. Đếm kết nối thì thấy lệch hẳn: có máy dồn cả 100 kết nối vào một node.

## Lần ra nguyên nhân
DNS trả lời đúng, client cũng không cache. Mọi thứ chạy tốt ở máy test, vì máy đó nằm ở **subnet khác**. Rồi có người nhận ra request luôn tới node cùng subnet với client.

Trước khi dùng, thư viện đã **sắp xếp lại** danh sách IP theo RFC 6724: IP nào có phần đầu giống IP của mình nhất thì đứng trước. Thứ tự xoay vòng của DNS mất tác dụng.

## Chỗ khác nhau giữa Go và glibc
glibc có một hành vi không ghi trong tài liệu: máy không có địa chỉ IPv6 thì bỏ qua bước sắp xếp. Go viết lại phần này từ đầu và không có hành vi đó, nên luôn sắp.

## Cách sửa
| Bước | Việc |
|---|---|
| Tạm thời | Cho Go dùng resolver của C (Cgo) và tắt IPv6 |
| Lâu dài | Báo cho Go. Go bỏ hẳn việc sắp xếp với IPv4 từ 1.9, và đưa về cả 1.8.1 |

Grab từng cân nhắc đổi subnet, dùng service discovery thay ELB, hoặc DNS có trọng số. Họ chọn cách tốn ít công nhất.

## Bài học cho SWE
- Khi dựa vào DNS để chia tải thì đếm kết nối thật ở phía client (vì thư viện có thể xếp lại danh sách IP).
- Khi không tái hiện được lỗi thì so cả vị trí trên network (vì ở đây khác subnet là hết lỗi).
- Khi viết lại một thư viện cũ thì so hành vi, đừng chỉ theo tài liệu (vì người khác đang dựa vào cả phần không được ghi).

## Liên quan
- [[dns-va-network]]
- [[service-mesh-va-load-balancing]]
- [[asos-2021-aks-hieu-nang-phan-2]] (hành vi ngầm của resolver trên Kubernetes) · [[grab-2016-rails-sang-go]]
