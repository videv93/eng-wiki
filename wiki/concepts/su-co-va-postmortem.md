---
type: concept
name: Sự cố và postmortem
sources: [netflix-2016-cloud-migration, twitter-2013-tweets-per-second, netflix-2011-bai-hoc-aws-outage, instagram-2015-multi-datacenter, gocardless-2015-postgres-migration-khong-downtime, quora-2016-chiu-tham-hoa, gocardless-2017-incident-postgres, gitlab-2019-delayed-replication, cloudflare-2025-outage-dashboard-api, discord-2026-voice-outage, alibaba-2019-thap-ky-tien-hoa-database, mozilla-2019-su-co-add-ons-chung-chi, gocardless-2020-su-co-vault-tls, canva-2024-su-co-api-gateway, planetscale-2025-su-co-aws-us-east-1, render-2025-song-sot-su-co-aws, coinbase-2026-postmortem-thang-5, eleme-2020-giao-dich-phan-3, eleme-2020-giao-dich-phan-5, twilio-2017-ratequeue, openai-2023-su-co-chatgpt-20-3, triggerdev-2024-xmin-horizon-vacuum, google-2020-meet-30x, mozilla-2022-firefox-outage, neon-2025-aws-cni-outage, zalando-2025-query-tu-dos-search, railway-2026-su-co-us-east, inngest-2026-su-co-thang-9, coinbase-2026-postmortem-thang-7, inngest-2024-queue-retrospective-thang-10, cloudflare-2025-workers-kv-thiet-ke-lai, redpanda-2025-su-co-gcp, neon-2026-cai-thien-do-tin-cay, zalando-2024-autoscale-elasticsearch, deno-2023-deploy-postmortem, railway-2026-su-co-cache-du-lieu-user, cloudflare-2026-dnssec-de-tld, triggerdev-2026-su-co-runs-list, triggerdev-2026-su-co-vercel-env, booking-2017-incidents-day-after, gitlab-2019-tyranny-of-the-clock, dropbox-2021-incident-management, zig-2025-first-outage, upstash-2026-uptime-monitoring, paypal-2021-incident-process, trivago-2021-postmortem-xoa-user-github, anthropic-2025-postmortem-ba-su-co, gocardless-2019-postgres-query-planner, render-2024-postgres-query-don-gian, gitlab-2017-postmortem-mat-du-lieu-db, netflix-2012-su-co-dem-giang-sinh]
---
# Sự cố và postmortem

## Bài toán
Nhiều bước ngoặt kiến trúc trong wiki bắt đầu từ một sự cố: Netflix lên cloud sau 3 ngày không gửi được DVD, Twitter viết lại hệ thống sau World Cup 2010, Instagram đi nhiều data center sau trận bão 2012. Trang này gom các sự cố và postmortem để trả lời ba câu:
- sự cố lớn thường có cấu trúc gì;
- vì sao khôi phục thường khó hơn dự kiến;
- tổ chức học được gì và đổi kiến trúc ra sao.

Phần thiết kế để chịu lỗi (zone, region, bulkhead) nằm ở [[do-tin-cay-va-multi-region]]; phần giới hạn thiệt hại khi deploy nằm ở [[deploy-va-release-an-toan]]; quy trình, vai trò và tổ chức trực (ai được gọi, ai chỉ huy) nằm ở [[xu-ly-su-co-va-on-call]].

## Diễn tiến theo thời gian
- **2008 · Netflix:** DB trong data center hỏng dữ liệu, **3 ngày không gửi được DVD**. Kết luận: rời các điểm hỏng đơn lẻ scale dọc, chuyển sang hệ phân tán trên cloud, mất 7 năm. [[netflix-2016-cloud-migration]]
- **2010 · Twitter:** World Cup 2010 làm Twitter liên tục không truy cập được; tối ưu tại chỗ bị tăng trưởng nuốt chửng. Từ đó họ tách monolith Ruby sang JVM; đến 2013 chịu được đỉnh 143.199 tweet/giây. [[twitter-2013-tweets-per-second]]
- **2011 · Netflix:** sự cố AWS US-East (21/4/2011) là bài kiểm tra đầu tiên của kiến trúc cloud. Thứ cứu họ: stateless, 3 zone cùng active, fallback.
  - Thứ chưa tốt: rút khỏi zone lỗi phải làm tay qua từng team; ELB cân theo zone nên máy còn lại trong zone lỗi gánh hết.
  - Bài học họ tự rút: Chaos Monkey không mô phỏng mất cả zone, nên mới có ý tưởng Chaos Gorilla.

  [[netflix-2011-bai-hoc-aws-outage]]
