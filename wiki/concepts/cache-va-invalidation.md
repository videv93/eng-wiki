---
type: concept
name: Cache và invalidation
sources: [instagram-2011-what-powers-instagram, instagram-2015-multi-datacenter, stackoverflow-2016-architecture, slack-2018-workspace-preferences-eav, netflix-2018-evcache-ram-sang-ssd, pinterest-2018-kien-truc-feed, atlassian-2019-multi-region-latency-thap, grab-2019-bulkhead-fallback, discord-2020-go-sang-rust, pinterest-2020-scale-cache, dropbox-2022-magic-pocket-bo-ssd-cache, monzo-2023-giam-tai-khi-spike, meta-2025-tien-hoa-ha-tang, zalando-2025-event-driven-sang-api, airbnb-2026-adaptive-traffic-kv-store, canva-2024-su-co-api-gateway, eleme-2020-giao-dich-phan-4, alibaba-2019-thap-ky-database-phan-2, openai-2023-su-co-chatgpt-20-3, wix-2022-cache-cross-region, zerodha-2021-working-with-postgresql, railway-2026-su-co-cache-du-lieu-user, cloudflare-2026-dnssec-de-tld, soundcloud-2018-keeping-counts-in-sync, google-2021-microservice-dependency, canva-2026-session-revocations, fastly-2026-gini-edge-capacity, google-2006-chubby, instacart-2023-item-availability-kien-truc, kubernetes-2026-controller-runtime-cache, mercari-2026-cache-ci-image-runner-tam, ebay-2020-prefetch-cache-item, shopify-2022-cache-khong-marshal-phan-1, shopify-2022-cache-khong-marshal-phan-2, uber-2022-giam-nua-ci-go-monorepo, railway-2025-railpack-bo-nix, wix-2021-hieu-nang-website-ha-tang, soundcloud-2019-gradle-cache-miss-phan-1, soundcloud-2019-gradle-cache-miss-phan-2, mercari-2026-turborepo-remote-cache, netflix-2013-active-active-multi-region, meta-2022-cache-made-consistent, linkedin-2019-authorization-quy-mo, airbnb-2021-himeji-authorization, uber-2026-artifact-storage, v8-2019-code-caching, getstream-2026-realtime-trading, slack-2017-flannel-edge-cache, dropbox-2024-chrono-metadata-cache]
---
# Cache và invalidation

## Bài toán
Cache là cách rẻ nhất để một DB chịu được lượng đọc tăng nhiều lần. Vì vậy nó xuất hiện ngay từ giai đoạn đầu (Instagram 2011, Facebook 2004–2010). Cái giá đến sau, và lặp lại ở hầu hết các nguồn:
1. **Invalidation:** cache cũ khi dữ liệu đổi, nhất là khi có nhiều region.
2. **Miss đồng loạt:** nhiều request cùng miss một key nóng và dồn xuống DB (thundering herd).
3. **Chi phí và dung lượng:** working set lớn hơn RAM; đa region nhân bản cache.
4. **Vận hành:** đến một quy mô, cache trở thành một dịch vụ tier-0 có team, sidecar và SLA riêng.

