---
type: concept
name: CDN và edge
sources: [meta-2009-live-feed-inauguration, cloudflare-2026-500-tbps-16-nam, meta-2017-edge-fabric, stackoverflow-2017-https, dropbox-2017-edge-network, meta-2015-live-video-broadcasting, netflix-2017-content-popularity, slack-2017-flannel-edge-cache, cloudflare-2017-rate-limiting, dropbox-2018-traffic-infrastructure, wix-2021-hieu-nang-website-ha-tang, spotify-2020-cdn-services, shopify-2022-mobius-unified-edge, canva-2024-su-co-api-gateway, discord-2026-voice-edge, cloudflare-2026-gen13-servers, fastly-2026-gini-edge-capacity, railway-2026-su-co-cache-du-lieu-user, railway-2026-cdn-rust-wasm, linkedin-2015-tcp-anycast, uber-2019-quic, dropbox-2019-bbrv2-edge, loveholidays-2021-http3, zalando-2024-http3]
---
# CDN và edge

## Bài toán
User ở xa data center thì mỗi round trip đều đắt, và một request HTTPS cần vài round trip mới bắt đầu có dữ liệu. Edge là các điểm (PoP) đặt gần user để rút ngắn đoạn đó.

Ba câu hỏi:

- **Mua CDN hay tự dựng?**
- **Đẩy việc gì ra edge?** File tĩnh thì dễ. HTML, luật bảo mật, cuộc gọi voice thì khó hơn nhiều.
- **Đưa user tới PoP nào?** PoP gần trên bản đồ chưa chắc gần trên network.

## Diễn tiến theo thời gian
- **2009 · Facebook:** đẩy feed công khai qua CDN; response rỗng bị cache làm client lặp mãi. [[meta-2009-live-feed-inauguration]]
- **2010→2026 · Cloudflare:** từ một transit lên hơn 330 thành phố; phần lớn capacity để dành cho DDoS. [[cloudflare-2026-500-tbps-16-nam]]
- **2013→2017 · Facebook:** controller dời traffic khỏi link sắp đầy, vì BGP không biết capacity. [[meta-2017-edge-fabric]]
- **2013→2017 · Stack Overflow:** một data center thì nhờ CDN kết thúc TLS gần user; đo bằng traffic thật trước khi chọn. [[stackoverflow-2017-https]]
- **2014→2016 · Dropbox:** tự xây edge, từ 5 lên 14 PoP, TLS kết thúc tại PoP. [[dropbox-2017-edge-network]]
- **2015 · Facebook:** edge gộp các request trùng khi hàng triệu người xem cùng một đoạn live. [[meta-2015-live-video-broadcasting]]
- **2015 · LinkedIn:** anycast theo châu lục để chọn PoP, tỉ lệ chọn sai ở Mỹ từ 31% còn 10%. [[linkedin-2015-tcp-anycast]]
- **2016→2017 · Netflix:** chọn file nào nằm gần người xem theo độ phổ biến của từng file. [[netflix-2017-content-popularity]]
- **2017 · Slack:** cache có logic ứng dụng đặt ở PoP, payload khởi động giảm tới 44 lần. [[slack-2017-flannel-edge-cache]]
- **2017 · Cloudflare:** đếm rate limit riêng trong từng PoP, không gom về trung tâm. [[cloudflare-2017-rate-limiting]]
- **2018 · Dropbox:** so bốn cách đưa user tới PoP; hướng tới bản đồ dựng từ số đo của client. [[dropbox-2018-traffic-infrastructure]]
- **2019→2021 · Wix:** tách dữ liệu riêng của khách khỏi HTML, nhờ đó HTML cache được ở CDN. [[wix-2021-hieu-nang-website-ha-tang]]
- **2019 · Uber:** PoP gần user không cứu được chặng sóng di động, nhưng làm TCP đuổi gần kịp QUIC. [[uber-2019-quic]]
- **2019 · Dropbox:** so BBRv2, BBRv1 và CUBIC trên một PoP thật. [[dropbox-2019-bbrv2-edge]]
- **2020 · Spotify:** gom CDN của các squad về một đường tự phục vụ trên Fastly. [[spotify-2020-cdn-services]]
- **2021 · loveholidays:** bật HTTP/3 ở Fastly, chỉ 18% user dùng được. [[loveholidays-2021-http3]]
- **2022 · Shopify:** gộp hơn sáu đường vào thành một edge và một lớp routing. [[shopify-2022-mobius-unified-edge]]
- **2024 · Canva:** CDN gộp 270.000 request chờ một file, thả ra cùng lúc và làm sập API. [[canva-2024-su-co-api-gateway]]
- **2024 · Zalando:** phục vụ mọi media bằng HTTP/3 từ CloudFront, 36,6% user dùng. [[zalando-2024-http3]]
- **2025→2026 · Discord:** dời voice sang 300 thành phố; PoP gần nhất có khi làm cuộc gọi tệ hơn. [[discord-2026-voice-edge]]
- **2026 · Cloudflare:** server edge gấp đôi core chỉ có ích sau khi viết lại proxy bằng Rust. [[cloudflare-2026-gen13-servers]]
- **2026 · Fastly:** đoán CPU của PoP từ mức tập trung của traffic. [[fastly-2026-gini-edge-capacity]]
- **2026 · Railway:** một lần đổi cấu hình ở CDN làm user thấy trang của người khác trong 52 phút. [[railway-2026-su-co-cache-du-lieu-user]]
- **2026 · Railway:** tự xây CDN; luật ở edge là WASM, đổi mà không rớt kết nối. [[railway-2026-cdn-rust-wasm]]