- **2012 · Instagram:** bão ở Virginia làm sập gần nửa số instance; đội nhỏ mất **36 giờ** dựng lại. Đây là một trong các lý do để đi nhiều data center. [[instagram-2015-multi-datacenter]]
- **2012 · Alibaba:** Double 11 năm đầu chưa có stress test toàn hệ thống: DB tồn kho quá tải, NIC đầy, bán vượt tồn kho hàng loạt, nhiều team mất hai tuần xử lý. Năm sau ra đời full-link stress test trên production bằng shadow table. [[alibaba-2019-thap-ky-tien-hoa-database]]
- **2012 · Netflix:** đêm Giáng sinh, một tiến trình bảo trì của AWS chạy nhầm vào dữ liệu trạng thái ELB production ở us-east-1 (mọi AZ); vài ELB rồi thêm nhiều ELB ngừng chuyển traffic, console bị ảnh hưởng khoảng 7 giờ. Netflix chịu được mất một AZ nhưng chưa chịu được lỗi control plane cấp region. [[netflix-2012-su-co-dem-giang-sinh]]
- **2015 · GoCardless:** một migration "vô hại" gây khoảng 15 giây downtime API. Lệnh `ALTER` rất nhanh, nhưng phải **xếp hàng chờ khoá** sau một query đọc dài, và mọi query khác xếp sau nó. Chạy lại trên backup thì chỉ mất vài trăm ms. [[gocardless-2015-postgres-migration-khong-downtime]]
- **2016 · Quora:** không chờ sự cố mà **diễn tập thảm hoạ** (Game Day): dựng lại cả site từ backup ở region khác trong chưa tới 5 giờ. Lộ ra quota ẩn, phụ thuộc thứ tự restore, tên máy hardcode. [[quora-2016-chiu-tham-hoa]]
- **2016 · Ele.me:** diễn tập lỗi bằng **Kennel** (theo mô hình Chaos Monkey) tìm ra: registry không gỡ node đã chết, ngắt mạch đặt ở phía server, **timeout sai khắp nơi** (hard timeout mặc định 20 giây). Cùng năm, client RabbitMQ đóng gói sai `prefetch_count` làm cụm **dùng chung** giữa đơn hàng, vận đơn và merchant tự khoá producer. Ngay hôm đó họ phải dựng cụm riêng cho đơn hàng. Theo tác giả, một nửa quá trình tiến hoá của họ đến từ sự cố. [[eleme-2020-giao-dich-phan-3]] [[eleme-2020-giao-dich-phan-5]]
- **2017 · GoCardless:** RAID của primary hỏng và **Pacemaker không promote được replica**, biến sự cố 1–2 phút thành 1 giờ 50 phút.
  - Lỗi chỉ lộ khi đúng 3 điều kiện cùng xảy ra. Cách sửa là đổi luật colocation "không được ở cùng" thành "phải ở cùng": tương đương về logic, khác hẳn khi có lỗi.
  - Theo GoCardless, automation chạy tốt 2 năm làm **kỹ năng thao tác tay mai một**.

  [[gocardless-2017-incident-postgres]]