## Diễn tiến theo thời gian
- **2004→2010 · Facebook (Meta):** đỡ tải DB bằng **Memcache**, rồi xây **TAO** (cache/kho cho social graph) và nhiều hệ cache khác, trước khi phải xuống tới tầng data center. [[meta-2025-tien-hoa-ha-tang]]
- **2006 · Google:** cache phía client của Chubby giữ bằng **lease + invalidation tường minh**, không bao giờ đẩy cập nhật (đẩy có thể bắt client nhận vô hạn thay đổi cho file nó đã thôi dùng); keep-alive đủ giữ số entry bất kỳ. Nhờ vậy Chubby thay được DNS làm name service: với TTL 60 giây, một job 3.000 client cần khoảng 150.000 lượt tra DNS mỗi giây. [[google-2006-chubby]]
- **2010→2020 · Meta:** phục vụ mỗi phần user từ một region thì **cache giữa các region bất nhất**: nhận thông báo được tag mà chưa thấy ảnh, tin nhắn sai thứ tự. Họ xây hệ phân phối cache invalidation, rồi một consistency API. [[meta-2025-tien-hoa-ha-tang]]
- **2011 · Instagram:** monolith Django + Postgres + Redis + **6 máy Memcached** cho 14 triệu user. Họ tự chạy memcached vì ElastiCache không rẻ hơn. Nguyên tắc: app stateless, working set nằm trong RAM. [[instagram-2011-what-powers-instagram]]
- **2013→2018 · Netflix:** EVCache (memcached + tích hợp AWS) thành dịch vụ tier-0: hàng PB, hàng nghìn tỷ thao tác/ngày, 3 region. Kiến trúc global cloud **nhân ba dữ liệu cache**, nên họ chuyển một phần sang SSD:
  - Moneta (RocksDB) thu nhỏ cụm hơn 60% nhưng compaction làm hỏng SLA cụm online;
  - **memcached extstore** (key trong RAM, value trên flash) thì chạy được.

  Cụm giờ scale theo mạng, không theo dung lượng. [[netflix-2018-evcache-ram-sang-ssd]]
- **2013 · Netflix:** cache đa region không làm multi-master cho memcached mà để client EVCache **gửi invalidation sang region kia qua SQS** sau mỗi lần ghi; lần đọc sau ở đó tự rơi xuống Cassandra. [[netflix-2013-active-active-multi-region]]
- **2015 · Instagram:** sang nhiều data center thì cache theo vùng vỡ tính nhất quán (comment ghi ở vùng A, follower ở vùng B không thấy).
  - **Invalidate theo luồng replication:** ghi sự kiện invalidate vào chính DB (PgQ), mỗi vùng đọc sự kiện rồi xoá cache vùng mình.
  - **Memcache lease:** khi miss chỉ một server được đi DB, các server khác nhận giá trị cũ hoặc chờ, nhờ đó chặn thundering herd khi post người nổi tiếng nhận like dồn dập.

  [[instagram-2015-multi-datacenter]]
