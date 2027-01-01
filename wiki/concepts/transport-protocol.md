---
type: concept
name: Transport protocol
sources: [meta-2014-proxygen, linkedin-2015-tcp-anycast, meta-2017-zero-protocol, stackoverflow-2017-https, linkedin-2017-tcp-hybla, meta-2018-fizz-tls13, uber-2019-quic, meta-2019-copa, gitlab-2019-tcp-keepalive, dropbox-2019-bbrv2-edge, cloudflare-2020-quiche-cubic, meta-2020-quic, pinterest-2021-su-co-oom-ios, cloudflare-2021-rest-sang-grpc-kubernetes, dropbox-2021-upload-windows-tcp, linkedin-2021-ambry-http2, loveholidays-2021-http3, mozilla-2022-firefox-outage, uber-2022-push-platform-grpc, dropbox-2023-http3-search, neon-2023-giam-round-trip-ket-noi, meta-2024-optimizing-rtc-bandwidth-estimation-machine-learning, zalando-2024-http3, kubernetes-2024-spdy-sang-websockets, meta-2026-metaroce-rdma-transport, meta-2026-media-over-quic-instagram-live, hostedgraphite-2020-grpc-deadline, clickhouse-2026-tail-latency-32ms]
---
# Transport protocol

## Bài toán
TCP, TLS, HTTP/2 và QUIC nằm dưới mọi request, và thường được để mặc định. Câu hỏi của trang này: **đổi chúng thì lợi bao nhiêu khi đo thật?**

Câu trả lời ngắn, theo các nguồn dưới đây: ở p50 gần như không thấy gì, ở p95 thì rõ. Lợi ích dồn về user có network kém, vì đó là nơi packet hay rớt.

Có ba chỗ để lấy lại thời gian:

- **Mở kết nối:** bớt round-trip trước byte đầu tiên.
- **Lúc mất packet:** đừng để một packet rớt chặn mọi request.
- **Tốc độ gửi:** congestion control quyết định gửi nhanh tới đâu.

## Diễn tiến theo thời gian
- **2014 · Facebook:** HTTP stack tự viết; thử nén header trên SPDY khi HTTP/2 còn là draft. [[meta-2014-proxygen]]
- **2015 · LinkedIn:** chứng minh TCP chạy được trên anycast, nhưng phải chia theo châu lục. [[linkedin-2015-tcp-anycast]]
- **2017 · Facebook:** Zero protocol: 0-RTT trên TCP, vì QUIC đòi đại tu hạ tầng. [[meta-2017-zero-protocol]]
- **2017 · Stack Overflow:** chuyển sang HTTPS chủ yếu để dùng được HTTP/2. [[stackoverflow-2017-https]]
- **2017 · LinkedIn:** HTTP/2 dồn hết vào một kết nối, nên đổi congestion control; Hybla hợp Ấn Độ và Trung Quốc. [[linkedin-2017-tcp-hybla]]
- **2018 · Facebook:** TLS 1.3 thay Zero protocol; 0-RTT chỉ cho request được đánh dấu. [[meta-2018-fizz-tls13]]
- **2019 · Uber:** QUIC trong app, bớt 10–30% tail latency so với TCP. [[uber-2019-quic]]
- **2019 · Facebook:** COPA trên QUIC cho live video, so với CUBIC và BBR. [[meta-2019-copa]]
- **2019 · GitLab:** keepalive bị bỏ qua khi kết nối có TLS, log CI mất sau 10 phút im lặng. [[gitlab-2019-tcp-keepalive]]
- **2019 · Dropbox:** BBRv2 mất packet ít hơn BBRv1 bốn lần, đổi lại chậm hơn một phần. [[dropbox-2019-bbrv2-edge]]
- **2020 · Cloudflare:** CUBIC và HyStart++ trong thư viện QUIC, hơn TCP khi mất packet. [[cloudflare-2020-quiche-cubic]]
- **2020 · Facebook:** hơn 75% traffic đi QUIC; regression đến từ heuristic của app. [[meta-2020-quic]]
- **2020→2021 · Pinterest:** bật HTTP/2 ở server làm app iOS hết bộ nhớ, gần một năm sau mới bật lại. [[pinterest-2021-su-co-oom-ios]]
- **2020 · Hosted Graphite:** `TCP_USER_TIMEOUT` cho kết nối đang mở, `tcp_syn_retries` cho lúc mở kết nối. [[hostedgraphite-2020-grpc-deadline]]
- **2021 · Cloudflare:** REST sang gRPC, ứng dụng gần như không nhanh hơn. [[cloudflare-2021-rest-sang-grpc-kubernetes]]
- **2021 · Dropbox:** NIC đảo thứ tự packet, TCP của Windows tưởng là mất packet. [[dropbox-2021-upload-windows-tcp]]
- **2021 · LinkedIn:** HTTP/2 giữa các tầng của Ambry, 30 kết nối còn 4. [[linkedin-2021-ambry-http2]]
- **2021 · loveholidays:** HTTP/3 bớt 18% TTFB nhưng chỉ 1–2% LCP. [[loveholidays-2021-http3]]
- **2022 · Mozilla:** cloud tự bật HTTP/3 làm Firefox treo trên toàn cầu. [[mozilla-2022-firefox-outage]]
- **2022 · Uber:** push sang gRPC; message lớn chặn heartbeat trong cùng stream. [[uber-2022-push-platform-grpc]]
- **2022→2023 · Dropbox:** HTTP/3 so với HTTP/2 trên user thật: p50 bớt 4%, p95 bớt 21%. [[dropbox-2023-http3-search]]
- **2023 · Neon:** mở kết nối Postgres từ chín round-trip còn bốn. [[neon-2023-giam-round-trip-ket-noi]]
- **2024 · Meta:** ML phân biệt packet rớt ngẫu nhiên với nghẽn trong cuộc gọi. [[meta-2024-optimizing-rtc-bandwidth-estimation-machine-learning]]
- **2024 · Zalando:** HTTP/3 cho media; 36,6% user dùng được. [[zalando-2024-http3]]
- **2024 · Kubernetes:** `kubectl` bỏ SPDY vì proxy hiện đại không còn hỗ trợ. [[kubernetes-2024-spdy-sang-websockets]]
- **2026 · Meta:** MetaRoCE: transport RDMA nhiều path cho training AI. [[meta-2026-metaroce-rdma-transport]]
- **2026 · Meta:** Media over QUIC cho Instagram Live, mỗi phiên đua TCP với QUIC. [[meta-2026-media-over-quic-instagram-live]]
- **2026 · ClickHouse:** kết nối nằm yên bị đưa congestion window về ban đầu; gom packet nhỏ để khỏi thêm round-trip. [[clickhouse-2026-tail-latency-32ms]]