- **2017 · Twilio:** ngược với GoCardless cùng năm: failover tự động của Ratequeue được **chaos test mỗi 4 giờ** (tắt primary thật trên staging), nên bug được bắt trước khi cần dùng thật. [[twilio-2017-ratequeue]]
- **2017 · Booking.com:** bộ phận gần 2.000 người, nguyên tắc **"escalations are cheap"** cùng quyền rời đi; Incident Leader chỉ giao việc, Comms lo liên lạc; khôi phục trước, tìm nguyên nhân sau; RFO không tên người, không cả tên team. [[booking-2017-incidents-day-after]]
- **2017 · GitLab:** **mất dữ liệu thật**: dựng lại replica bằng tay dưới áp lực, kỹ sư xoá thư mục dữ liệu trên primary thay vì secondary (khoảng 300 GB); cả năm cơ chế dự phòng đều không dùng được (`pg_dump` 9.2 lỗi âm thầm với DB 9.6, email cảnh báo bị chặn vì DMARC, snapshot đĩa không bật cho DB). Khôi phục từ LVM snapshot 6 giờ trước, mất khoảng 18 giờ; mất khoảng 6 giờ dữ liệu DB. Gốc theo 5 Whys: không ai sở hữu việc kiểm tra backup. [[gitlab-2017-postmortem-mat-du-lieu-db]]
- **2019 · GitLab:** user xoá nhầm một label. Replication sao chép lệnh xoá gần như ngay, nên họ khôi phục từ **replica trễ 8 giờ** trong 90 phút thay vì khoảng 5 giờ+ từ cold backup. Cơ chế được dùng thường xuyên nên cũng được kiểm thử thường xuyên. [[gitlab-2019-delayed-replication]]
- **2019 · Mozilla:** chứng chỉ ký add-on hết hạn. Postmortem cho thấy team **biết** nhưng tin sai rằng Firefox bỏ qua ngày hết hạn, một hiểu nhầm gieo từ sự cố trước. Bản vá phải đi qua kênh thí nghiệm gắn Telemetry vì đó là kênh nhanh nhất; 8 bản add-on và 6 dot release mới vá xong. [[mozilla-2019-su-co-add-ons-chung-chi]]
- **2019 · GitLab:** lỗi tưởng lặt vặt hoá ra làm rớt khoảng 1,5% kết nối SSH; dấu hiệu nhận diện (`t_state = SD`, 0 byte) có từ sớm nhưng không ai đếm, nên ưu tiên muộn. [[gitlab-2019-tyranny-of-the-clock]]
- **2019 · PayPal:** postmortem chỉ có giá trị đầy đủ khi thấy được **mẫu lặp giữa các sự cố**; một nhóm liên phòng ban định nghĩa sự cố, mức nghiêm trọng, và lập cổng báo cáo chung tự đăng lên kênh Slack công khai. Phần quy trình xem [[xu-ly-su-co-va-on-call]]. [[paypal-2021-incident-process]]
- **2019 · GoCardless:** API và worker chậm vì planner Postgres chọn quét primary key cho query `LIMIT 1`: `n_distinct` bị ước thiếu hai bậc do `ANALYZE` lấy mẫu theo page trên dữ liệu ghi theo lô. Sửa bằng tăng statistics target; viết lại thành bài học về planner. [[gocardless-2019-postgres-query-planner]]
- **2020 · GoCardless:** sập 22 phút vì chứng chỉ TLS của Vault **đã gia hạn nhưng chưa được nạp lại**. Bộ khuếch đại: wrapper envconsul (đã tắt retry) thoát khi gia hạn lease thất bại và kéo chết app đang khoẻ. Chẩn đoán vội ("tạo lại chứng chỉ") làm chậm thêm vài phút. [[gocardless-2020-su-co-vault-tls]]
- **2020 · Google:** Meet tăng 30 lần vì COVID-19; SRE **khai báo incident cho một rủi ro năng lực** khi chưa có sự cố nào, chạy như một marathon: chỉ huy ở hai châu lục, mỗi vai một standby, năm workstream với giao diện rõ, giảm dần họp khi dự báo ổn định. [[google-2020-meet-30x]]
- **2021 · Dropbox:** ngân sách 21 phút down/tháng chia cho phát hiện, chẩn đoán, phục hồi: **tự động khai báo SEV**, kiểm tra cấu hình on-call bắt buộc, dashboard dựng sẵn, IMOC phải chắn nhiễu; **"luật 20 phút"** liệt kê mọi kịch bản phục hồi lâu hơn 20 phút (deploy monolith, promote replica, rollback feature gate) rồi sửa từng cái. [[dropbox-2021-incident-management]]
- **2021 · trivago:** xoá nhầm security group Azure AD (thay vì bỏ một user) trong một **việc tay lặp lại**; đồng bộ SCIM làm đúng việc và gỡ toàn bộ nhân viên, kể cả admin, khỏi GitHub organization trong 1 giờ 19 phút. Phục hồi nhờ một bot account gán thẳng vào ứng dụng và log email; group không khôi phục được nên thêm backup định kỳ, admin gán ngoài group. [[trivago-2021-postmortem-xoa-user-github]]
- **2022 · Mozilla:** GCP âm thầm đổi mặc định load balancer sang bật HTTP/3; một header bị chữ thường hoá cộng một kiểm tra phân biệt hoa thường làm Firefox lặp vô hạn trên socket thread, treo trình duyệt gần 2 giờ. Bài học: không có thay đổi nào của mình không có nghĩa là không có thay đổi; cấu hình để "default" là để bên khác quyết định. [[mozilla-2022-firefox-outage]]
- **2023 · OpenAI:** bug trong redis-py (request bị huỷ giữa chừng làm kết nối trong pool bị "bẩn") khiến cache trả **dữ liệu của user khác**; kích hoạt là một thay đổi làm tăng số request bị huỷ. Khoảng 1,2% thuê bao Plus đang hoạt động có thể bị lộ thông tin thanh toán. Sửa: thêm kiểm tra dữ liệu trả về khớp với user đang hỏi. [[openai-2023-su-co-chatgpt-20-3]]
- **2023 · Deno:** DDoS vào `deno.com` vượt khả năng tự scale, kéo sập cả **registry module** (`deno.land/x`, `std`) vì chạy chung website, làm lỗi build của người dùng runtime 90 phút. Cô lập giữa các deployment giữ các tenant khác an toàn. [[deno-2023-deploy-postmortem]]
- **2024 · Canva:** deploy thường lệ + mạng CDN mất gói + gộp request ở CDN + bug lock trong thư viện telemetry làm API Gateway OOM toàn bộ trong 2 phút. Thêm task thì task mới chết theo; **chặn traffic ở CDN rồi mở dần** mới ra được. Đây là báo cáo công khai đầu tiên; nội bộ họ viết báo cáo cho mọi sự cố mức cao và trung bình từ 2017. [[canva-2024-su-co-api-gateway]]
- **2024 · Trigger.dev:** CPU primary 99% suốt khoảng 6 giờ: xmin horizon kẹt làm vacuum ngừng, bảng queue trên Postgres đầy dead tuple (sequential scan phải lướt qua). Thử mọi cách được khuyên đều không gỡ được; **failover dưới 60 giây** mới gỡ. Theo họ, lẽ ra nên failover sớm hơn. [[triggerdev-2024-xmin-horizon-vacuum]]
- **2024 · Inngest:** một tháng nâng cấp queue cho ra bảy sự cố nhỏ: thiết kế đúng trên lý thuyết sai ở cardinality cực cao, publish NATS lỗi im lặng, shard queue nóng, một biểu thức không tối ưu làm ghép event backlog, lỗi đĩa RDS. Không mất dữ liệu. [[inngest-2024-queue-retrospective-thang-10]]
- **2024 · Zalando:** ba buổi sáng liên tiếp cảnh báo thiếu node Elasticsearch, tự đóng mỗi lần; nâng cấp Kubernetes 1.28 làm xáo AZ của pod và lộ hai bug của operator; bản sửa tạm quên một cronjob phụ. Bài học theo Zalando: đọc code. [[zalando-2024-autoscale-elasticsearch]]
- **2024 · Render:** sự cố nội bộ ở staging: một engineer chạy query kiểm tra dữ liệu bằng `psql`, bấm Ctrl+C rồi bỏ đi, nhưng theo Render backend vẫn chạy query hơn 4 giờ, giữ khoá làm migration của mọi lần deploy chồng lên nhau và chặn cả đường lên production. Gỡ bằng kill query; bài học: theo dõi tuổi transaction mở lâu nhất, đặt `application_name`. [[render-2024-postgres-query-don-gian]]
- **2025 · Cloudflare:** bug `useEffect` ở dashboard gọi API lặp lại, trùng lúc deploy Tenant Service (nằm trên đường phân quyền của mọi API), nên service quá tải.
  - **Bản vá trong lúc sự cố làm sập thêm đợt hai**; revert mới khỏi.
  - Restart sinh thundering herd xác thực lại.
  - Không phân biệt được request retry với request mới nên chẩn đoán chậm.

  [[cloudflare-2025-outage-dashboard-api]]
