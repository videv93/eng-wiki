---
type: "source"
company: "Dropbox"
year: 2017
year_note: "Ngày đăng 2017-06-19 (trên trang); bài có cập nhật ngày 2017-11-14."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://dropbox.tech/infrastructure/evolution-of-dropboxs-edge-network"
tags: "Edge, PoP, BGP, Peering, IPVS, NGINX"
concepts: ["cdn-va-edge", "chi-phi-ha-tang"]
fulltext: true
---
# Từ 5 lên 14 PoP, và vì sao peering quan trọng như vị trí (Dropbox, 2017)

**[[dropbox]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://dropbox.tech/infrastructure/evolution-of-dropboxs-edge-network)

> Số liệu là theo Dropbox, 2017.

## Bối cảnh
Năm 2014, Dropbox chỉ có hai data center và 5 PoP, tất cả ở Mỹ. Trong khi đó khoảng 75% user ở ngoài nước Mỹ. Traffic đi chủ yếu qua transit (trả tiền cho ISP lớn chở hộ), mới peering trực tiếp với khoảng 100 network, và chia không đều giữa các PoP.

## Thay đổi chính
| Năm | Việc làm |
|---|---|
| 2015 | Dọn routing nội bộ (OSPF sang IS-IS, thêm MPLS-TE). Thêm 3 PoP ở Mỹ, mở rộng peering |
| 2016 | Thêm 6 PoP ở châu Âu và châu Á, thành 14. Đặt edge proxy (IPVS và NGINX) ở mọi PoP |

Edge proxy kết thúc TCP và TLS ngay tại PoP, rồi giữ kết nối về backend qua network riêng. User ở xa không còn phải handshake với data center ở Mỹ.

**Metro là đơn vị để hỏng.** Mỗi vùng chia thành các metro, và IP prefix chỉ được quảng bá từ metro của nó. Muốn rút một metro thì ngừng quảng bá prefix đó.

**Capacity phải đều thì mới rút được.** Trước giữa 2016, mỗi nơi có lượng transit khác nhau, nên rút một metro thì PoP gần nhất chưa chắc gánh nổi. Dropbox chuẩn hoá transit ở mọi PoP để có chỗ cho failover và diễn tập.

## Kết quả
| Tốc độ trung vị sau khi có edge proxy | Download | Upload |
|---|---|---|
| Một số user châu Âu | nhanh hơn 40% | nhanh hơn khoảng 90% |
| Nhật Bản | gấp 2 | gấp 3 |

Tới cuối 2016, 30% traffic chuyển sang peering và có thêm hơn 200 network. Lúc viết bài, phần lớn traffic đi thẳng qua peering.

## Mua hay xây
Dropbox có xem CDN và sản phẩm cloud, rồi chọn tự xây vì "nhu cầu riêng". Bài không nêu chi phí, cũng không so số đo với CDN nào.

## Bài học cho SWE
- Khi user ở xa data center thì kết thúc TCP và TLS gần họ trước (vì riêng phần handshake đã rút ngắn được thời gian kết nối và tăng tốc độ truyền).
- Khi muốn rút được một điểm bất kỳ thì chuẩn hoá capacity trước (vì failover sang nơi nhỏ hơn không cứu được gì).

## Liên quan
- [[cdn-va-edge]]
- [[chi-phi-ha-tang]]
- [[dropbox-2018-traffic-infrastructure]] (phần tiếp: chọn PoP cho user) · [[dropbox-2017-backbone-network]] · [[meta-2017-edge-fabric]]