## Các lựa chọn và đánh đổi
**Mua hay tự dựng?**

| Cách | Hợp khi | Cái giá | Nguồn |
|---|---|---|---|
| Mua CDN, cấu hình bằng code | Cần cache, TLS gần user, chống DDoS | Lệ thuộc cách làm của vendor; cấu hình sai là lộ dữ liệu | [[stackoverflow-2017-https]] [[spotify-2020-cdn-services]] [[railway-2026-su-co-cache-du-lieu-user]] |
| Mua edge, tự giữ lớp routing phía sau | Nhiều ứng dụng, nhiều cluster, muốn dời traffic ngay | Thêm một lớp mà mọi thứ đi qua | [[shopify-2022-mobius-unified-edge]] |
| Chạy phần mềm của mình trên PoP của người khác | Cần nhiều địa điểm, việc không phải HTTP | Máy bị thu hồi theo lịch của họ; phải debug chung | [[discord-2026-voice-edge]] |
| Tự dựng PoP | Traffic rất lớn, hoặc edge là một phần sản phẩm | Phần cứng, BGP, peering đều tự lo | [[dropbox-2017-edge-network]] [[railway-2026-cdn-rust-wasm]] [[meta-2017-edge-fabric]] |

**Đẩy việc gì ra edge?**

| Việc | Vì sao ở edge | Coi chừng | Nguồn |
|---|---|---|---|
| Kết thúc TCP và TLS | Bớt round trip đường dài | Cần kết nối giữ sẵn về data center | [[dropbox-2017-edge-network]] [[dropbox-2018-traffic-infrastructure]] |
| File và video | Nhiều người xin cùng một thứ | Nhiều miss cùng lúc dồn về origin | [[meta-2015-live-video-broadcasting]] [[netflix-2017-content-popularity]] |
| HTML | Trang hiện sớm | Phải tách phần riêng của từng người | [[wix-2021-hieu-nang-website-ha-tang]] |
| Chặn và giới hạn | Traffic xấu không tới được server | Đếm theo từng PoP nên chỉ gần đúng | [[cloudflare-2017-rate-limiting]] |
| Logic ứng dụng | Giảm việc lặp lại cho backend | Cache phải hiểu dữ liệu của ứng dụng | [[slack-2017-flannel-edge-cache]] |
| Voice, video trực tiếp | Mỗi ms đều nghe thấy | Một cuộc gọi chỉ ở một nơi | [[discord-2026-voice-edge]] |