- **2025 · AWS us-east-1 qua hai góc nhìn:** **PlanetScale**: control plane (cả trang status) sập, nhưng DB của khách chạy tiếp nhờ static stability; khi không launch được EC2 thì giữ chặt máy, hoãn backup, bin-pack vtgate. **Render**: không dính đợt lỗi đầu vì chỉ dùng dịch vụ AWS nền tảng và đặt control plane Kubernetes ngoài us-east-1, nhưng công cụ liên lạc khi sự cố cũng hỏng theo. [[planetscale-2025-su-co-aws-us-east-1]] [[render-2025-song-sot-su-co-aws]]
- **2025 · Neon:** job tắt compute rảnh hỏng, subnet hết IP vì AWS CNI giữ dư cả ENI trên node đã đầy; đổi cấu hình CNI giữa sự cố (do đọc nhầm tài liệu) tạo lỗi mới, và **lần revert "cho chắc" ba ngày sau gây sự cố thứ hai**. [[neon-2025-aws-cni-outage]]
- **2025 · Zalando:** cụm Elasticsearch sập vì một client nội bộ hợp lệ gửi 20–100 query aggregation/giây trên trường SKU, quá nhỏ để nổi trên dashboard theo client. Playbook quen thuộc không tác dụng; **tách hai thị trường ra hai cụm** để chia đôi miền lỗi. Theo Zalando: đôi khi tiếng vó là của ngựa vằn. [[zalando-2025-query-tu-dos-search]]
- **2025 · Cloudflare:** sự cố Workers KV 12/6/2025 bắt nguồn từ quyết định rút dự phòng về một nhà cung cấp (biết là tăng rủi ro, coi là tạm). [[cloudflare-2025-workers-kv-thiet-ke-lai]] Cùng ngày, Redpanda kể việc mở sớm một sự cố mức thấp để điều phối và mất thông báo cảnh báo vì alerting thuê ngoài. [[redpanda-2025-su-co-gcp]]
- **2025 · Zig:** bot làm ziglang.org chậm và lỗi 500; mirror cộng đồng che được bản có tag, nhưng mirror **thử lại nguồn gốc quá lâu** nên client không kịp chuyển mirror khác; sửa đặc tả bằng giới hạn timeout. [[zig-2025-first-outage]]
- **2025 · Anthropic:** ba lỗi hạ tầng độc lập cùng làm giảm chất lượng câu trả lời của LLM (định tuyến sai pool context, cấu hình sai trên TPU, lỗi compiler XLA bị một workaround cũ che). Một **thay đổi load balancing thường lệ** đẩy lỗi định tuyến từ 0,8% lên 16% request; routing sticky dồn tác động lên một nhóm người dùng. Phát hiện chậm vì eval không bắt được, triệu chứng khác nhau theo nền tảng, và quyền riêng tư hạn chế việc xem tương tác. [[anthropic-2025-postmortem-ba-su-co]]
- **2026 · Discord:** một thay đổi cấu hình thường lệ (scale dọc pod) làm 17% session dừng đột ngột. Từ đó lỗi lan qua nhiều tầng: monitor bùng nổ → gateway hết RAM vì rate limit chưa chỉnh sau migration → supervisor đơn luồng của voice syncer không bao giờ đuổi kịp → rơi khỏi service discovery.
  - Khôi phục khó: restart từng máy thì máy khoẻ bị quá tải, restart cả cụm thì cold start.
  - Theo Discord: "một đợt tải đủ lớn sẽ tìm ra nút thắt". Tăng cung hay giảm cầu là bài toán kinh tế.

  [[discord-2026-voice-outage]]