## Các lựa chọn và đánh đổi
**HTTP/3 (QUIC) lợi bao nhiêu so với HTTP/2?** Cột cuối là nhận định của wiki về cách đo.

| Ai đo | Kết quả | Tin được tới đâu | Nguồn |
|---|---|---|---|
| Dropbox, web | p50 −4%, p95 −21% | Cao: cùng một user gửi cả hai, endpoint rỗng | [[dropbox-2023-http3-search]] |
| Uber, app | Tail −10 tới −30% | Cao: A/B ở mọi thành phố có Uber | [[uber-2019-quic]] |
| Facebook, app | Tail −20% cho request động | Khá: số lớn, gồm cả phần tự chỉnh app | [[meta-2020-quic]] |
| loveholidays, web | TTFB −18%, LCP −1 tới −2% | Vừa: hai nhóm user khác nhau, nhóm HTTP/3 đã ở trang thứ hai | [[loveholidays-2021-http3]] |
| Zalando, media | Trung bình −94% | Thấp: không nêu cách đo, khó tin chỉ do giao thức | [[zalando-2024-http3]] |
| Cloudflare, lab | Ngang khi không mất packet, hơn khi có mất | Chỉ là lab | [[cloudflare-2020-quiche-cubic]] |

**Chọn congestion control nào?** Không có một đáp án cho mọi network.

| Thuật toán | Hợp khi | Cái giá | Nguồn |
|---|---|---|---|
| CUBIC | Mặc định, ít mất packet | Rớt packet lẻ cũng tưởng là nghẽn | [[dropbox-2021-upload-windows-tcp]] [[cloudflare-2020-quiche-cubic]] |
| Hybla | Đường xa, RTT lớn | Nơi khác lợi không đáng kể | [[linkedin-2017-tcp-hybla]] |
| BBRv1 | Cần throughput | Mất nhiều packet, lấn kết nối dùng CUBIC | [[dropbox-2019-bbrv2-edge]] |
| BBRv2 | Muốn nhanh hơn CUBIC mà bớt lấn | Chậm hơn BBRv1 một phần | [[dropbox-2019-bbrv2-edge]] |
| COPA | Live video, cần cả throughput lẫn RTT thấp | Gửi lại nhiều ở 10% user cuối | [[meta-2019-copa]] |

