---
type: concept
name: Service mesh và load balancing
sources: [meta-2016-dhcplb-load-balancer, vimeo-2016-bounded-load-consistent-hashing, monzo-2019-linkerd-sang-envoy, shopify-2017-checkout-throttle-phan-1, alibaba-2018-slb-dpdk, meta-2018-katran-l4-load-balancer, github-2018-glb-director, allegro-2020-service-mesh-envoy-control, snap-2020-service-mesh-multicloud, dropbox-2019-bandaid-load-balancing, slack-2021-websocket-sang-envoy, airbnb-2025-nang-cap-istio, dropbox-2020-nginx-sang-envoy, achievers-2022-service-mesh-phan-1, uber-2024-can-tai-hardware-khac-nhau, uber-2022-dynamic-subsetting, flyio-2022-consul-toan-cau, linkedin-2025-service-discovery-kafka-xds, doordash-2024-zone-aware-routing, zalando-2026-client-side-load-balancing, stripe-2026-data-plane-proxy, shopify-2017-checkout-throttle-phan-2, dropbox-2018-traffic-infrastructure, grab-2017-dns-go-cgo, hulu-2021-anycast-dns]
---
# Service mesh và load balancing

## Bài toán
Service A muốn gọi service B. Phải trả lời ba câu: B đang nằm ở những máy nào, chọn máy nào trong số đó, và ai lo retry, mTLS, số đo.

- **Service mesh** đưa các việc này ra khỏi code, vào một proxy đứng cạnh service. Đổi lại có thêm một thứ phải chạy, nâng cấp và debug ở mọi pod.
- **Load balancing** khó hơn "chia đều": chia đều request chưa chắc đều CPU, và mỗi proxy chỉ thấy phần traffic của chính nó.

## Diễn tiến theo thời gian
- **2016 · Facebook:** ECMP không nhìn tải nên DHCP dồn về server gần nhất; đặt thêm dhcplb chọn server bằng hash. [[meta-2016-dhcplb-load-balancer]]
- **2016 · Vimeo:** consistent hashing có trần tải, giữ cache mà video hot không dồn vào một server. [[vimeo-2016-bounded-load-consistent-hashing]]
- **2016→2019 · Monzo:** Linkerd là phần lớn nhất của p99; đổi sang Envoy, giữ nguyên giao diện để quay lại được. [[monzo-2019-linkerd-sang-envoy]]
- **2017 · Shopify:** throttle checkout ngay ở Nginx; queue thật ra là bốc thăm. [[shopify-2017-checkout-throttle-phan-1]]
- **2017 · Alibaba:** L4 load balancer trên DPDK, sync session qua multicast để đổi máy không đứt kết nối. [[alibaba-2018-slb-dpdk]]
- **2017 · Shopify:** phần 2: mỗi load balancer tự tính ngưỡng cho queue checkout, không cần datastore chung. [[shopify-2017-checkout-throttle-phan-2]]
- **2017 · Grab:** client sắp lại IP theo RFC 6724, làm lệch tải giữa các node của ELB. [[grab-2017-dns-go-cgo]]
- **2018 · Facebook:** Katran chạy trong kernel bằng XDP, ở ngay trên máy backend. [[meta-2018-katran-l4-load-balancer]]
- **2018 · GitHub:** director không giữ state; packet tới nhầm proxy được chuyển sang proxy thứ hai. [[github-2018-glb-director]]
- **2018→2020 · Allegro:** mesh trên Mesos và VM, tự viết control plane, bật từng service bằng flag. [[allegro-2020-service-mesh-envoy-control]]
- **2018→2020 · Snap:** mesh trải hai cloud, config sinh từ một chỗ và canary trước khi đẩy hết. [[snap-2020-service-mesh-multicloud]]
- **2018 · Dropbox:** chọn PoP cho user bằng anycast, GeoDNS, rồi thử bản đồ dựng từ số đo của client. [[dropbox-2018-traffic-infrastructure]]
- **2019 · Dropbox:** backend tự báo tải trong response header. [[dropbox-2019-bandaid-load-balancing]]
- **2019→2021 · Slack:** HAProxy sang Envoy cho websocket, vì đổi backend không cần reload. [[slack-2021-websocket-sang-envoy]]
- **2019→2025 · Airbnb:** nâng Istio 14 lần; platform chèn phiên bản, team không phải làm gì. [[airbnb-2025-nang-cap-istio]]
- **2020 · Dropbox:** thay Nginx bằng Envoy ở edge. [[dropbox-2020-nginx-sang-envoy]]
- **2020→2022 · Achievers:** Istio cho cả mesh lẫn gateway; sidecar làm lệch autoscale và thứ tự khởi động. [[achievers-2022-service-mesh-phan-1]]
- **2020→2024 · Uber:** request chia đều tới 0,1% mà CPU vẫn lệch vì máy khác đời; cân theo tải backend tự báo. [[uber-2024-can-tai-hardware-khac-nhau]]
- **2021 · Hulu:** DNS bỏ load balancer, dùng anycast và dnsdist. [[hulu-2021-anycast-dns]]
- **2022 · Uber:** cỡ subset tự tính theo phần traffic của từng proxy. [[uber-2022-dynamic-subsetting]]
- **2022 · Fly.io:** một cluster Consul toàn cầu không hợp; mỗi máy giữ bản sao trong SQLite. [[flyio-2022-consul-toan-cau]]
- **2022→2025 · LinkedIn:** discovery rời ZooKeeper sang Kafka và Observer, p99 lan truyền từ 30 giây còn 5 giây. [[linkedin-2025-service-discovery-kafka-xds]]
- **2024 · DoorDash:** zone-aware routing chỉ có ích khi không còn load balancer nào ở giữa. [[doordash-2024-zone-aware-routing]]
- **2026 · Zalando:** đưa load balancing vào trong process cho một đường fan-out, đo tải bằng thời gian bận. [[zalando-2026-client-side-load-balancing]]
- **2026 · Stripe:** thay Envoy bằng proxy tự viết, mỗi host một kết nối. [[stripe-2026-data-plane-proxy]]