- **2026 · Coinbase:** mất một AZ (hỏng làm lạnh) thành khoảng 8 giờ gián đoạn vì hai lỗi cộng dồn: matching engine Raft dồn trong một placement group (chọn vì latency) mất quorum mà **không có failover tự động** và phải sửa code khẩn trong sự cố; Kafka managed (MSK) **không bầu lại leader** do lỗi control plane của AWS. [[coinbase-2026-postmortem-thang-5]]
- **2026 · Railway:** ngắt một nhà mạng đang hỏng làm một site thế hệ đầu mất default route 20 phút; sau đó kết nối storage **kẹt trên mạng quản trị chậm** và 20.000 tunnel giữ địa chỉ peer sai dù mạng đã lành. Mẫu chung theo Railway: trạng thái bắt được trong lúc bất ổn rồi giữ mãi vì không gì khẳng định lại. [[railway-2026-su-co-us-east]]
- **2026 · Inngest:** hard delete một account cascade qua hàng chục bảng trong một transaction; retry xếp hàng sau khoá, query chờ chiếm hết PgBouncer dùng chung, cả nền tảng không tới được DB. Lần tái phát xảy ra đúng lúc kill switch đang rollout; PgBouncer hồi chậm hơn DB khoảng 10 phút. [[inngest-2026-su-co-thang-9]]
- **2026 · Coinbase (tháng 7):** một thay đổi cấu hình "rủi ro thấp" trùng tên resource với Istio ingress gateway của một cụm Kubernetes dùng chung, cắt mọi lưu lượng vào cụm khoảng 50 phút; rollback chậm vì **công cụ deploy cũng đi qua chính gateway đó** và đường break-glass nhiều thủ tục. [[coinbase-2026-postmortem-thang-7]]
- **2026 · Neon:** sau hai sự cố control plane trong một tuần (dependency ngoài hỏng kích một vòng tự khuếch đại), áp chuẩn postmortem của Databricks: viết impact có mẫu số và độ chắc chắn trước, ba mốc thời gian với câu hỏi "cần gì để cắt đôi", 5 Whys rẽ nhánh, "dependency hỏng cũng là lỗi của mình". Hơn 30 bản sửa trong ba tháng, phần lớn ở giá trị mặc định thừa hưởng; backpressure không hoạt động như mong đợi. [[neon-2026-cai-thien-do-tin-cay]]
- **2026 · Railway:** cache CDN sai làm lộ dữ liệu giữa user trong 52 phút; 32 phút từ deploy tới phát hiện; cam kết ưu tiên an toàn hơn tính năng mới. [[railway-2026-su-co-cache-du-lieu-user]]
- **2026 · Cloudflare:** sự cố ở bên ngoài (`.de`); giảm thiểu bằng cách **tắt có chủ đích** xác thực DNSSEC cho riêng `.de` (tương đương Negative Trust Anchor) sau gần 3 giờ, với lý lẽ nêu rõ. Phát hiện thêm bug mã lỗi EDE che nguyên nhân thật. [[cloudflare-2026-dnssec-de-tld]]
- **2026 · Trigger.dev:** ClickHouse managed **tự nâng cấp** và áp giới hạn hard-code cho merge của cột JSON; part không merge được tích hai tuần. Một bản sửa triệu chứng (nâng setting phía đọc) **gỡ lớp bảo vệ vô tình** của bảng runs, rồi query `FINAL` cộng với một khách poll dày tạo vòng phản hồi tới trần RAM. Run vẫn chạy vì đường thực thi không dùng ClickHouse. [[triggerdev-2026-su-co-runs-list]]
- **2026 · Trigger.dev:** bật tính năng lưu chuỗi rỗng làm lộ bug sync Vercel vốn bị che, ghi đè biến môi trường của 121 tổ chức bằng chuỗi rỗng. Khôi phục từ bản sao DB trước sự cố, chép dữ liệu đã mã hoá và **chỉ ghi khi giá trị vẫn rỗng và chưa bị ai sửa**. [[triggerdev-2026-su-co-vercel-env]]
- **2026 · Upstash:** khách báo trước monitoring tính là hai lỗi; check từng replica mỗi phút từ 18 địa điểm (monitoring as code), tách chậm khỏi chết, QStash được check bằng một message thật tới heartbeat; **sự cố chỉ đóng khi check bên ngoài xanh và latency về nền**. [[upstash-2026-uptime-monitoring]]

