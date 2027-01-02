---
type: concept
name: DNS và network
sources: [meta-2014-data-center-fabric, algolia-2015-dns-fallback, dropbox-2017-backbone-network, linkedin-2016-project-altair, shopify-2020-dns-traffic-management, github-2017-dns-infrastructure, grab-2017-dns-go-cgo, cloudflare-2017-leap-second-dns, meta-2017-express-backbone, booking-2017-troubleshooting-dlb, meta-2018-dns-over-tls, dropbox-2019-data-center-fabric, stripe-2019-dns-vpc-resolver, github-2019-network-stalls-kubernetes, monday-2019-multi-dns, cloudflare-2020-conntrack, netflix-2020-vpc-flow-logs, hulu-2021-anycast-dns, asos-2021-aks-hieu-nang-phan-2, meta-2021-bgp-data-center, meta-2021-outage-4-thang-10, cloudflare-2022-dns-build-improvement, cloudflare-2024-migrate-dns-db, openai-2024-su-co-12-12, linkedin-2025-dns-caching-layer, neon-2025-aws-cni-outage, neon-2025-nodelocaldns, clickhouse-2025-kubenetmon, cloudflare-2026-dnssec-de-tld, janestreet-2026-network-maintenance-6-bugs, railway-2026-su-co-us-east, linkedin-2015-tcp-anycast]
---
# DNS và network

## Bài toán
Service nào cũng cần DNS và network, nhưng ít ai vẽ chúng vào sơ đồ phụ thuộc. Khi hỏng, chúng hiếm khi báo thẳng: ứng dụng chỉ thấy timeout, lỗi 5xx hay latency tăng ở một chỗ không liên quan.

Ba câu hỏi:

- **Hỏng kiểu gì?** Ít khi là mất hẳn. Hay gặp hơn là chạm một giới hạn ẩn, hoặc một mặc định không ai biết.
- **Dự phòng ở đâu?** Ở client, ở host, ở nhà cung cấp thứ hai, hay ở cách đấu network.
- **Đường cứu có chung số phận với thứ bị hỏng không?**