## Các lựa chọn và đánh đổi
**Đặt load balancer ở đâu**

| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Load balancer chung | Một chỗ để chạy và sửa | Mọi bên chung số phận, khó biết lỗi của ai | [[zalando-2026-client-side-load-balancing]] |
| Proxy mỗi host | Ít bản phải chạy | Che mất ai đang gọi | [[monzo-2019-linkerd-sang-envoy]] |
| Sidecar mỗi pod | Phân quyền được theo service | Ảnh hưởng autoscale, thứ tự khởi động, nâng cấp | [[achievers-2022-service-mesh-phan-1]] |
| Trong process | Bớt một chặng, thấy hết số đo | Team tự gánh mọi lỗi | [[zalando-2026-client-side-load-balancing]] |

**Chọn máy theo gì**

| Tín hiệu | Hợp khi | Hỏng khi | Nguồn |
|---|---|---|---|
| Hash theo khoá | Backend có cache riêng | Một khoá quá hot | [[vimeo-2016-bounded-load-consistent-hashing]] |
| Request đang mở, proxy tự đếm | Ít proxy, máy giống nhau | Proxy không thấy traffic của proxy khác | [[uber-2022-dynamic-subsetting]] |
| Backend tự báo tải | Máy khác đời, nhiều proxy | Backend phải sửa code | [[uber-2024-can-tai-hardware-khac-nhau]] [[dropbox-2019-bandaid-load-balancing]] |
| Thời gian bận | Request nặng nhẹ rất khác nhau | Phải tự cài và tinh chỉnh | [[zalando-2026-client-side-load-balancing]] |

**Đổi máy ở L4 mà không đứt kết nối:** sync session giữa các máy [[alibaba-2018-slb-dpdk]], hoặc không giữ state và cho packet thử lần hai [[github-2018-glb-director]].

## Quy tắc rút ra
1. **Đo CPU, đừng đo số request.** Chia đều request chỉ đúng khi máy và request giống nhau. [[uber-2024-can-tai-hardware-khac-nhau]] [[zalando-2026-client-side-load-balancing]]
2. **Tín hiệu tải phải biết phai.** Không thì máy từng bận sẽ bị bỏ quên mãi. [[dropbox-2019-bandaid-load-balancing]] [[uber-2024-can-tai-hardware-khac-nhau]]
3. **Discovery chọn sẵn sàng, không chọn consistency.** Dữ liệu cũ vài giây vẫn hơn không có. [[linkedin-2025-service-discovery-kafka-xds]] [[flyio-2022-consul-toan-cau]] [[zalando-2026-client-side-load-balancing]]
4. **Mesh phải nâng cấp được mà không cần team ứng dụng.** [[airbnb-2025-nang-cap-istio]]
5. **Config của mesh cũng cần canary.** [[snap-2020-service-mesh-multicloud]]
6. **Vào mesh từng service, có flag để lùi.** [[allegro-2020-service-mesh-envoy-control]] [[monzo-2019-linkerd-sang-envoy]]
7. **Đếm số kết nối.** Mỗi bên nối tới mọi bên thì proxy hết bộ nhớ trước khi hết CPU. [[uber-2022-dynamic-subsetting]] [[stripe-2026-data-plane-proxy]]

## Câu hỏi mở
- Envoy là lựa chọn của phần lớn nguồn ở đây, nhưng Stripe đã rời nó sau gần mười năm. Chưa rõ ở quy mô nào thì việc tự viết proxy đáng công.
- Zone-aware routing tiết kiệm tiền network nhưng làm vỡ cache theo khoá. DoorDash thấy lợi, Zalando đang tắt và chưa có câu trả lời.
- Airbnb định thử ambient mode để bỏ sidecar; wiki chưa có nguồn nào chạy nó trong production.
- Liên hệ: [[api-gateway-va-bff]], [[rpc-va-schema-evolution]], [[data-placement-va-locality]], [[load-shedding-va-backpressure]], [[failover-va-replica]].
- Liên hệ: [[cdn-va-edge]] (đưa user tới PoP trước khi chia tải bên trong).
