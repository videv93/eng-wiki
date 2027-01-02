---
type: concept
name: Timeout và tail latency
sources: [netflix-2012-fault-tolerance, linkedin-2013-numa-zone-reclaim, linkedin-2015-p99-microburst, janestreet-2015-lower-latency-gc, linkedin-2016-followfeed, grab-2018-database-timeout-rails, linkedin-2018-feed-chiu-tai-dinh, doordash-2018-enforce-timeout, dropbox-2019-courier-grpc, grab-2019-context-deadline, stripe-2019-dns-vpc-resolver, github-2019-network-stalls-kubernetes, uber-2019-quic, amazon-2019-timeout-retry-jitter, shopify-2020-circuit-breaker-cau-hinh-sai, hostedgraphite-2020-grpc-deadline, asos-2021-aks-hieu-nang-phan-2, zalando-2023-chon-timeout, allegro-2024-kafka-tail-latency-ebpf, meta-2024-tail-utilization-ads-inference, gusto-2025-retry-storm-webhook, pinterest-2025-search-mot-phan-trieu, globalpayments-2025-request-hedging, uber-2026-chong-retry-storm, janestreet-2026-network-maintenance-6-bugs, scylladb-2026-connection-storm, zalando-2026-thundering-herd-circuit-breaker, clickhouse-2026-tail-latency-32ms]
---
# Timeout và tail latency

## Bài toán
Một dependency **chậm** nguy hiểm hơn một dependency chết. Lỗi thì trả về ngay, còn chậm thì giữ thread, kết nối và bộ nhớ cho tới khi cạn, rồi kéo theo cả những đường đang khoẻ.

Chậm hiếm cũng không hiếm như vẻ ngoài. Một request của user gọi 10 request con, mỗi cái có 1% khả năng chậm, thì gần 10% user gặp chậm. [[linkedin-2015-p99-microburst]]

Trang này trả lời hai câu:

1. **Chờ bao lâu thì bỏ,** và bỏ rồi làm gì?
2. **Vì sao đuôi chậm,** khi phần lớn request vẫn nhanh?

Cắt tải khi hệ thống quá sức nằm ở [[load-shedding-va-backpressure]]. Latency cỡ micro giây của sàn giao dịch ở [[he-thong-do-tre-thap]].

## Diễn tiến theo thời gian
- **2012 · Netflix:** mỗi dependency một thread pool, hai tầng timeout, có circuit breaker và fallback. [[netflix-2012-fault-tolerance]]
- **2013 · LinkedIn:** cờ zone reclaim của Linux đẩy dữ liệu đang dùng ra đĩa; tắt đi thì lỗi còn một phần tư. [[linkedin-2013-numa-zone-reclaim]]
- **2015 · LinkedIn:** p99 xấu vì đường truyền đầy trong chốc lát; hedging sẽ làm nặng thêm. [[linkedin-2015-p99-microburst]]
- **2015 · Jane Street:** cho ứng dụng tự chọn lúc chạy GC, tail latency giảm 3 lần. [[janestreet-2015-lower-latency-gc]]
- **2016 · LinkedIn:** FollowFeed gửi request trùng tới 1–3 replica, lấy cái về trước. [[linkedin-2016-followfeed]]
- **2018 · Grab:** một database phụ chết, `read_timeout` mặc định 30 phút giữ hết thread của app. [[grab-2018-database-timeout-rails]]
- **2018 · LinkedIn:** request queue dài hơn mức client còn chờ thì chỉ làm việc thừa; 5.000 còn 500. [[linkedin-2018-feed-chiu-tai-dinh]]
- **2018 · DoorDash:** `statement_timeout` từ 30 giây còn 2 giây, hạ dần trong một năm. [[doordash-2018-enforce-timeout]]
- **2019 · Dropbox:** Courier bắt buộc khai báo deadline, và truyền nó tới tận câu SQL. [[dropbox-2019-courier-grpc]]
- **2019 · Grab:** timeout của service trên dài hơn tổng của service dưới, tính cả retry. [[grab-2019-context-deadline]]
- **2019 · Stripe:** retry ở nhiều tầng DNS nhân tải lên trung bình 7 lần. [[stripe-2019-dns-vpc-resolver]]
- **2019 · GitHub:** cAdvisor đọc thống kê bộ nhớ, chặn network hơn 100 ms. [[github-2019-network-stalls-kubernetes]]
- **2019 · Uber:** QUIC thay TCP trên sóng di động, tail latency bớt 10–30%. [[uber-2019-quic]]
- **2019 · Amazon:** chọn tỉ lệ timeout nhầm trước, rồi tra percentile; retry ở một tầng; jitter. [[amazon-2019-timeout-retry-jitter]]
- **2020 · Shopify:** cùng một circuit breaker, đổi hai tham số thì phần công suất phải bù từ 263% còn 4%. [[shopify-2020-circuit-breaker-cau-hinh-sai]]
- **2020 · Hosted Graphite:** đặt deadline cho gRPC mà vẫn treo tới 20 phút, vì kẹt ở TCP. [[hostedgraphite-2020-grpc-deadline]]
- **2021 · ASOS:** request chờ đúng 5 giây vì packet DNS bị kernel bỏ. [[asos-2021-aks-hieu-nang-phan-2]]
- **2023 · Zalando:** timeout mở kết nối khác timeout request; p99 sát p50 thì đừng retry. [[zalando-2023-chon-timeout]]
- **2024 · Allegro:** một lần ghi chậm giữ lock, kéo cả hàng request Kafka phía sau. [[allegro-2024-kafka-tail-latency-ebpf]]
- **2024 · Meta:** cân lại tải giữa các server, p99 giảm một nửa. [[meta-2024-tail-utilization-ads-inference]]
- **2025 · Gusto:** endpoint chết giữ worker đủ 10 giây mỗi lần retry, webhook khoẻ cũng phải chờ. [[gusto-2025-retry-storm-webhook]]
- **2025 · Pinterest:** cứ 30 giây cAdvisor quét page table, một phần triệu request chậm gấp 100 lần. [[pinterest-2025-search-mot-phan-trieu]]
- **2025 · Global Payments:** hedging từ mốc p80: p99 bớt 29%, request thêm 8%. [[globalpayments-2025-request-hedging]]
- **2026 · Uber:** lỗi mang theo dấu "của tôi hay chỉ đi qua", để chỉ một tầng retry. [[uber-2026-chong-retry-storm]]
- **2026 · Jane Street:** timeout báo hết giờ nhưng không huỷ việc bên dưới, kết nối dồn lại. [[janestreet-2026-network-maintenance-6-bugs]]
- **2026 · ScyllaDB:** nhận từng ít kết nối một, để kết nối đã nhận kịp xong trước timeout. [[scylladb-2026-connection-storm]]
- **2026 · Zalando:** client đã timeout mà service vẫn làm tiếp, queue càng dài. [[zalando-2026-thundering-herd-circuit-breaker]]
- **2026 · ClickHouse:** nhiều packet nhỏ vượt congestion window, tốn thêm một round-trip 32 ms. [[clickhouse-2026-tail-latency-32ms]]