## Diễn tiến theo thời gian
- **2014 · Facebook:** bỏ cluster switch lớn, nối các pod nhỏ bằng bốn spine plane. [[meta-2014-data-center-fabric]]
- **2015 · Algolia:** client tự chuyển sang tên miền thứ hai khi DNS chính không trả lời. [[algolia-2015-dns-fallback]]
- **2015→2017 · Dropbox:** backbone riêng, traffic của user được đi đường ngắn trước. [[dropbox-2017-backbone-network]]
- **2015 · LinkedIn:** DNS chỉ thấy IP của resolver nên đưa nhầm PoP; chuyển phần việc đó cho anycast. [[linkedin-2015-tcp-anycast]]
- **2016 · LinkedIn:** data center không có load balancer, mỗi tủ một switch; code tự chịu hỏng. [[linkedin-2016-project-altair]]
- **2016→2020 · Shopify:** nhà cung cấp DNS bị DDoS, từ đó dùng hai; sau gom việc dời traffic về một hệ. [[shopify-2020-dns-traffic-management]]
- **2017 · GitHub:** DNS nội bộ ba lớp, mỗi vùng giữ bản sao mọi zone. [[github-2017-dns-infrastructure]]
- **2017 · Grab:** Go sắp lại danh sách IP, DNS xoay vòng mất tác dụng, một node ELB quá tải. [[grab-2017-dns-go-cgo]]
- **2017 · Cloudflare:** giây nhuận làm DNS server panic. [[cloudflare-2017-leap-second-dns]]
- **2017 · Facebook:** tách traffic giữa các data center sang backbone riêng. [[meta-2017-express-backbone]]
- **2017 · Booking.com:** health check làm phình cache của kernel, routing daemon lỡ nhịp và mất đường BGP. [[booking-2017-troubleshooting-dlb]]
- **2018 · Facebook:** thử mã hoá DNS giữa resolver và name server; p99 ngang UDP khi dùng lại kết nối. [[meta-2018-dns-over-tls]]
- **2019 · Dropbox:** fabric bốn plane; một switch hỏng chỉ còn chạm 16 rack. [[dropbox-2019-data-center-fabric]]
- **2019 · Stripe:** chạm trần 1.024 packet mỗi giây của VPC resolver, retry nhân tải lên 7 lần. [[stripe-2019-dns-vpc-resolver]]
- **2019 · GitHub:** packet kẹt hơn 100 ms vì cAdvisor giữ core trong một syscall. [[github-2019-network-stalls-kubernetes]]
- **2019 · monday.com:** proxy và DNS chung nhà cung cấp, hỏng cùng lúc; tách ra và dùng hai nhà DNS. [[monday-2019-multi-dns]]
- **2020 · Cloudflare:** conntrack đầy thì bỏ packet hợp lệ mà không báo lỗi rõ. [[cloudflare-2020-conntrack]]
- **2020 · Netflix:** gắn tên app vào flow log để thấy ai nói chuyện với ai. [[netflix-2020-vpc-flow-logs]]
- **2021 · Hulu:** DNS sau load balancer mất cả bốn IP cùng lúc; chuyển sang anycast. [[hulu-2021-anycast-dns]]
- **2021 · ASOS:** race của conntrack làm rơi query DNS, client chờ đúng 5 giây. [[asos-2021-aks-hieu-nang-phan-2]]
- **2021 · Facebook:** chạy BGP trong data center bằng agent tự viết, rollout như một service. [[meta-2021-bgp-data-center]]
- **2021 · Facebook:** backbone đứt, mọi DNS server cùng tự rút khỏi internet. [[meta-2021-outage-4-thang-10]]
- **2022 · Cloudflare:** đẩy từng record thay vì cả zone, từ 34 giây xuống 8 ms. [[cloudflare-2022-dns-build-improvement]]
- **2022→2024 · Cloudflare:** tách database DNS ra cluster riêng khi đang chạy. [[cloudflare-2024-migrate-dns-db]]
- **2024 · OpenAI:** control plane Kubernetes sập, DNS hỏng theo; cache DNS che lỗi 20 phút. [[openai-2024-su-co-12-12]]
- **2025 · LinkedIn:** DNS client tự viết trên mọi host, tự tách server lỗi. [[linkedin-2025-dns-caching-layer]]
- **2025 · Neon:** subnet hết IP vì CNI giữ dư địa chỉ trên mỗi node. [[neon-2025-aws-cni-outage]]
- **2025 · Neon:** cache DNS trên từng node, CoreDNS bớt 97% query. [[neon-2025-nodelocaldns]]
- **2025 · ClickHouse:** đo traffic từng kết nối bằng conntrack, tìm ra chi phí network. [[clickhouse-2025-kubenetmon]]
- **2026 · Cloudflare:** chữ ký DNSSEC của `.de` sai; resolver trả record cũ và tạm bỏ kiểm tra. [[cloudflare-2026-dnssec-de-tld]]
- **2026 · Jane Street:** mất network 15–25 phút làm lộ sáu bug quanh DNS, timeout và retry. [[janestreet-2026-network-maintenance-6-bugs]]
- **2026 · Railway:** ngắt nhà mạng thứ hai, không biết đó là đường ra cuối cùng. [[railway-2026-su-co-us-east]]

## Các lựa chọn và đánh đổi
**Client tìm DNS server nội bộ bằng gì?**

| Cách | Được | Mất | Nguồn |
|---|---|---|---|
| Ghi cứng IP từng server | Không phụ thuộc gì thêm | Không thêm server được, IP khó thu hồi | [[hulu-2021-anycast-dns]] |
| IP ảo trên load balancer | Thay server dễ | Load balancer hỏng là mất hết | [[hulu-2021-anycast-dns]] |
| Anycast qua BGP | Một IP cho mọi nơi, máy hỏng tự rời đi | Cần BGP; mọi máy có thể cùng rút một lúc | [[hulu-2021-anycast-dns]] [[github-2017-dns-infrastructure]] [[meta-2021-outage-4-thang-10]] |
| Cache ngay trên host hoặc node | Nhanh, bớt tải, sống qua lỗi ngắn | Thêm một agent ở mọi máy; che lỗi | [[linkedin-2025-dns-caching-layer]] [[neon-2025-nodelocaldns]] [[openai-2024-su-co-12-12]] |

**Dự phòng nhà cung cấp DNS công khai**

| Cách | Hợp khi | Cái giá | Nguồn |
|---|---|---|---|
| Hai nhà cung cấp cùng trả lời | Client là trình duyệt, không sửa được | Chỉ dùng được tính năng cả hai đều có; phải giữ hai bên giống nhau | [[monday-2019-multi-dns]] [[shopify-2020-dns-traffic-management]] |
| Client thử tên miền thứ hai | Mình viết client | Chỉ cứu được client của mình | [[algolia-2015-dns-fallback]] |
| Resolver trả record đã hết hạn | Mình chạy resolver | Dữ liệu có thể cũ | [[cloudflare-2026-dnssec-de-tld]] |