## Giải phẫu một sự cố lớn
| Thành phần | Ví dụ | Nhận xét |
|---|---|---|
| **Kích hoạt** thường nhỏ, thường lệ | Migration "vô hại" (GoCardless 2015), đổi cấu hình pod (Discord 2026), bug UI (Cloudflare 2025) | Hiếm khi là thay đổi "lớn" |
| **Bộ khuếch đại** | Hàng đợi khoá (GoCardless), retry không jitter (Cloudflare), monitor `:DOWN` hàng loạt (Discord), ELB theo zone (Netflix 2011) | Thứ biến lỗi nhỏ thành sập |
| **Tự động hoá phản tác dụng** | Pacemaker (GoCardless 2017), grace period hết trước khi bàn giao (Discord) | Automation cũng là hệ thống cần test bằng lỗi thật |
| **Giới hạn ẩn** | Quota instance tổng (Quora), rate limit theo host sau khi đổi số pod (Discord), supervisor đơn luồng | Chỉ lộ khi tải hoặc kịch bản bất thường |
| **Bẫy khôi phục** | Vá làm hỏng thêm (Cloudflare), restart gây thundering herd (Cloudflare, Discord), thao tác tay chậm (Netflix 2011, GoCardless 2017) | Khôi phục cũng là một thay đổi rủi ro |
| **Thứ giới hạn thiệt hại** | Tách control/data plane (Cloudflare), 3 zone active (Netflix), delayed replica (GitLab) | Thiết kế trước, không ứng biến được |