## Các lựa chọn và đánh đổi
**Đặt timeout bằng số nào?**

| Tình huống | Cách đặt | Cái giá | Nguồn |
|---|---|---|---|
| Gọi một service | Chọn tỉ lệ timeout nhầm chấp nhận được, ví dụ 0,1%, rồi lấy đúng percentile đó (p99,9) | Cần số đo latency thật của service kia | [[amazon-2019-timeout-retry-jitter]] [[zalando-2023-chon-timeout]] |
| p99 xa p50 | Timeout ở p99 hoặc thấp hơn, retry một lần, có giới hạn chung | Thêm request | [[netflix-2012-fault-tolerance]] [[grab-2019-context-deadline]] |
| p99 sát p50 | Cộng thêm khoảng dư, không retry | Chờ lâu hơn khi hỏng thật | [[amazon-2019-timeout-retry-jitter]] [[zalando-2023-chon-timeout]] |
| Mở kết nối | Khoảng RTT × 3, tách khỏi timeout request | Tính cả TLS thì phải dài hơn | [[zalando-2023-chon-timeout]] [[amazon-2019-timeout-retry-jitter]] |
| Query database | Đặt cao rồi hạ dần, sửa query nào chạm trần | Mất nhiều tháng | [[doordash-2018-enforce-timeout]] |

**Nhiều service nối nhau thì sao?**

| Cách | Được | Mất | Nguồn |
|---|---|---|---|
| Service trên chờ lâu hơn tổng của service dưới, gồm retry | Không ai làm việc thừa | User chờ lâu nhất | [[grab-2019-context-deadline]] [[doordash-2018-enforce-timeout]] |
| Truyền deadline theo request | Service dưới biết lúc nào nên bỏ | Mỗi service phải tự kiểm; khó biết ai làm chậm | [[grab-2019-context-deadline]] [[dropbox-2019-courier-grpc]] |
| Chia đều SLA cho từng lời gọi | Chắc chắn giữ SLA | Cắt oan request vẫn kịp | [[zalando-2023-chon-timeout]] |
| Một giới hạn chung cho cả chuỗi | Ít cắt oan hơn | Vẫn timeout nếu các service cùng chậm | [[zalando-2023-chon-timeout]] |

**Chậm rồi thì làm gì?** Mỗi cách hợp với một kiểu chậm.

| Cách | Hợp khi | Hỏng khi | Nguồn |
|---|---|---|---|
| Retry | Lỗi thoáng qua, một pod xấu | Quá tải: 5 tầng cùng thử 3 lần là 243 lần tải | [[amazon-2019-timeout-retry-jitter]] [[uber-2026-chong-retry-storm]] |
| Hedging | Chậm ngẫu nhiên, chỉ đọc | Chậm do chính tải của mình | [[globalpayments-2025-request-hedging]] [[linkedin-2015-p99-microburst]] |
| Circuit breaker | Dependency chết hẳn | Nhiều instance cùng chết mà lần thử vẫn dùng timeout dài | [[shopify-2020-circuit-breaker-cau-hinh-sai]] [[netflix-2012-fault-tolerance]] |
| Fallback | Có giá trị tạm dùng được | Fallback cũng gọi network | [[netflix-2012-fault-tolerance]] |