**Mấy kết nối?** Trình duyệt dùng một kết nối HTTP/2 cho mỗi origin. Giữa các service thì một là chưa đủ: Ambry cần 4 mới gần hết throughput. [[linkedin-2021-ambry-http2]]

**Hỏng kiểu gì khi đổi giao thức?**

| Chuyện đã xảy ra | Vì sao khó thấy | Nguồn |
|---|---|---|
| Firefox treo toàn cầu | Cloud đổi mặc định sang HTTP/3, không ai deploy gì | [[mozilla-2022-firefox-outage]] |
| App iOS hết bộ nhớ | Bật HTTP/2 ở server làm lộ bug có sẵn ở client | [[pinterest-2021-su-co-oom-ios]] |
| Video chọn nét quá sức | App đoán bandwidth theo thói quen của TCP | [[meta-2020-quic]] |
| Log CI biến mất | Thêm TLS làm keepalive tự tắt | [[gitlab-2019-tcp-keepalive]] |
| Upload chậm trên một hệ điều hành | NIC ở server đảo thứ tự packet | [[dropbox-2021-upload-windows-tcp]] |
| `kubectl exec` hỏng qua proxy | Hệ sinh thái bỏ SPDY | [[kubernetes-2024-spdy-sang-websockets]] |

## Quy tắc rút ra
1. **Nhìn p95, chia theo vùng.** Trung bình và p50 giấu gần hết lợi ích. [[dropbox-2023-http3-search]] [[linkedin-2017-tcp-hybla]]
2. **Chỉnh TCP cho tốt rồi mới so.** Lợi ích của QUIC ở Uber từ 50% còn 10–30% khi TCP được kết thúc gần user. [[uber-2019-quic]]
3. **Đo tới thứ user cảm nhận.** TTFB bớt 18% mà trang chỉ nhanh thêm 1–2%, vì phần còn lại là JavaScript. [[loveholidays-2021-http3]]
4. **HTTP/2 không hết head-of-line blocking, chỉ dời xuống TCP.** QUIC gỡ được phần lớn, nhưng các stream chung packet, hoặc message chung stream, vẫn chặn nhau. [[uber-2019-quic]] [[zalando-2024-http3]] [[uber-2022-push-platform-grpc]]
5. **0-RTT chỉ đáng khi hay phải mở kết nối mới**, như lúc mở app; và chỉ cho request chạy hai lần vẫn an toàn. [[meta-2017-zero-protocol]] [[meta-2018-fizz-tls13]] [[dropbox-2023-http3-search]]
6. **Luôn giữ đường lùi về TCP.** UDP bị chặn ở một số nơi, và phần lớn user có thể vẫn ở HTTP/2. [[meta-2026-media-over-quic-instagram-live]] [[zalando-2024-http3]]
7. **Đổi giao thức là một lần deploy**, kể cả khi người đổi là nhà cung cấp. Đặt tường minh, đừng để "default". [[mozilla-2022-firefox-outage]] [[pinterest-2021-su-co-oom-ios]]
8. **Tin packet, đừng tin cấu hình.** Keepalive đã đặt mà không được gửi; congestion window không lớn dù bên nhận còn chỗ. [[gitlab-2019-tcp-keepalive]] [[dropbox-2021-upload-windows-tcp]]

## Câu hỏi mở
- HTTP/3 tốn thêm bao nhiêu CPU ở server? Facebook và Zalando đều nói là có, không ai đưa số so sánh.
- Ai chịu thiệt khi một công ty chọn thuật toán nhanh hơn? Dropbox đo mất packet và RTT của chính mình; chưa nguồn nào đo phần bị lấn của kết nối khác.
- Hybla (LinkedIn) và BBR (Dropbox) đều thắng mặc định ở chỗ mình đo, nhưng chưa nguồn nào so hai thứ này với nhau.
- PoP gần user có ích tới đâu? Uber kết luận là ít khi sóng di động là bottleneck, rồi lại thấy PoP của Google giúp TCP nhanh lên rõ. [[uber-2019-quic]]
- Liên hệ: [[cdn-va-edge]], [[dns-va-network]], [[he-thong-do-tre-thap]], [[batching-va-round-trip]], [[rpc-va-schema-evolution]].