## Quy tắc rút ra
1. **Sự cố lớn là tổ hợp:** một thay đổi nhỏ cộng một bộ khuếch đại cộng một giới hạn ẩn. Postmortem tốt tìm ra cả ba, không chỉ thứ kích hoạt (GoCardless, Cloudflare, Discord).
2. **Diễn tập chỉ chứng minh thứ nó mô phỏng.** Netflix có Chaos Monkey nhưng chưa mô phỏng mất zone; GoCardless có failover tự động nhưng chưa thử hai crash cùng lúc; Quora diễn tập mất toàn bộ thì lộ ra quota ẩn.
3. **Cơ chế khôi phục phải được dùng thường xuyên** thì mới chạy được lúc cần (delayed replica của GitLab, Game Day của Quora). Runbook không dùng nhiều năm chắc chắn lỗi thời (GoCardless).
4. **Trong sự cố, ưu tiên revert hơn vá** (Cloudflare); rollback tự động bỏ được quyết định này khỏi tay người. Xem [[deploy-va-release-an-toan]].
5. **Giảm cầu trước, tăng cung sau:** restart hay thêm máy khi cầu còn dồn sẽ tạo thundering herd mới (Discord, Cloudflare). Xem [[hot-partition-va-thundering-herd]].
6. **Thao tác tay không scale:** rút zone, promote replica, chuyển traffic cần là "một nút bấm" (Netflix 2011, GoCardless 2017).
7. **"Nhà cung cấp sập" không phải nguyên nhân**: tìm phòng vệ còn thiếu ở phía mình (timeout, fallback, cache, cô lập) (Neon 2026); bỏ dự phòng để giảm phức tạp là đặt cược có thể thua trong vài tháng (Cloudflare 2025).
8. **Viết impact có mẫu số và độ chắc chắn trước**, rồi hỏi "cần gì để cắt đôi thời gian phát hiện/giảm thiểu" (Neon 2026).
9. **Sự cố lớn thường là lý do của thay đổi kiến trúc lớn** (Netflix 2008 → cloud, Twitter 2010 → JVM, Instagram 2012 → nhiều DC). Khi đọc một cuộc migration, nên tìm sự cố đứng sau nó.
10. **Hành vi "vô tình bảo vệ" là một phần của hệ:** bỏ một hành vi lạ (vứt giá trị rỗng, từ chối dữ liệu phức tạp) có thể lộ ra bug nó đang che. Trigger.dev 2026 gặp hai lần trong một năm. Trước khi sửa triệu chứng, hỏi hành vi hiện tại đang chặn cái gì.
11. **Ghi đè cần lịch sử để khôi phục rẻ;** khôi phục hàng loạt phải kiểm tra điều kiện để không đè lên những gì người dùng đã sửa sau sự cố (Trigger.dev 2026).
12. **Biến ngân sách downtime thành danh sách việc:** liệt kê mọi kịch bản phục hồi vượt ngân sách (Dropbox "luật 20 phút") rồi sửa và diễn tập từng cái.
13. **Hạ chi phí của việc báo động** khi tổ chức lớn lên ("escalations are cheap", Booking 2017; tự khai báo SEV, Dropbox 2021); chống quá tải bằng quyền rời đi, không bằng ngưỡng báo động cao. Chi tiết ở [[xu-ly-su-co-va-on-call]].
14. **"Xong sự cố" được định nghĩa từ phía khách hàng**: check bên ngoài xanh từ mọi điểm và latency về nền, không phải dashboard nội bộ (Upstash 2026). Khách báo trước monitoring là một lỗi riêng.
15. **Định lượng sớm phạm vi ảnh hưởng** của lỗi "chập chờn": GitLab 2019 chỉ thấy 1,5% kết nối bị rớt khi đã gần sửa xong.
16. **Thay đổi "thường lệ" có thể khuếch đại một lỗi nhỏ có sẵn:** Anthropic 2025 một thay đổi load balancing đẩy lỗi định tuyến từ 0,8% lên 16%; khi metric xấu đi, đối chiếu với mọi thay đổi gần đó, kể cả thay đổi không đụng code. [[anthropic-2025-postmortem-ba-su-co]]
17. **Gỡ workaround cũng là một thay đổi rủi ro:** workaround có thể đang che một lỗi khác (Anthropic 2025, approximate top-k). [[anthropic-2025-postmortem-ba-su-co]]
18. **Đồng bộ tự động khuếch đại thao tác sai ở nguồn thành tác động toàn bộ ở đích; giữ một đường vào khẩn cấp ngoài cơ chế đó** (trivago 2021: bot account và admin gán thẳng vào ứng dụng). Ghi rõ mục "where we got lucky" trong postmortem để biến may mắn thành cơ chế. [[trivago-2021-postmortem-xoa-user-github]]

