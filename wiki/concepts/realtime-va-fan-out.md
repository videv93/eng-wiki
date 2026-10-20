---
type: concept
name: Realtime và fan-out
sources: [instagram-2011-what-powers-instagram, whatsapp-2012-2-trieu-ket-noi, twitter-2013-tweets-per-second, stackoverflow-2016-architecture, discord-2017-elixir-5m-users, figma-2019-ha-tang-tong-quan, discord-2026-voice-outage, pinterest-2018-kien-truc-feed, zalando-2025-event-driven-sang-api, atlassian-2019-jira-event-driven, zomato-2016-feed-redis-sang-cassandra, eleme-2020-giao-dich-phan-2, eleme-2020-giao-dich-phan-4, ebay-2020-kafka-dr, zerodha-2021-scale-bang-le-thuong, riotgames-2015-chat-phan-2-servers, railway-2022-logs-v2, soundcloud-2014-roshi, hotstar-2019-pubsub-50m-ket-noi, postman-2020-trieu-ket-noi-dong-thoi, triggerdev-2025-realtime-20000-update, discord-2026-tracing-elixir, twitter-2013-timeline-fan-out, whatsapp-2014-kien-truc-erlang, getstream-2026-realtime-trading]
---
# Realtime và fan-out

## Bài toán
Một sự kiện (tin nhắn, ảnh, tweet, vote) phải tới rất nhiều người, rất nhanh, qua rất nhiều kết nối mở cùng lúc.