**Đuôi chậm vì đâu?** Ở các nguồn dưới đây, thủ phạm thường không nằm trong code của request.

| Dấu hiệu | Nguyên nhân tìm được | Nguồn |
|---|---|---|
| Chậm vài chục ms, biểu đồ theo giây vẫn đẹp | Nhiều node trả lời cùng lúc, đường truyền đầy | [[linkedin-2015-p99-microburst]] |
| Vài phút một lần, kể cả khi CPU được dành riêng | Công cụ monitoring quét bộ nhớ | [[pinterest-2025-search-mot-phan-trieu]] [[github-2019-network-stalls-kubernetes]] |
| RAM còn trống mà vẫn đọc đĩa | Kernel dọn theo từng NUMA zone | [[linkedin-2013-numa-zone-reclaim]] |
| Chỉ chậm sau lúc kết nối nằm yên | Congestion window bị đưa về ban đầu | [[clickhouse-2026-tail-latency-32ms]] |
| Chỉ chậm khi restart node | Client nối lại cùng lúc, hash mật khẩu giữ CPU | [[scylladb-2026-connection-storm]] |
| Request nhanh vẫn phải chờ | Một lần ghi chậm đang giữ lock | [[allegro-2024-kafka-tail-latency-ebpf]] |

## Quy tắc rút ra
1. **Đừng dùng timeout mặc định.** Mặc định có khi là 2 phút, 30 phút hoặc vô hạn, và chỉ lộ ra khi dependency chết. [[grab-2018-database-timeout-rails]] [[zalando-2023-chon-timeout]]
2. **Cộng mọi lần chờ nối tiếp.** Chờ kết nối cũ, mở kết nối mới và retry cộng vào nhau. [[grab-2018-database-timeout-rails]] [[grab-2019-context-deadline]]
3. **Cho mỗi dependency một phần thread riêng.** Timeout giới hạn thời gian, pool riêng giới hạn thiệt hại trong lúc chờ. [[netflix-2012-fault-tolerance]]
4. **Timeout không có nghĩa là huỷ.** Việc bên dưới có thể vẫn chạy, và tiếp tục tốn tài nguyên. [[janestreet-2026-network-maintenance-6-bugs]] [[zalando-2026-thundering-herd-circuit-breaker]] [[grab-2019-context-deadline]]
5. **Chỉ retry ở một tầng, có giới hạn và có jitter.** [[amazon-2019-timeout-retry-jitter]] [[uber-2026-chong-retry-storm]] [[stripe-2019-dns-vpc-resolver]]
6. **Queue không nên dài hơn thời gian client còn chờ.** Phần dư là việc không ai nhận kết quả. [[linkedin-2018-feed-chiu-tai-dinh]]
7. **Thử timeout bằng cách làm hỏng thật:** cắt network, kích failover, gửi message lớn. [[hostedgraphite-2020-grpc-deadline]] [[grab-2018-database-timeout-rails]]
8. **Đo mịn hơn lần chậm cần tìm.** Chậm 30 ms không hiện trên metric một giây. [[linkedin-2015-p99-microburst]]
9. **Hết cách thì tắt dần từng thứ.** Pinterest và GitHub đều lần ra thủ phạm bằng cách loại trừ. [[pinterest-2025-search-mot-phan-trieu]] [[github-2019-network-stalls-kubernetes]]

## Câu hỏi mở
- **Có nên dùng circuit breaker không?** Netflix và Shopify dựa vào nó. Amazon dè dặt vì khó test và phục hồi chậm, chọn token bucket cho retry. Chưa nguồn nào so hai cách trên cùng một hệ thống. [[netflix-2012-fault-tolerance]] [[shopify-2020-circuit-breaker-cau-hinh-sai]] [[amazon-2019-timeout-retry-jitter]]
- **Hedging lợi bao nhiêu ở production?** Số của Global Payments đo trong môi trường giả lập; FollowFeed dùng ở production nhưng không tách riêng phần đóng góp. [[globalpayments-2025-request-hedging]] [[linkedin-2016-followfeed]]
- **Ai giữ cho timeout đúng khi latency đổi?** Phần lớn nguồn chọn số một lần từ percentile. Global Payments tính lại mốc chờ mỗi 10 giây, nhưng chỉ trong lúc test. [[globalpayments-2025-request-hedging]]
- Liên hệ: [[load-shedding-va-backpressure]], [[hot-partition-va-thundering-herd]], [[transport-protocol]], [[connection-pooling-va-database-proxy]], [[idempotency-va-dedup]].