**Giới hạn ẩn hay gặp**

| Giới hạn | Dấu hiệu | Nguồn |
|---|---|---|
| Packet mỗi giây tới resolver của cloud | Một phần query `SERVFAIL`, CPU bình thường | [[stripe-2019-dns-vpc-resolver]] |
| Bảng conntrack đầy | Kết nối mới mất, `sendto()` báo EPERM | [[cloudflare-2020-conntrack]] |
| Race của conntrack với query A và AAAA | Chờ đúng 5 giây | [[asos-2021-aks-hieu-nang-phan-2]] |
| Một core bị giữ trong kernel | Latency nhảy theo chùm trên vài node | [[github-2019-network-stalls-kubernetes]] [[booking-2017-troubleshooting-dlb]] |
| Subnet hết IP | Pod không khởi động được | [[neon-2025-aws-cni-outage]] |

**Network trong data center:** Facebook, LinkedIn và Dropbox đều bỏ vài switch lớn để dùng nhiều switch nhỏ giống nhau, chia thành bốn plane độc lập. Hỏng một thiết bị thì mất ít hơn, đổi lại nhiều cáp hơn. [[meta-2014-data-center-fabric]] [[linkedin-2016-project-altair]] [[dropbox-2019-data-center-fabric]]

## Quy tắc rút ra
1. **Cần gạt dùng lúc hỏng phải nằm ngoài thứ đang hỏng.** DNS chung nhà với proxy thì không tránh được proxy. Công cụ nội bộ cần DNS thì không sửa được DNS. [[monday-2019-multi-dns]] [[meta-2021-outage-4-thang-10]]
2. **DNS nội bộ không nên phụ thuộc gì ở xa.** Giữ bản sao đủ dùng ở từng vùng. [[github-2017-dns-infrastructure]]
3. **Tính tích của các tầng retry.** DNS có retry ở ứng dụng, ở host và ở server. [[stripe-2019-dns-vpc-resolver]] [[janestreet-2026-network-maintenance-6-bugs]]
4. **Khi tất cả đều "không khoẻ" thì đừng cùng rút.** Trả về tất cả, hoặc giữ nguyên, vì có thể chính phép kiểm tra đang sai. [[shopify-2020-dns-traffic-management]] [[meta-2021-outage-4-thang-10]]
5. **Đo từ phía client.** Server DNS không thấy query bị rơi, và không biết client sắp lại danh sách IP. [[linkedin-2025-dns-caching-layer]] [[grab-2017-dns-go-cgo]]
6. **Biết mặc định của nền tảng.** `ndots: 5`, timeout 5 giây, thứ tự IP theo RFC 6724 đều là mặc định. [[asos-2021-aks-hieu-nang-phan-2]] [[linkedin-2025-dns-caching-layer]] [[grab-2017-dns-go-cgo]]
7. **Cache DNS vừa cứu vừa che.** Rollout phải chờ lâu hơn TTL mới kết luận là ổn. [[openai-2024-su-co-12-12]]
8. **Trước khi ngắt một đường, hỏi còn lại đường nào.** [[railway-2026-su-co-us-east]]

## Câu hỏi mở
- Tự rút khỏi network khi thấy mình không khoẻ có an toàn không? Hulu và GitHub dựa vào anycast để né máy hỏng; ở Facebook, chính cơ chế tự rút làm cả DNS biến mất. Không bài nào nói nên giữ lại tối thiểu bao nhiêu máy.
- Hai nhà cung cấp DNS có đáng không? monday.com và Shopify chọn có; Algolia từ chối vì mất tính năng riêng. Chưa bài nào đưa ra số lần nhà thứ hai thật sự cứu được.
- Tự viết DNS client (LinkedIn) hay dùng đồ có sẵn (Neon)? LinkedIn không nêu chi phí bảo trì.
- Client theo DNS mới sau bao lâu? Dropbox đo được 15 phút cho 90% traffic với TTL một phút [[dropbox-2018-traffic-infrastructure]]; Shopify và monday.com không đưa số đo của mình.
- Liên hệ: [[cdn-va-edge]], [[service-mesh-va-load-balancing]], [[do-tin-cay-va-multi-region]], [[su-co-va-postmortem]], [[cell-based-va-blast-radius]].
- Liên hệ: [[transport-protocol]] (TCP, QUIC và congestion control trên network đó).
