---
type: concept
name: Load shedding, rate limit và backpressure
sources: [netflix-2011-bai-hoc-aws-outage, figma-2017-rate-limiting, grab-2019-bulkhead-fallback, google-2020-meet-30x, monzo-2023-giam-tai-khi-spike, canva-2024-su-co-api-gateway, cloudflare-2025-outage-dashboard-api, zalando-2025-query-tu-dos-search, airbnb-2026-adaptive-traffic-kv-store, atlassian-2026-streamhub-kinesis-sang-kafka, canva-2026-worker-backpressure, discord-2026-voice-outage, inngest-2026-su-co-thang-9, atlassian-2026-events-rail-webhook, salesforce-2026-load-shedding-tier-0, soundcloud-2016-lessons-in-resilience, atlassian-2026-opensearch-aosc, upstash-2026-qstash-tin-cay, allegro-2024-circuit-breaker, planetscale-2026-traffic-control, triggerdev-2026-su-co-runs-list, gitlab-2019-tyranny-of-the-clock, zalando-2023-incident-playbooks, medium-2020-email-digest, ebay-2026-minerva-observability, shopify-2022-airflow, prometheus-2019-remote-read-streaming, ebay-2022-library-releases, scylladb-2026-storage-io-pitfalls, yahoo-2015-streaming-benchmark]
---
# Load shedding, rate limit và backpressure

## Bài toán
Mọi hệ đều có lúc nhận nhiều việc hơn sức làm: spike của người dùng, client nội bộ có bug, dependency chậm đi, retry dồn lại. Theo Discord, khi chạm giới hạn năng lực thì đó là **bài toán kinh tế**: hoặc **tăng cung** (thêm máy, mà thường không kịp) hoặc **giảm cầu** [[discord-2026-voice-outage]]. Trang này gom các cách giảm cầu một cách có chủ đích:
- **Rate limit / quota:** giới hạn từng caller trước khi tải vào hệ.
- **Load shedding:** khi đã quá tải, chủ động bỏ phần việc ít giá trị nhất để giữ phần quan trọng.
- **Graceful degradation:** trả kết quả kém hơn (cache cũ, không cá nhân hoá, SD thay HD) thay vì lỗi.
- **Bulkhead:** chia tài nguyên (pool, thread, cụm) để một workload không ăn hết phần của workload khác.
- **Backpressure:** bên gây tải tự chậm lại khi phía dưới kêu đau.

Khác với [[hot-partition-va-thundering-herd]] (vì sao tải lệch và dồn), trang này nói về **cơ chế điều tiết** tải.

