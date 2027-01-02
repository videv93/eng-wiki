---
type: "source"
company: "Dropbox"
year: 2018
year_note: "Ngày đăng 2018-10-10 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://dropbox.tech/infrastructure/dropbox-traffic-infrastructure-edge-network"
tags: "Edge, GSLB, Anycast, GeoDNS, RUM, NGINX, IPVS"
concepts: ["cdn-va-edge", "service-mesh-va-load-balancing"]
fulltext: true
---
# Đưa user tới đúng PoP khó hơn dựng PoP (Dropbox, 2018)

**[[dropbox]] · 2018 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://dropbox.tech/infrastructure/dropbox-traffic-infrastructure-edge-network)

> Số liệu là theo Dropbox, 2018. Bài rất dài; trang này tập trung vào cách chọn PoP.

## Bối cảnh
Dropbox có 20 PoP. PoP gần làm handshake ngắn lại và cho TCP tăng tốc nhanh hơn, vì slow start đi theo từng round trip. Nhưng lợi ích đó mất hết nếu user bị đưa tới PoP sai, nên Dropbox gọi **GSLB** (hệ chọn PoP cho user) là phần quan trọng nhất của edge.

## Bốn cách chọn PoP
| Cách | Dựa vào | Được | Mất | Ở Dropbox |
|---|---|---|---|---|
| BGP anycast | Số network phải đi qua | Đơn giản, tự failover | Tệ ở percentile cao; khó dời traffic; đổi route là đứt kết nối TCP | Domain gốc, và dự phòng khi bị DDoS lớn |
| GeoDNS | Vị trí đoán từ IP của DNS resolver | Dời được traffic, rút PoP êm | Đoán chồng lên đoán; client giữ DNS cũ | Cách chính, có ngoại lệ theo từng network |
| RUM DNS | Latency thật do desktop client đo | Dựa vào thứ user cảm nhận | Cần pipeline dữ liệu và làm sạch | Thử nghiệm, chưa lên production |
| Chọn lại sau request đầu | IP và RTT thật của user | Dời được theo từng file hay từng user | Link đã phát ra sống rất lâu | Mới dùng trong nội bộ |

Một cách ghép là quảng bá dải IP của từng PoP, đồng thời để mọi PoP quảng bá dải lớn hơn bao trùm nó. PoP chết thì traffic tự rơi về anycast mà không phải chờ DNS.

**TTL không đáng tin.** TTL đặt một phút, nhưng rút 90% traffic mất 15 phút, và 95% có thể mất cả giờ.

## Bản đồ từ số đo thật
1. Một mẫu desktop client đo thử tới mọi PoP rồi gửi kết quả về.
2. Pipeline ghép số đo với thông tin BGP, peering và capacity.
3. Nó xuất ra bản đồ từ subnet sang PoP và nạp vào DNS server.
4. Subnet thiếu số đo thì mượn kết quả của cùng network; cách này tăng gấp đôi độ phủ.

Dropbox thử cả random forest và neural network, kết quả chỉ nhỉnh hơn chút, nên giữ cách dễ hiểu và dễ debug. Bản thử cho thấy edge có thể hiệu quả hơn tới **30%**. Theo Dropbox, đây là cách duy nhất để tận dụng hơn 25–30 PoP.

## Bên trong một PoP
- **L4:** IPVS chia packet bằng consistent hashing, nên thêm bớt máy L4 thoải mái. Hash theo cả port thì tải đều hơn, nhưng cache trên từng server mất tác dụng.
- **L7:** NGINX giữ sẵn kết nối nóng về data center. Danh sách backend được đổi lúc chạy bằng Lua, vì reload NGINX liên tục làm hỏng việc dùng lại kết nối.
- **Fair queueing** của Linux giãn nhịp gửi, tốn khoảng 5% CPU. Bật xong thì packet không còn bị rơi ở switch đầu rack.

**Chọn chỗ đặt PoP mới** thì chỉ cần một script thử hết mọi ô trên bản đồ, tính theo khoảng cách nhân với số user.

## Bài học cho SWE
- Khi cần rút traffic nhanh thì đừng chỉ dựa vào DNS (vì nhiều client giữ bản ghi lâu hơn TTL).
- Khi chọn đường cho user thì đo từ chính client (vì số chặng BGP và khoảng cách địa lý đều chỉ là phỏng đoán về latency).
- Khi model phức tạp chỉ hơn một chút thì giữ cách dễ giải thích (vì bạn sẽ phải debug nó).

## Liên quan
- [[cdn-va-edge]]
- [[service-mesh-va-load-balancing]]
- [[dropbox-2017-edge-network]] (phần trước) · [[dropbox-2020-nginx-sang-envoy]] (NGINX ở edge bị thay) · [[meta-2018-katran-l4-load-balancer]]