## Diễn tiến theo thời gian
- **2011 · Instagram:** fan-out feed chạy **bất đồng bộ** trong Gearman (~200 worker Python), nhờ vậy đăng ảnh nhanh như nhau với user ít hay nhiều follower. Feed lưu trong Redis. [[instagram-2011-what-powers-instagram]]
- **2011→2014 · WhatsApp (qua HighScalability):** tin nhắn chỉ xếp hàng trên server tới khi client kết nối lại và xác nhận, không lưu lịch sử; media đi qua HTTP server riêng. Chỉ số sức khoẻ chính là **độ dài hàng đợi message** của từng process; kiểm thử bằng traffic production (rẽ nhánh, dồn DNS) vì tải tổng hợp không mô phỏng được. [[whatsapp-2014-kien-truc-erlang]]
- **2012 · WhatsApp:** giữ kết nối. Một server Erlang giữ 2,28 triệu kết nối TCP. [[whatsapp-2012-2-trieu-ket-noi]]
- **2013 · Twitter:** chịu đỉnh 143.199 tweet/giây (~25 lần bình thường) sau khi tách service "timeline" riêng và đổi storage tweet sang hash. *Lưu ý:* bài này **không** mô tả cơ chế fan-out timeline; phần đó cần nguồn khác. [[twitter-2013-tweets-per-second]]
- **2013 · Twitter (qua HighScalability):** 300K QPS đọc so với khoảng 6.000 ghi/giây; home timeline **fan-out lúc ghi** vào cụm Redis (mỗi timeline 3 bản, tối đa 800 phần tử, chỉ user hoạt động 30 ngày), search thì ngược lại (ghi một máy, đọc scatter-gather). Tài khoản hàng chục triệu follower làm p99 giao hàng tới 5 phút, reply tới trước tweet gốc; hướng đi: không fan-out cho tài khoản rất lớn mà trộn lúc đọc. [[twitter-2013-timeline-fan-out]]
- **2014 · SoundCloud:** stream từ fan-out on write trên Cassandra (lưu trữ tăng theo bậc hai, đổi graph gần như không được) sang **fan-in on read**: mỗi hành động một lần append vào outbox, đọc thì merge outbox của người mình follow. Dữ liệu cỡ trăm GB nên để hết trong RAM; Roshi dùng CRDT kiểu LWW-element-set trên Redis ZSET. [[soundcloud-2014-roshi]]
- **2015→2018 · Pinterest:** following feed từ **fan-out lúc ghi** (job chấm điểm Pin cho mọi follower, ghi vào HBase) sang **sinh lúc đọc** (Apiary, Polaris, Aperture, Scorpion). Lý do: tiết kiệm lưu trữ, tín hiệu tươi hơn, thử nghiệm dễ hơn. [[pinterest-2018-kien-truc-feed]]
- **2015→2016 · Ele.me:** message broadcast cho đơn hàng (RabbitMQ): **phát sự kiện, không phát trạng thái**; message chỉ để báo, consumer cần thêm thì gọi API tra ngược; consumer phải idempotent. Polling của merchant được thay bằng long connection + push/pull, nhưng push qua mạng public có lúc nhanh hơn replication, nên client đọc replica không thấy đơn mới. [[eleme-2020-giao-dich-phan-2]] [[eleme-2020-giao-dich-phan-4]]
- **2015 · Riot Games:** chat LoL khoảng 1 tỷ event/ngày trên Erlang: mỗi player một process, tra bảng định tuyến nhân bản trong RAM rồi gửi bằng message passing; viết lại 10% phần xử lý chuỗi bằng C giảm CPU hơn 60% và bộ nhớ mỗi session từ 150 kB còn 25 kB. [[riotgames-2015-chat-phan-2-servers]]
- **2016 · Stack Overflow:** ~500.000 websocket đồng thời cho thông báo, vote, câu trả lời mới; chạy ngay trên web tier, thay polling; dùng Redis pub/sub. Vấn đề gặp phải: cạn ephemeral port và file handle ở load balancer. [[stackoverflow-2016-architecture]]
- **2016→2025 · Zalando:** chiều ngược lại: kiến trúc "chỉ có event, không có read API" (2016) buộc mỗi team replay stream và tự dựng kho, sinh nhiều nguồn sự thật; event Offer gộp product không đổi nên trễ tới 30 phút dịp Cyber Week. Năm 2022 họ dựng **Product Read API** (p99 dưới 10 ms), vẫn phục vụ định dạng cũ trong thời hạn sunset. [[zalando-2025-event-driven-sang-api]]
- **2016 · Zomato:** Food Feed (review, ảnh của bạn bè, ưu đãi) từ Redis sang Cassandra như dữ liệu chuỗi thời gian; schema thiết kế để **đọc feed trong một lần** thay vì đọc hàng trăm key. [[zomato-2016-feed-redis-sang-cassandra]]
- **2017 · Discord:** mỗi user một process session, mỗi guild một process; sự kiện trong guild fan-out tới mọi session. Với guild 30.000 người online, mỗi lần publish mất 0,9–2,1 giây. **Manifold** gom theo node đích (một message cho mỗi node) và phân phối theo core, vẫn giữ thứ tự. Thêm FastGlobal và Semaphore cho các đường nóng khác. [[discord-2017-elixir-5m-users]]
- **2019 · Figma:** multiplayer gán **mỗi file thiết kế cho đúng một instance**; hơn 80% user ở ngoài Mỹ nên muốn đặt Multiplayer gần user (chọn data center cho từng file). LiveGraph: client đăng ký query và nhận push khi kết quả đổi. [[figma-2019-ha-tang-tong-quan]]
- **2019 · Atlassian:** board Jira poll mỗi phút → push qua **JiRT** đọc event bus sẵn có (StreamHub) và đẩy qua FPS (pub/sub frontend trên PubNub). Event **chỉ mang ID** (ARI/AVI), client tự gọi lại backend để lấy dữ liệu có kiểm tra quyền; client đệm event và xử lý từng cái để tránh bão refetch. [[atlassian-2019-jira-event-driven]]
- **2019 · Disney Hotstar:** Social Feed IPL đẩy tới 50 triệu kết nối bằng MQTT (EMQX). Một node 250.000 client; cụm EMQX chỉ tới khoảng 8 node vì Mnesia; tách node publish riêng để latency không tăng theo số node; ELB phải pre-warm, mỗi cái khoảng 4 triệu kết nối. Cuối cùng bỏ cụm: mỗi node subscribe chạy một **reverse bridge** tự kéo tin từ node publish, đặt trong Auto Scaling Group. [[hotstar-2019-pubsub-50m-ket-noi]]
- **2019 · Postman:** service Sync ôm cả WebSocket lẫn giao dịch DB, gần 1 triệu kết nối đồng thời; mỗi lần deploy ngắt mọi client, đợt kết nối lại mất 6–8 giờ mới hồi. Tách gateway Bifrost (giữ kết nối, ít deploy, Redis làm broker) khỏi API (logic, deploy thường xuyên); chuyển dần qua service bootstrap, scale bằng nhiều máy nhỏ với metric autoscale riêng. [[postman-2020-trieu-ket-noi-dong-thoi]]
- **2020 · eBay:** Kafka chỉ bảo đảm thứ tự trong một partition của một cluster. Nhân bản sang cluster khác là mất thứ tự, trừ khi chỉ ghi ở một nơi hoặc gắn số version vào header để sắp lại. [[ebay-2020-kafka-dr]]
- **2021 · Zerodha:** ticker đẩy hàng chục triệu gói dữ liệu thị trường mỗi giây, viết lại ít nhất 5 lần trong 6 năm. Giữa các phòng ban, mạng API đồng bộ điểm-điểm được thay bằng PubSub để các hệ không còn biết nhau. [[zerodha-2021-scale-bang-le-thuong]]
- **2022 · Railway:** trang log poll mỗi 2 giây được thay bằng GraphQL subscription → gRPC stream đẩy log thẳng về frontend. [[railway-2022-logs-v2]]
- **2025 · Trigger.dev:** realtime cho tiến độ task không dùng WebSocket mà dùng replication slot của Postgres qua ElectricSQL: client gửi shape, nhận dòng đầu kèm transaction ID làm con trỏ, rồi long poll; subscribe được cả run đã bắt đầu trước. 20.000 cập nhật/giây, dưới 100 ms tới trình duyệt (theo Trigger.dev). [[triggerdev-2025-realtime-20000-update]]
- **2026 · Discord:** mặt trái của mô hình monitor: 17% session chết thì mỗi process đang theo dõi nhận một `:DOWN`. Kết quả là bão kết nối lại ở gateway, và hàng loạt cuộc gọi bị dừng rồi tạo lại ở voice syncers (điều phối hơn 25.000 SFU). [[discord-2026-voice-outage]]
- **2026 · Discord:** fan-out của guild tới hàng triệu session làm tracing nổ số span; lấy mẫu lớp hai theo số người nhận và cấm session mở trace mới sau fan-out. Trace định lượng được user mất gần 16 phút mới kết nối được tới một guild suy giảm. [[discord-2026-tracing-elixir]]
- **2026 · Stream (nhà cung cấp):** "materialized feed": fan-out on read nhưng cache kết quả trong TiKV với **cursor cho từng nguồn được theo dõi**, mỗi lần đọc chỉ lấy phần mới rồi merge; ghi một lần như pull, đọc khoảng 10 ms gần như push (theo Stream). Benchmark tự chạy: 4,5 triệu user đồng thời, đọc p50 khoảng 15 ms; một kênh chat 5 triệu người, khoảng 15 triệu lượt giao/giây. Cuckoo filter bỏ qua user không nối vào server trước khi push. [[getstream-2026-realtime-trading]]