## Diễn tiến theo thời gian
- **2011 · Netflix:** sau sự cố EBS của AWS, ba nguyên tắc **graceful degradation**: fail fast bằng timeout gắt, fallback sang kết quả cache hoặc không cá nhân hoá, gỡ tính năng không thiết yếu mà chậm khỏi trang. [[netflix-2011-bai-hoc-aws-outage]]
- **2015 · Yahoo:** benchmark streaming: back pressure mới của Spark 1.5 không giúp khi hệ còn theo kịp, làm latency **dài hơn** khi sát ngưỡng, và không cứu được khi đã tụt lại (vẫn spill ra đĩa). Storm 0.11.0 thêm back pressure đơn giản để **tắt acking** (vốn chỉ dùng điều tiết luồng), nhờ đó thắng Flink về latency ở thông lượng cao. [[yahoo-2015-streaming-benchmark]]
- **2016 · SoundCloud:** circuit breaker v1 mở sau *n* lỗi liên tiếp và chặn **cả service**, phải restart client để reset; chuyển sang module của Finagle: tỉ lệ thành công trong cửa sổ thời gian, theo dõi **từng instance** kết hợp load balancing phía client, phân loại lỗi theo HTTP 5xx. [[soundcloud-2016-lessons-in-resilience]]
- **2017 · Figma:** rate limit bằng sliding window counter trên Redis để chặn spam lời mời; khi trả 429 thì kẻ tấn công tạo tài khoản mới, nên chuyển sang **shadow ban** (vẫn trả 200 nhưng không gửi). [[figma-2017-rate-limiting]]
- **2019 · Grab:** **bulkhead** ở mức connection/thread pool (`MaxConcurrentRequests` của Hystrix, mỗi API một tên circuit) và bốn kiểu fallback khi retry vô ích: im lặng trả rỗng, tính tại chỗ, giá trị cache có hạn dài cho lúc lỗi, backup service đơn giản. [[grab-2019-bulkhead-fallback]]
- **2019 · GitLab:** `rate-limit sessions` ở HAProxy cho kết nối vượt ngưỡng **chờ trên socket** thay vì bị từ chối (client chỉ thấy bắt tay chậm); ngưỡng tính từ số frontend, backend, `MaxStartups` và thời gian xác thực ước lượng. Nhưng không có tác dụng cho đến khi sửa phân tải lệch (`balance source`) và ước lượng thời gian xác thực đúng hơn. [[gitlab-2019-tyranny-of-the-clock]]
- **2019→2023 · Zalando:** playbook giảm cấp xếp theo tác động kinh doanh thấp nhất trước: tắt lần lượt nguồn dữ liệu của trang danh mục (outfit, teaser) để cứu Elasticsearch; monitoring chia metric **ba tầng quan trọng**, quá tải thì chỉ nhận tầng 1, giảm 40% tải TSDB. [[zalando-2023-incident-playbooks]]
- **2019 · Prometheus:** stream kết quả remote read thành frame nhỏ làm bộ nhớ mỗi request gần như không đổi, nên chỉ cần giới hạn số request đồng thời là kiểm soát được bộ nhớ (tài nguyên không nén được). [[prometheus-2019-remote-read-streaming]]
- **2020 · Google:** Meet tăng 30 lần vì COVID-19; một workstream riêng dựng sẵn **"lối thoát hiểm"**: nút hạ độ phân giải mặc định từ HD xuống SD (user vẫn tự nâng được) để mua thời gian nếu dự báo năng lực sai. [[google-2020-meet-30x]]
- **2020 · Medium:** rate tối đa của consumer hàng đợi là van backpressure cho service phía sau; khi tải tới Rex dồn cụm, Medium **hạ rate 500 → 250** thay vì chỉ thêm tài nguyên, và đề xuất tăng rate theo bậc (10 → 20 → 40 …) khi chuyển múi giờ. [[medium-2020-email-digest]]
- **2022 · Shopify:** trong một Airflow dùng chung, **pool** giới hạn số task đồng thời theo nhóm, `priority_weight` cho DAG giám sát chạy trước, queue Celery và worker riêng cho tải đặc biệt; throughput scheduler, database và IP Kubernetes thì không chia được, nên hướng tiếp là tách nhiều môi trường. [[shopify-2022-airflow]]
- **2022 · eBay:** worker Jenkins **kéo** việc từ hàng đợi trung tâm khi rảnh thay vì bị đẩy job: một node 20 job làm xong hơn 3.000 release trong khoảng 2 giờ, không cần giữ đội node lớn. [[ebay-2022-library-releases]]
- **2023 · Monzo:** cắt tải **có điều kiện** ở edge proxy: ETag mang thời điểm tính response, app gửi kèm nguyên nhân request (push, mở app, reload); bỏ được gần 50% GET với độ chính xác khoảng 90%. Chạy shadow mode trước khi bật, chính sách nằm trong framework load shedding chung. [[monzo-2023-giam-tai-khi-spike]]
- **2024 · Canva:** sau sự cố API Gateway (270.000 request dồn rồi thả cùng lúc), mở lại dần theo vùng dưới rate limit chặt, rồi thêm luật **load shedding ở API Gateway**. [[canva-2024-su-co-api-gateway]]
- **2024 · Allegro:** circuit breaker ở mức nghiệp vụ: tắt một phương thức thanh toán đang hỏng thay vì để người dùng gặp lỗi khi bấm thanh toán. [[allegro-2024-circuit-breaker]]
- **2025 · Cloudflare:** dashboard gọi API lặp lại làm quá tải Tenant Service; ứng phó bằng **rate limit toàn cục** và rate limit tạm, cho thấy rate limit cũng là công cụ trong lúc chữa cháy. [[cloudflare-2025-outage-dashboard-api]]
- **2025 · Zalando:** chỉ 20–100 request/giây từ một client nội bộ (aggregation trên trường SKU) làm sập một cụm Elasticsearch xử lý hàng nghìn request/giây. Trong sự cố họ dừng ingestion, giảm query song song mỗi request, giảm tỉ lệ request qua tích hợp ML nặng; sau đó thêm **rate limit theo loại client** và giới hạn query ở phía ứng dụng với ngưỡng chỉnh động. [[zalando-2025-query-tu-dos-search]]
- **2026 · Airbnb:** kho KV đổi mục tiêu sang **goodput**: tính phí request theo request unit (byte + latency), token bucket cục bộ ở mỗi dispatcher; khi tỷ lệ latency dài hạn/ngắn hạn tụt thì tăng giá cho lớp client ít quan trọng; hàng đợi kiểu CoDel fail sớm request chờ quá lâu. Theo Airbnb, thời gian hồi phục giảm khoảng một nửa. [[airbnb-2026-adaptive-traffic-kv-store]]
- **2026 · Atlassian:** StreamHub (150 tỷ event/ngày) đặt **rate limit động và quarantine** ở API ingest (traffic lỗi lặp đưa sang đường giữ an toàn) và **client quota** trong Kafka; theo Atlassian, quota là kiểm soát blast radius chứ không chỉ chi phí. [[atlassian-2026-streamhub-kinesis-sang-kafka]]
- **2026 · Canva:** **Worker Backpressure** trong thư viện queue: mỗi worker tự giảm số message kéo về theo tỉ lệ lỗi so với một set point (5%), không cần điều phối. Hai sự cố production: DLQ chỉ tăng 1 và 22 message thay vì hàng nghìn, không ai bị gọi. Họ so sánh với circuit breaker (chỉ bật/tắt) và rate limit cố định (sai khi năng lực đổi). [[canva-2026-worker-backpressure]]
- **2026 · Discord:** sự cố voice: rate limit tạo session chưa được chỉnh lại sau khi chuyển lên Kubernetes; sau đó thêm rate limit cho việc chọn endpoint và công cụ load shedding. [[discord-2026-voice-outage]]
- **2026 · Inngest:** một lệnh xoá cascade cùng các retry giữ khoá, chiếm hết pool PgBouncer **dùng chung cho mọi service**; bài học là thiếu bulkhead giữa workload quản trị và workload chính, và retry vào thao tác đang giữ khoá phải được khử trùng. [[inngest-2026-su-co-thang-9]]
- **2026 · Atlassian:** events rail có **công bằng nhiều lớp**: negative-lookup cache (chi phí đánh giá), cô lập queue theo pipeline (head-of-line blocking), rate limit theo app và theo tenant (hết thì hoãn), **giới hạn concurrency theo recipient** (recipient chậm không bao giờ chạm rate limit). Backpressure bất đối xứng: lùi nhanh, mở lại chậm. [[atlassian-2026-events-rail-webhook]]
- **2026 · Salesforce:** kho định danh Cloud Atlas (five nines) bỏ rate limit theo instance (sai khi autoscale, không thấy tổng tải của khách) và không dùng rate limit tập trung (thêm điểm hỏng); thay bằng load shedding theo **queue time** (bỏ việc ưu tiên thấp trước đăng nhập) và **quota toàn cục không coordinator** (server chia sẻ mức dùng). Nguyên tắc: bảo vệ service chứ không bảo vệ server, phòng thủ nhiều lớp. [[salesforce-2026-load-shedding-tier-0]]
- **2026 · Atlassian:** việc nền resharding trên cụm đang phục vụ cố ý chạy chậm: tối đa 1 shard nguồn mỗi node, bộ điều tốc AIMD theo backpressure và admission control, backoff có jitter. [[atlassian-2026-opensearch-aosc]]
- **2026 · Upstash:** QStash dừng kéo việc khi heap vượt ngưỡng (traffic dồn kèm payload lớn đến nhanh hơn autoscaling) và báo người trực; **HostBlocker** chặn tạm endpoint của khách hay timeout với thời gian chờ tăng dần. [[upstash-2026-qstash-tin-cay]]
- **2026 · PlanetScale:** Traffic Control trong extension Postgres chặn query **trước khi thực thi** theo budget: giới hạn concurrency, chi phí từng query (cost planner × hệ số `k` tự hiệu chỉnh theo CPU thật của từng pattern), và **leaky bucket đảo ngược** (burst + server share; chỉ lưu bucket còn nợ). Rule đẩy qua `postgresql.conf` trong 1–2 giây vì lúc quá tải có thể không mở nổi kết nối SQL. Bài của nhà cung cấp. [[planetscale-2026-traffic-control]]
- **2026 · Trigger.dev:** một khách poll API runs list dày đặc giữ vòng phản hồi (nhiều part → query `FINAL` tốn RAM → merge chậm) quay lúc tệ nhất; thêm **giới hạn chi phí query và rate limit** trên đường đó. [[triggerdev-2026-su-co-runs-list]]
- **2026 · eBay:** telemetry ra khỏi đường tính phí qua hàng đợi cục bộ **giới hạn theo dung lượng và tuổi**; khi producer không xả kịp thì xả hoặc ghi đè bản ghi cũ thay vì để backlog phình và ảnh hưởng service. Chủ ý: dữ liệu giám sát được phép mất, giao dịch thì không. [[ebay-2026-minerva-observability]]
- **2026 · ScyllaDB:** ở tầng I/O, IO Scheduler của Seastar điều tiết số request gửi xuống đĩa theo **mục tiêu latency** và năng lực đỉnh đo được; theo Little's Law, quá ít request đang bay thì phí thiết bị, quá nhiều thì controller SSD bão hoà và latency tăng gần tuyến tính. Số đo năng lực sai thì bộ điều tiết bóp nhầm cả hệ. [[scylladb-2026-storage-io-pitfalls]]