**Đưa user tới PoP bằng gì?**

| Cách | Mạnh | Yếu | Nguồn |
|---|---|---|---|
| Anycast | Đơn giản, tự failover | Không biết latency, khó dời traffic | [[dropbox-2018-traffic-infrastructure]] [[railway-2026-cdn-rust-wasm]] |
| GeoDNS | Điều khiển được | Đoán vị trí; client giữ DNS lâu hơn TTL | [[dropbox-2018-traffic-infrastructure]] |
| Số đo từ client | Đúng thứ user cảm nhận | Cần pipeline dữ liệu riêng | [[dropbox-2018-traffic-infrastructure]] |

## Quy tắc rút ra
1. **Kết thúc TLS gần user trước khi nghĩ tới cache.** Lợi ích có cả với request không cache được. [[dropbox-2017-edge-network]]
2. **PoP gần chỉ tốt khi đường tới đó còn chỗ.** Kiểm tra peering với ISP lớn trước khi dời traffic. [[discord-2026-voice-edge]] [[meta-2017-edge-fabric]]
3. **Chỉ cache thứ giống nhau cho mọi người.** Response riêng phải tự ghi `Cache-Control: private` hoặc `no-store`. [[wix-2021-hieu-nang-website-ha-tang]] [[railway-2026-su-co-cache-du-lieu-user]]
4. **Gộp request trùng, nhưng đặt timeout cho request gốc.** Một file kẹt sẽ giữ mọi người chờ rồi thả ra cùng lúc. [[meta-2015-live-video-broadcasting]] [[canva-2024-su-co-api-gateway]]
5. **Thay đổi ở edge phải rollout từng phần.** Nó chạm mọi khách cùng lúc. [[railway-2026-su-co-cache-du-lieu-user]] [[railway-2026-cdn-rust-wasm]]
6. **Đừng trông vào DNS để rút traffic nhanh.** TTL một phút vẫn có thể cần 15 phút để rút 90%. [[dropbox-2018-traffic-infrastructure]] [[shopify-2022-mobius-unified-edge]]
7. **Thứ mà edge cần để chạy thì không được đi qua edge.** [[shopify-2022-mobius-unified-edge]]
8. **Giữ đường nội bộ ở trong nhà.** Gọi API nội bộ qua domain công khai là đi vòng ra CDN rồi quay lại. [[stackoverflow-2017-https]]

## Câu hỏi mở
- Tự dựng rẻ hơn mua từ mức nào? Dropbox và Railway đều nói tự xây hợp hơn, nhưng không bài nào đưa ra chi phí.
- Có nhiều PoP thì anycast có đủ tốt không? Dropbox 2018 (20 PoP) đoán rằng anycast khá lên khi PoP tăng; Railway 2026 (60 PoP) vẫn phải chỉnh tay theo ISP.
- Đặt một cuộc gọi nhiều nước ở đâu? Discord để việc này cho giai đoạn sau.
- Vendor CDN hỏng thì sao? Stack Overflow cài sẵn cùng chứng chỉ ở load balancer để failover; các nguồn còn lại ít nói tới.
- Liên hệ: [[cache-va-invalidation]], [[service-mesh-va-load-balancing]], [[do-tin-cay-va-multi-region]], [[load-shedding-va-backpressure]], [[hot-partition-va-thundering-herd]], [[api-gateway-va-bff]].
- Liên hệ: [[dns-va-network]] (DNS công khai và network đứng sau edge).
- Liên hệ: [[transport-protocol]] (giao thức giữa user và edge).