## Các lựa chọn và đánh đổi
| Bài toán con | Ví dụ | Kỹ thuật |
|---|---|---|
| Giữ nhiều kết nối dài | WhatsApp, Stack Overflow, Discord | Runtime nhẹ (BEAM), nâng giới hạn kernel, websocket thay polling |
| Fan-out một → nhiều | Instagram, Discord | Đẩy ra hàng đợi; gom theo node đích |
| Đỉnh đột biến | Twitter | Thiết kế cho đỉnh, cô lập lỗi |
| Bật lại hàng loạt (reconnect storm) | Discord | Lookup không copy, semaphore |

## Quy tắc rút ra
1. Có hai bài toán khác nhau: **giữ nhiều kết nối** (bài toán của runtime/OS) và **fan-out một → nhiều** (bài toán phân phối). Đừng gộp làm một.
2. Fan-out nên **tách khỏi request ghi** (Instagram dùng hàng đợi).
3. Nhóm cực lớn (guild, tài khoản nhiều follower) là trường hợp riêng, cần đường xử lý riêng. Cùng gốc với [[hot-partition-va-thundering-herd]].
4. Runtime actor model (Erlang/Elixir) lặp lại ở bài toán này. Xem [[doi-ngon-ngu-va-runtime]].
5. Giữ thứ tự sự kiện là ràng buộc thật; Discord loại phương án "mỗi publish một process" chính vì lý do này.
6. **Sinh sẵn hay sinh lúc đọc là đánh đổi giữa chi phí lưu trữ/độ tươi và latency đọc** (Pinterest 2015 → 2018).
7. **Tách lớp giữ kết nối khỏi lớp logic:** gateway giữ socket mỏng và ít deploy, logic deploy tự do; không thì mỗi lần deploy là một đợt kết nối lại hàng loạt (Postman 2019). Với broadcast một nguồn, để node lá tự kéo tin thay vì cụm đồng bộ trạng thái (Hotstar 2019). [[postman-2020-trieu-ket-noi-dong-thoi]] [[hotstar-2019-pubsub-50m-ket-noi]]
8. **Luồng thay đổi có con trỏ thay cho hệ thông báo riêng:** khi dữ liệu đã bền trong DB, đọc WAL (replication slot) và long poll theo transaction ID cho phép subscribe sau sự kiện và tự bắt kịp (Trigger.dev 2025). [[triggerdev-2025-realtime-20000-update]]