## Các lựa chọn và đánh đổi
| Cơ chế | Ví dụ | Được | Mất |
|---|---|---|---|
| Rate limit cố định theo caller | Figma, Cloudflare (tạm), Salesforce (trước 2026) | Đơn giản, chặn lạm dụng | Sai khi năng lực đổi; đếm request không thấy request đắt (Zalando) |
| Quota theo chi phí (byte, RU) | Airbnb, Atlassian | Phản ánh tải thật | Phải hiệu chỉnh hệ số; vẫn cần phát hiện hot key riêng |
| Load shedding theo mức quan trọng | Monzo, Airbnb | Giữ được traffic quan trọng | Cần phân loại request (header, lớp client) và kiểm chứng (shadow mode) |
| Graceful degradation / nút dựng sẵn | Netflix, Google, Grab | User vẫn dùng được, mua thời gian | Phải xây và thử trước; fallback phải đơn giản hơn hệ chính |
| Bulkhead (pool, cụm, queue riêng) | Grab, Inngest, Zalando (cụm theo thị trường), Atlassian 2026 (queue theo pipeline) | Lỗi không lan | Tài nguyên chia nhỏ, khó tận dụng hết |
| Backpressure ở worker | Canva | Tự lùi, tự hồi, không cần người | Mất throughput; chỉ một tín hiệu (lỗi) làm đại diện |
| Circuit breaker | (Canva so sánh) | Ngắt nhanh | Bật/tắt, mở lại đột ngột gây dồn tải |