- **2016 · Stack Overflow:** cache 2 tầng: L1 là cache trong process, L2 là Redis (Protobuf); pub/sub của Redis xoá L1 trên các server khác. Redis khoảng 160 tỷ op/tháng, mỗi instance dưới 2% CPU. [[stackoverflow-2016-architecture]]
- **2016 · Ele.me:** chuyển cụm Redis 55 GB sang cụm 100 GB thì đầy trong khoảng 10 phút: cache của API polling đơn hàng (khoảng 7.000 và 10.000 QPS) có tham số đổi liên tục nên key tăng vọt, gần như không có hit. Bỏ hẳn hai cache đó, tách cache cấp API khỏi cấp bảng; hit rate lên trên 98%. Pipeline cập nhật cache (MQ + Redis) chạy ổn tới mức bị quên; khi nó hỏng thì không ai biết. [[eleme-2020-giao-dich-phan-4]]
- **2016→2017 · Alibaba:** hot key ở cache Tair dịp Double 11 vượt CPU và NIC của một máy. **Băm hot key ra cả cụm** giữ mọi cụm dưới ngưỡng an toàn năm 2017. Từ 2017 họ **làm ấm** cache, DB và ứng dụng trước 00:00 để tránh cold start. [[alibaba-2019-thap-ky-database-phan-2]]
- **2017→2022 · Dropbox:** chiều ngược lại: bỏ SSD **write-back cache** của Magic Pocket vì nó thành nút cổ chai ghi; bỏ luôn cache đọc cho block mới mà p99 không đổi đáng kể. Cache cũng có lúc nên gỡ. [[dropbox-2022-magic-pocket-bo-ssd-cache]]
- **2017 · Slack:** Flannel, cache tầng ứng dụng ở edge PoP: client nhận snapshot rút gọn rồi tải lười user/channel, Flannel đẩy trước dữ liệu sắp cần; consistent hashing theo team để cùng team vào cùng instance. Payload khởi động giảm tới 44 lần; cache đỡ bão kết nối lại. [[slack-2017-flannel-edge-cache]]
- **2018 · Slack:** cache cả object workspace nên **đổi một tuỳ chọn là invalidate cả khối**. Họ tách ra cache từng tuỳ chọn. Hạt cache to quá thì invalidate cũng to theo. [[slack-2018-workspace-preferences-eav]]
- **2018 · Pinterest:** Scorpion (xếp hạng ML) cache feature tĩnh ngay trên node, **shard để cache hit trên 90%**, và chặn thundering herd khi miss bằng đồng bộ ở mức object. [[pinterest-2018-kien-truc-feed]]
- **2018 · SoundCloud:** tăng song song counter Cassandra và Memcached; pipeline at-least-once và không giao dịch nên hai bên trôi dần, chặn bằng **xoá toàn bộ cache mỗi ngày** với TTL ngẫu nhiên. [[soundcloud-2018-keeping-counts-in-sync]]
- **2019 · Atlassian:** "cache không phải phép màu". DynamoDB thỉnh thoảng chậm, nên họ cache ngay trên node và **invalidate qua SNS**. Guava cache hết hạn theo TTL và không chặn miss đồng thời (5 caller miss là 5 lời gọi xuống store); chuyển sang **Caffeine** (refresh nền, gộp request trùng). Client dạng sidecar giữ cache tới hơn 1 giờ nhưng vẫn cập nhật trong vài giây nhờ nghe invalidate. [[atlassian-2019-multi-region-latency-thap]]
- **2019 · Grab:** cache là **fallback** khi service phía dưới lỗi: hai thời hạn hết hạn, một cho lúc bình thường và một dài hơn cho lúc lỗi. [[grab-2019-bulkhead-fallback]]
- **2019→2020 · Discord:** LRU cache hàng chục triệu Read State trong một service Go làm GC quét cả cache mỗi 2 phút, gây spike latency. Thu nhỏ cache thì miss tăng. Viết lại bằng Rust (không có GC) thì nâng cache lên 8 triệu entry. [[discord-2020-go-sang-rust]]
- **2019→2021 · Wix:** SSR sinh HTML mỗi request; cache HTML không có dữ liệu khách rồi vá phần riêng mỗi lần trúng (Varnish + Kafka invalidation, hơn 15 region mới năm 2019), sau đó tách hẳn dữ liệu khách sang một endpoint JSON để HTML giống nhau cho mọi người, bật ETag và CDN. [[wix-2021-hieu-nang-website-ha-tang]]
- **2019 · SoundCloud:** khoá cache của build là toàn bộ input; cờ CI, thư mục rỗng, đường dẫn tuyệt đối trong file sinh ra, thứ tự output của annotation processor đều làm remote cache không dùng được giữa CI và máy developer. [[soundcloud-2019-gradle-cache-miss-phan-1]] [[soundcloud-2019-gradle-cache-miss-phan-2]]
- **2019 · LinkedIn:** ACL giữa service giữ trong bộ nhớ từng service, làm mới định kỳ; phía server có Couchbase trước Espresso, CDC Brooklin báo xoá cache khi ACL đổi. [[linkedin-2019-authorization-quy-mo]]
- **2019 · V8:** code cache hai tầng: Isolate cache trong bộ nhớ khoá theo nội dung (khoảng 80% hit theo V8) và cache trên đĩa gắn vào HTTP cache, khoá theo URL, chỉ ghi ở lần tải thứ hai và dùng từ lần thứ ba. Hệ quả: deploy, đổi URL (kể cả query string), nhánh A/B ngẫu nhiên đều làm nguội cache; đơn vị cache là cả script nên phần ổn định nên tách khỏi phần hay đổi. [[v8-2019-code-caching]]
- **2020 · Pinterest:** tầng cache là dịch vụ chung: memcached + **mcrouter sidecar**, hàng nghìn máy, hơn 150 triệu req/s.
  - consistent hashing để thêm/bớt server mà hit rate chỉ ảnh hưởng cục bộ;
  - extstore nâng dung lượng mỗi instance từ khoảng 55 GB lên khoảng 1,7 TB;
  - replicate xuyên AZ cho use case quan trọng.

  Theo Pinterest, consistent hashing **không giải được hot key**. [[pinterest-2020-scale-cache]]