## Câu hỏi mở
- Các postmortem trong wiki đều do chính công ty viết; chưa có nguồn nào đối chiếu từ bên ngoài.
- Postmortem **mất dữ liệu thật**: đã có GitLab 2017 ([[gitlab-2017-postmortem-mat-du-lieu-db]]), mất khoảng 6 giờ dữ liệu DB vì xoá nhầm primary và mọi backup đều hỏng âm thầm.
- Mức đầu tư hợp lý cho diễn tập (Game Day, chaos) theo quy mô công ty: các nguồn không nêu ngưỡng.
- Liên hệ: [[do-tin-cay-va-multi-region]], [[migration-khong-downtime]], [[load-shedding-va-backpressure]] (công cụ giảm cầu trong và sau sự cố).
- Liên hệ: [[tu-dong-hoa-van-hanh]] (automation không chạy đúng lúc hoặc khuếch đại sự cố: GoCardless 2017, OpenAI 2018).
- Liên hệ: [[failover-va-replica]] (failover không chạy hoặc dự phòng đã mục: GoCardless 2017, Cloudflare 2025).
- Liên hệ: [[xu-ly-su-co-va-on-call]] (quy trình, vai trò IMOC/Incident Leader, ChatOps, tổ chức trực).
- Liên hệ: [[observability-va-monitoring]] (hệ giám sát chết cùng hệ được giám sát; đo độ đầy đủ của pipeline log).