## Quy tắc rút ra
1. **Chuẩn bị nút giảm cầu trước khi cần**: trong sự cố thì chỉ kịp bật, không kịp viết (Google, Netflix, Discord).
2. **Đo tải theo chi phí, không theo số request**: vài query đắt đủ làm sập cụm (Zalando, Airbnb).
3. **Không phải caller nào cũng ngang nhau**: phân lớp client và traffic để biết bỏ cái gì trước (Monzo, Airbnb, Zalando).
4. **Đặt điều tiết càng gần nguồn tải càng tốt**: ở edge, ở API ingest, ở chính worker (Monzo, Atlassian, Canva).
5. **Dốc liên tục tốt hơn bật/tắt**: tự lùi và tự hồi dần tránh được đợt dồn khi mở lại (Canva, Canva 2024).
6. **Tài nguyên dùng chung cần vách ngăn**: pool kết nối, thread pool, cụm theo nhóm khách (Grab, Inngest, Zalando).
7. **Rate limit không bắt được bên nhận chậm**: cần giới hạn concurrency theo đích (Atlassian 2026). Rate limit cục bộ cố định sai khi fleet autoscale; cần quota theo tổng tải, chia sẻ giữa node mà không thêm coordinator (Salesforce 2026).
8. Thay đổi cơ chế cắt tải cũng cần rollout an toàn: shadow mode, bật theo lô (Monzo). Xem [[deploy-va-release-an-toan]].
9. **Chặn trước khi thực thi, và giữ kênh điều khiển ngoài data plane:** PlanetScale 2026 chặn query dựa trên chi phí dự đoán trước khi chạy, và đẩy rule qua file cấu hình vì lúc quá tải có thể không mở nổi kết nối SQL.
10. **Việc phụ trên đường nóng (telemetry) dùng hàng đợi có giới hạn và được phép bỏ:** eBay 2026 giới hạn theo dung lượng và tuổi, ghi đè kiểu ring buffer; giám sát mất một đoạn còn hơn để backlog làm chậm tính phí. [[ebay-2026-minerva-observability]]
11. **Backpressure không tạo thêm năng lực:** khi hệ đã không theo kịp, nó chỉ dời tồn đọng sang chỗ khác và có thể làm latency xấu hơn (Spark 1.5 trong Yahoo 2015); nó có ích khi năng lực đủ mà tải dao động, hoặc khi thay được một cơ chế điều tiết đắt hơn (Storm 0.11 bỏ acking). [[yahoo-2015-streaming-benchmark]]