## Câu hỏi mở
- Fan-out-on-write hay fan-out-on-read? SoundCloud 2014 lật từ inbox trên Cassandra sang fan-in on read vì dữ liệu outbox đủ nhỏ để nằm trong RAM ([[soundcloud-2014-roshi]]). Pinterest trả lời một phần: chuyển từ sinh sẵn (rẻ khi đọc nhưng tốn lưu trữ cho cả user không quay lại, khó thử nghiệm) sang sinh lúc đọc, với hạ tầng latency cực thấp ([[pinterest-2018-kien-truc-feed]]). Twitter 2013 (qua HighScalability) trả lời phần tài khoản cực nhiều follower: fan-out lúc ghi cho đa số, còn tài khoản rất lớn thì trộn lúc đọc, vì p99 giao hàng tới 5 phút và reply tới trước tweet gốc ([[twitter-2013-timeline-fan-out]]). Vẫn chưa có nguồn đo chi phí của cách lai này sau khi triển khai. Stream 2026 (nhà cung cấp, benchmark tự chạy) mô tả một điểm giữa: pull nhưng cache kết quả với cursor theo từng nguồn, mỗi lần đọc chỉ lấy phần chênh [[getstream-2026-realtime-trading]]; chưa có nguồn production của khách.
- WhatsApp: [[whatsapp-2014-kien-truc-erlang]] bổ sung phần lớn (ejabberd → giao thức riêng, tin xếp hàng tới khi client lấy, đo độ dài hàng đợi, vá BEAM), nhưng là nguồn thứ cấp và tác giả tự nói chưa biết kiến trúc tổng thể (lưu trữ, định tuyến giữa các máy).
- Liên hệ: [[event-driven-va-message-queue]] (luồng event giữa các service ở backend: thứ tự, dead letter, Kafka đa region).