- **2020 · eBay:** prefetch dự đoán phía server: khi tìm kiếm, gọi bất đồng bộ lấy trước trang của 5–10 item đầu vào memcached; vì có đường quay về nên cache fail-open (không bền, không replica trong DC); kiểm hợp lệ bằng trạng thái lưu kèm (đăng nhập, item sửa, locale), TTL vài phút theo thời gian user ở trang tìm kiếm. Phủ 70% traffic tìm kiếm → item, nhanh hơn khoảng 400 ms. [[ebay-2020-prefetch-cache-item]]
- **2020→2022 · Shopify:** cache của Rails dùng Marshal ghi tên class vào payload; một refactor đúng đắn làm code cũ (còn chạy trong lúc deploy) chết khi đọc object của class mới. Chuyển sang MessagePack với extension type tường minh và tiền tố phiên bản: chạy song song 6 tháng, fallback về Marshal kèm log, 95% ngay, đuôi dài bằng type `as_pack`; class đổi tên thì thành trượt cache thay vì exception. [[shopify-2022-cache-khong-marshal-phan-1]] [[shopify-2022-cache-khong-marshal-phan-2]]
- **2020→2021 · Airbnb:** cache dữ liệu quyền của Himeji shard theo consistent hashing (một instance mỗi AZ mỗi shard), hit rate khoảng 98%, invalidate theo mutation phát ra từ DB. [[airbnb-2021-himeji-authorization]]
- **2021 · Zerodha:** dùng **một Postgres khác làm hot cache** (`sql-jobber`): mỗi query tới DB 20 TB ghi kết quả thành một bảng riêng trong cache DB, lọc/sort sau đó chạy trên bảng này; cache tắt `fsync`/WAL/replication, có hàng chục triệu bảng mỗi ngày và **xoá tạo lại mỗi đêm** vì dữ liệu chỉ đổi theo ngày. Chọn cách này thay Redis vì khó lọc/sort hàng chục loại báo cáo và RAM tăng mãi. [[zerodha-2021-working-with-postgresql]]
- **2021 · Google (InfoQ):** cache cục bộ có giới hạn ở mỗi vùng vừa giảm latency và tải DB, vừa **trả dữ liệu cũ khi backend hỏng** (xuống cấp nhẹ nhàng); nhưng service không được phụ thuộc vào cache mới phục vụ được. [[google-2021-microservice-dependency]]
- **2021→2022 · Uber:** CI của monorepo Go đẩy artifact **và kết quả test** của Bazel lên remote cache (HTTP tự viết → gRPC trên GCS → Buildfarm năm 2021, thời gian build giảm khoảng một nửa); khoá là hash mọi đầu vào nên kết quả lúc review dùng lại được lúc land. Thêm snapshot module cache và output base trên từng host, container sống lâu định danh theo phiên bản Bazel và hash image. [[uber-2022-giam-nua-ci-go-monorepo]]
- **2022→2025 · Zalando:** Product Read API đặt cache Caffeine trước DynamoDB:
  - TTL 60 giây, 15 giây cuối là stale-while-refresh;
  - **consistent hash load balancing** theo product-id nên mỗi pod cache một phần catalogue, càng scale càng hit nhiều;
  - **bounded load** để sản phẩm hot không đè một pod;
  - cache dạng `ByteArray` để tránh GC.

  [[zalando-2025-event-driven-sang-api]]