## Câu hỏi mở
- Chọn set point và tốc độ lùi/hồi cho backpressure thế nào: phần 2 của Canva chưa đăng (kiểm lại 2026-10-18). Hai nguồn bổ sung một chiều: ScyllaDB 2026 điều tiết theo mục tiêu latency và năng lực đo được của đĩa, nên số đo sai làm bộ điều tiết bóp nhầm ([[scylladb-2026-storage-io-pitfalls]]); Yahoo 2015 thấy back pressure của Spark 1.5 làm latency xấu hơn khi hệ sát ngưỡng ([[yahoo-2015-streaming-benchmark]]).
- Load shedding phối hợp giữa nhiều tầng (edge, gateway, service, worker) thế nào để không cắt hai lần hay cắt sai chỗ: trả lời một phần. Atlassian 2026 mô tả bốn lớp trong **một** hệ, mỗi lớp bắt một kiểu áp lực khác ([[atlassian-2026-events-rail-webhook]]); Salesforce 2026 nêu nguyên tắc "phòng thủ nhiều lớp phải phối hợp chứ không chống nhau" nhưng không nói cách làm ([[salesforce-2026-load-shedding-tier-0]]). Vẫn chưa có nguồn về phối hợp giữa nhiều hệ khác team.
- Neon 2026 chỉ phát hiện backpressure không hoạt động khi đã có sự cố ([[neon-2026-cai-thien-do-tin-cay]]): kiểm thử cơ chế giảm tải dưới tải thật làm thế nào cho đều đặn?
- Liên hệ: [[hot-partition-va-thundering-herd]] (nguồn gốc của tải dồn), [[su-co-va-postmortem]] (phần lớn cơ chế ở đây sinh ra sau sự cố), [[do-tin-cay-va-multi-region]] (cô lập theo vùng là một dạng bulkhead), [[event-driven-va-message-queue]] (queue, dead letter, quota của Kafka).
- Liên hệ: [[ha-tang-tim-kiem]] (query nặng làm nóng cụm search).
- Liên hệ: [[batching-va-round-trip]] (kích thước lô và số việc đang bay; micro-batch và backpressure).