- **2022 · Wix:** lần đầu dựng cache bằng cách mỗi pod đọc Kafka compact topic từ đầu lúc khởi động: topic lớn làm khởi động chậm vài phút, phá autoscaling. Lần hai: cache LRU write-through trong pod, DynamoDB Global Table làm nguồn, **CDC phát qua Kafka để invalidate mọi pod mọi region**. [[wix-2022-cache-cross-region]]
- **2022 · Meta:** cache động bị đổi trên cả đường đọc (fill) lẫn ghi (invalidation), nên race là bản chất. Đo trước bằng **Polaris** (đóng vai client, kiểm bất biến "cache cuối cùng khớp DB", chống báo nhầm bằng nhiều thang thời gian, chỉ xuống DB khi bất nhất kéo dài), rồi **consistency tracing** chỉ log trong cửa sổ ngắn sau mỗi lần ghi. Độ nhất quán của TAO từ 99,9999% lên 99,99999999% ở thang 5 phút; một lỗi trong nhánh xử lý lỗi (`drop_cache` theo version) được tìm ra trong dưới 30 phút. [[meta-2022-cache-made-consistent]]
- **2023 · Monzo:** khoảng 70% GET trùng response trong 24 giờ, nhưng làm "changes API" (thời điểm cập nhật cuối) thì thực chất là cache invalidation tức thời, không làm đúng được vì response được làm giàu lúc request. Họ chuyển sang bài toán dễ hơn: **ETag mang thời điểm tính**, trả 304 khi quá tải. [[monzo-2023-giam-tai-khi-spike]]
- **2023 · OpenAI:** cache user trong Redis Cluster dùng pool kết nối chung; bug khi request bị huỷ biến lỗi cache thành **rò rỉ dữ liệu giữa user**. Bài học: dữ liệu trả về từ cache dùng chung cần được kiểm tra chủ sở hữu. [[openai-2023-su-co-chatgpt-20-3]]
- **2023 · Instacart:** điểm còn hàng (dữ liệu dẫn xuất từ ML) được đặt vào DB phục vụ để lọc bằng SQL join; làm mới bằng **lazy refresh khi item hiện trong search mà quá tuổi** (job nền, gom qua Kinesis) cộng full sync vài lần mỗi ngày. Lazy refresh giảm 2/3 tải ingest; full sync vẫn cần vì item đã bị lọc (hết hàng) không bao giờ hiện trong search nên không bao giờ được làm mới. [[instacart-2023-item-availability-kien-truc]]
- **2024 · Canva (mặt trái):** cơ chế gộp request của CDN (một luồng tải gốc cho mọi người cùng chờ) giữ 270.000 request khi luồng gốc bị kẹt, rồi thả cùng lúc thành thundering herd. Canary không thấy vì request treo không bị tính là lỗi. [[canva-2024-su-co-api-gateway]]
- **2024 · Dropbox:** Chrono giữ read-after-write cho cache metadata: ghi phải báo "thử ghi" với timestamp trước và DB từ chối commit vượt timestamp đó; đọc so readTS trong Memcache với timestamp thử ghi gần nhất, cũ thì đọc lại. Chrono không giữ giá trị, Memcache được phép mất hoặc cũ. TLA+ không bắt được lỗi ở trình tự khởi động vì mô hình chỉ tả trạng thái ổn định. [[dropbox-2024-chrono-metadata-cache]]
- **2025 · Railway:** cache layer của builder bị phá bởi một biến đổi mỗi lần (deployment ID) đặt trước các bước; Railpack băm đúng giá trị các biến mà mỗi bước dùng và mount làm đầu vào, nên chỉ invalidate khi đầu vào thật đổi; cache dùng chung giữa environment. [[railway-2025-railpack-bo-nix]]
- **2025→2026 · Mercari:** remote cache Turborepo tách theo repo để tránh nhiễm chéo và đơn giản phân quyền; lợi ích phụ thuộc mức module hoá của repo. [[mercari-2026-turborepo-remote-cache]]
- **2026 · Airbnb:** cache chỉ để chống hot key: mỗi dispatcher đếm top-k key, key nóng thì phục vụ từ **LRU cục bộ TTL khoảng 3 giây** và **gộp request đang bay**, nên mỗi pod chỉ gửi khoảng một request cho mỗi hot key xuống storage. Không cần cache toàn cục. [[airbnb-2026-adaptive-traffic-kv-store]]
- **2026 · Railway:** một thay đổi cấu hình CDN (bật Surrogate Keys) vô tình bật cache cho khoảng 0,05% domain đã tắt CDN; trong 52 phút, response GET không có header cache tường minh bị cache mặc định, nên **user có thể thấy trang của user khác**. Origin ghi `Cache-Control` thì an toàn. [[railway-2026-su-co-cache-du-lieu-user]]
- **2026 · Cloudflare:** khi `.de` phát hành chữ ký DNSSEC sai, tỉ lệ trả lời đúng của 1.1.1.1 giữ được nhờ **serve stale** (RFC 8767): upstream lỗi thì tiếp tục trả bản ghi đã hết TTL. SERVFAIL tăng dần trong ba giờ theo nhịp cache hết hạn. [[cloudflare-2026-dnssec-de-tld]]
- **2026 · Canva:** danh sách thu hồi session (12 giờ, hơn một triệu bản ghi) giữ trong bộ nhớ gateway. Bỏ nạp từ MySQL, chuyển sang **khối 30 phút trên S3**, mảng 16 byte đã sắp xếp (bộ nhớ giảm 87,5%); worker ghi bằng PUT có điều kiện, gateway cập nhật bằng GET có điều kiện. Không chọn Redis vì theo Canva chỉ dời vấn đề sang kho khác. [[canva-2026-session-revocations]]
- **2026 · Fastly:** cache hit ratio ở POP dự đoán được từ **độ tập trung traffic** (căn bậc hai hệ số Gini + tỉ lệ top N khách); hai POP cùng tổng traffic có thể khác hẳn về cache và CPU. [[fastly-2026-gini-edge-capacity]]
- **2026 · Kubernetes:** controller đọc từ **cache cục bộ** dựng bằng list + watch (snapshot kèm `resourceVersion`, rồi luồng thay đổi từ đúng version đó; tụt quá xa thì relist); ghi đi thẳng API server với optimistic concurrency. Cái giá: đọc có thể cũ, cache có thể tốn nhiều GB nếu không giới hạn (namespace, selector, metadata-only, transform), `List` không index là quét O(n). [[kubernetes-2026-controller-runtime-cache]]
- **2026 · Mercari:** runner CI tạm không giữ gì nên cache image phải nằm ở tầng sống lâu hơn: node. Pull-through cache giảm 70–80% thời gian tải mà job chỉ nhanh hơn 15% vì giải nén mới là phần lớn; giữ layer trên node thì khởi động còn khoảng 12 giây. Job đầu trên node mới vẫn lạnh, nên giữ vài runner rảnh. [[mercari-2026-cache-ci-image-runner-tam]]
- **2026 · Uber:** proxy trước kho artifact SaaS không dùng TTL mà xác thực mỗi request bằng If-None-Match/If-Modified-Since: 304 thì phục vụ từ cache, 200 thì stream và cập nhật cache bất đồng bộ; không bao giờ phục vụ mà không hỏi origin; lỗi của cache hay MySQL thì chuyển sang passthrough. Bài học sau: Range request và artifact trên 8 GB, thundering herd quanh artifact nóng. [[uber-2026-artifact-storage]]
- **2026 · Stream (nhà cung cấp):** cache trước storage của feed nhiều lớp: Redis client-side caching trong process, Ristretto + singleflight chống stampede khi khoá nóng hết hạn, "hot feed cache" một thứ tự chung cho feed được đọc rất nhiều. [[getstream-2026-realtime-trading]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Ví dụ | Được | Mất |
|---|---|---|---|
| Lookaside cache dùng chung (memcached/Redis) | Instagram 2011, Pinterest, Netflix | Đơn giản, hit rate cao | Invalidation là việc của app; thêm một hop mạng |
| Cache trong process (L1) | Stack Overflow, Atlassian, Zalando, Discord | Nhanh nhất, không qua mạng | Mỗi node một bản: cần kênh invalidate (pub/sub, SNS); dễ đụng GC |
| Invalidate theo luồng replication | Instagram 2015 (PgQ), Meta | Đúng thứ tự với dữ liệu ở mỗi region | Hạ tầng riêng; trễ bằng độ trễ replication |
| TTL + stale-while-refresh | Zalando, Atlassian (Caffeine) | Không có miss đồng loạt khi hết hạn | Chấp nhận dữ liệu cũ vài giây |
| Single-flight / lease khi miss | Instagram (lease), Atlassian (Caffeine), Pinterest Scorpion | Chặn thundering herd | Request phải chờ hoặc nhận giá trị cũ |
| Shard cache theo key (consistent hashing) | Pinterest, Zalando, Scorpion | Cache nhỏ mỗi node vẫn hit cao; scale cục bộ | Hot key vẫn nóng; cần bounded load |
| RAM + flash (extstore) | Netflix, Pinterest | Dung lượng gấp hàng chục lần, rẻ hơn | Latency tăng (vẫn dưới SLA), phải đo kỹ |
| Cache làm fallback khi lỗi | Grab | Còn phục vụ được khi phụ thuộc chết | Trả dữ liệu cũ; cần hai TTL |

## Quy tắc rút ra
1. **Có nhiều region thì cache không còn "cập nhật trực tiếp" được.** Invalidation phải đi theo luồng replication hoặc qua một kênh phát tin (Instagram, Meta, Atlassian). Xem [[do-tin-cay-va-multi-region]].
2. **Mọi cache nóng cần cơ chế chặn miss đồng loạt** (lease, single-flight, refresh nền). Thiếu nó thì cache hết hạn đúng lúc tải cao là sự cố. Xem [[hot-partition-va-thundering-herd]].
3. **Hạt cache quyết định độ lớn invalidation:** cache cả object thì đổi một trường cũng xoá cả object (Slack).
4. **Đến một quy mô, cache là một dịch vụ** với sidecar, cấu hình tập trung, SLA tier-0 (Netflix, Pinterest). Xem [[nen-tang-noi-bo-cho-service]].
5. **Đa region nhân bản cả cache**, và RAM thì đắt: flash (extstore) là bước quen thuộc tiếp theo. Xem [[chi-phi-ha-tang]].
6. **Cache trong process đụng GC**: cache lớn trên runtime có GC có thể là nguồn spike latency (Discord, Zalando). Xem [[doi-ngon-ngu-va-runtime]].
7. **Đừng giải bài invalidation tức thời nếu không cần:** Monzo chỉ cần cắt tải khi quá tải, nên chấp nhận dữ liệu trễ vài giây là đủ. Dữ liệu chỉ đổi theo ngày thì xoá cả cache mỗi đêm là đủ (Zerodha 2021).
8. **Lỗi cache tệ nhất là trả dữ liệu của người khác:** response cá nhân hoá phải tự khai `Cache-Control: private/no-store`, không dựa vào việc tầng phía trước "mặc định không cache" (Railway 2026).
9. **Dữ liệu cũ có thể là chế độ suy giảm có chủ đích:** serve stale giữ dịch vụ khi nguồn lỗi (Cloudflare 2026; cache cục bộ từng vùng theo Google 2021). Xem [[load-shedding-va-backpressure]].
10. **Cache cục bộ lớn cần đường nạp và đường cập nhật riêng** khỏi database nguồn: object storage chia khối theo thời gian + GET có điều kiện là một cách rẻ; định dạng đặc (mảng đã sắp) đổi được cả bộ nhớ lẫn thời gian nạp (Canva 2026).
11. **Lease + invalidation (không đẩy cập nhật) giữ ngữ nghĩa cache đơn giản và tải server thấp** (Chubby 2006). [[google-2006-chubby]]
12. Làm mới theo lượt đọc (khi quá tuổi, chạy nền) giảm tải nhưng bỏ sót thứ không bao giờ được đọc, như item đã bị lọc khỏi kết quả; luôn kèm một lượt quét toàn bộ định kỳ. [[instacart-2023-item-availability-kien-truc]]
13. **Đo phần nào của cold start mới là chi phí** trước khi chọn kiểu cache: tải nhanh hơn 80% chỉ cho 15% khi giải nén chiếm phần lớn; cache phải nằm ở tầng sống lâu hơn worker tạm (Mercari 2026). [[mercari-2026-cache-ci-image-runner-tam]]
14. **Dữ liệu trong cache phải tương thích giữa hai phiên bản code đang cùng chạy lúc deploy:** đừng dùng định dạng serialize ghi chi tiết nội bộ (tên class); dùng kiểu tường minh + tiền tố phiên bản để dữ liệu không hiểu được thành trượt cache thay vì exception (Shopify 2022). [[shopify-2022-cache-khong-marshal-phan-1]] [[shopify-2022-cache-khong-marshal-phan-2]]
15. **Cache có đường quay về thì được phép rẻ:** không bền, không replica, nhất quán cuối; kiểm hợp lệ bằng trạng thái lưu kèm và TTL theo hành vi user (eBay 2020 prefetch). [[ebay-2020-prefetch-cache-item]]
16. **Muốn cache được ở mọi tầng thì response phải giống nhau giữa người dùng:** tách phần cá nhân ra một request nhỏ riêng; bước "cache rồi vá phần riêng" chỉ là trung gian (Wix 2019→2021). [[wix-2021-hieu-nang-website-ha-tang]]
17. **Output dùng làm khoá cache phải tất định:** không đường dẫn tuyệt đối, không phụ thuộc thứ tự, không cờ theo môi trường; khác biệt môi trường đặt ở lúc chạy, không ở lúc build. [[soundcloud-2019-gradle-cache-miss-phan-1]] [[soundcloud-2019-gradle-cache-miss-phan-2]]
18. **Cache nhất quán = tách "biết dữ liệu đã đổi chưa" khỏi "giữ dữ liệu":** một dịch vụ nhỏ giữ timestamp lần thử ghi gần nhất (DB từ chối commit vượt timestamp đó), cache giá trị được phép mất hay cũ; theo Dropbox, nếu được chọn từ đầu, đừng chiều client bằng read-after-write mà họ không thật cần. [[dropbox-2024-chrono-metadata-cache]]
19. **Cache gần client có thể thay snapshot lúc khởi động:** tải lười theo nhu cầu, đẩy trước dữ liệu sắp cần, affinity theo nhóm dùng chung dữ liệu để cache đỡ cả bão kết nối lại. [[slack-2017-flannel-edge-cache]]

## Câu hỏi mở
- Các nguồn đều dùng **lookaside** hoặc cache trong process. Chưa có nguồn nào kể kinh nghiệm write-through hay write-behind ở quy mô lớn (Dropbox write-back là cache đĩa, không phải cache dữ liệu ứng dụng).
- Hot key: Pinterest nói consistent hashing không giải được; Zalando dùng bounded load; Instagram dùng lease. Chưa nguồn nào so sánh trực tiếp các cách này.
- Meta: bài gốc 2022 đã có ([[meta-2022-cache-made-consistent]]) và kể cách đo (Polaris) và trace; nhưng consistency API cấp cao chỉ được nêu là việc sắp làm, chưa có nguồn mô tả.
