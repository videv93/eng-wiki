---
type: deep-dive
format: "Bài học xuyên sự cố + lộ trình đọc"
is_premium: true
written: 2026-10-28
stage: "3. Quy mô lớn"
difficulty: "Trung bình → Nâng cao"
concepts: [hot-partition-va-thundering-herd, load-shedding-va-backpressure, su-co-va-postmortem, cache-va-invalidation, deploy-va-release-an-toan]
sources: [google-2006-chubby, etsy-2017-consistent-hashing-cache-smearing, linkedin-2018-feed-chiu-tai-dinh, gitlab-2019-tyranny-of-the-clock, medium-2020-email-digest, postman-2020-trieu-ket-noi-dong-thoi, openai-2021-kubernetes-7500-node, shopify-2022-airflow, slack-2022-su-co-2-22-22, discord-2023-su-co-xac-thuc, monzo-2023-giam-tai-khi-spike, canva-2024-su-co-api-gateway, cloudflare-2025-outage-dashboard-api, canva-2026-session-revocations, cloudflare-2026-scaling-security-scans, discord-2026-voice-outage, uber-2026-chong-retry-storm]
---
# Khi chính hệ thống là đám đông: bài học từ 17 nguồn về tải tự gây ra (2006–2026)

> **Deep-dive (nội dung trả phí).** Đây là bài tổng hợp của wiki, không phải bản dịch hay tóm tắt một bài nào. Mọi chi tiết về từng công ty lấy từ trang source tương ứng (link nội bộ tới trang source, mỗi trang có link bài gốc); phần phân loại, phép tính minh hoạ, checklist và lộ trình đọc là của wiki. Ý kiến riêng của công ty ghi "theo X".

## Vì sao cần một trang riêng

Khi nói "hệ thống quá tải", ta thường nghĩ tới người dùng tăng đột biến: một bài viral, một đợt sale. Đọc lại các postmortem trong wiki thì thấy một nhóm sự cố khác, gặp nhiều hơn ta tưởng: **lượng người dùng không đổi, nhưng chính hệ thống tự tạo ra một đám đông**. Một lần deploy làm hàng trăm pod cùng nạp cache, một lịch chạy đúng đầu phút, một vòng retry ở năm tầng, một lần restart làm mọi client cùng đăng nhập lại.

Trang concept [[hot-partition-va-thundering-herd]] đã ghi từng mốc theo năm và các quy tắc 12–19 về mảng này. Trang này đi theo chiều khác: gom các sự cố theo **cơ chế**, chỉ ra công thức chung, những phép tính đơn giản để tự kiểm hệ thống của mình, và một lộ trình đọc từ dễ tới khó.

## 1. Công thức chung: lực đồng bộ × bộ khuếch đại → trần ẩn

Gần như mọi sự cố trong nhóm này có ba thành phần. Thiếu một thì thường không thành sự cố:

1. **Một lực đồng bộ hoá**: thứ làm nhiều tác nhân độc lập hành động *cùng một lúc*. Đồng hồ (NTP làm cron khắp thế giới chạy đúng giây 0), deploy (mọi pod khởi động trong vài phút), sự cố (mọi kết nối rớt cùng giây), sản phẩm (push gửi cho mọi người).
2. **Một bộ khuếch đại**: thứ biến một việc thành nhiều việc. Retry ở nhiều tầng, cache miss biến thành query trên mọi shard, mỗi instance nạp toàn bộ dữ liệu, mỗi process chết gửi thông báo tới mọi process theo dõi nó.
3. **Một trần ẩn**: giới hạn không ai nhìn tới vì bình thường còn xa. `MaxStartups` của sshd (GitLab 2019), hai supervisor đơn luồng (Discord 2026), một lock trong thư viện telemetry (Canva 2024), hàng đợi SQS 500 event/giây (Medium 2020).

Cách đọc này khớp với mẫu "thay đổi nhỏ + bộ khuếch đại + giới hạn ẩn" ở [[su-co-va-postmortem]], nhưng nhấn vào một điều: **lực đồng bộ thường đến từ một việc vận hành hoàn toàn bình thường**. Không ai sai khi deploy, khi đặt cron `0 * * * *`, hay khi restart một service đang lỗi.

## 2. Năm nguồn đồng bộ hoá

| Nguồn | Ví dụ trong wiki | Dấu hiệu nhận ra | Cách phá đồng bộ đã được dùng |
|---|---|---|---|
| **Đồng hồ và lịch** | GitLab 2019: lỗi SSH dồn vào 10 giây đầu mỗi phút, đỉnh gấp 3 nền [[gitlab-2019-tyranny-of-the-clock]]. Shopify 2022: DAG sinh tự động cùng chạy theo chu kỳ [[shopify-2022-airflow]]. Cloudflare 2026: đổi chu kỳ quét 15 → 7 ngày làm 53% account đến hạn cùng lúc [[cloudflare-2026-scaling-security-scans]] | Gom lỗi theo **giây trong phút**, phút trong giờ; đỉnh ở mốc tròn | Jitter phía client; lịch ngẫu nhiên **tất định** (băm từ định danh); giới hạn tốc độ tính từ tổng khối việc |
| **Deploy và khởi động** | Canva 2026: mỗi pod gateway kéo hơn một triệu bản ghi thu hồi từ MySQL lúc khởi động [[canva-2026-session-revocations]]. Postman 2020: mỗi lần deploy là một triệu socket kết nối lại [[postman-2020-trieu-ket-noi-dong-thoi]]. OpenAI 2021: thêm hàng trăm node cùng lúc làm quá tải API server [[openai-2021-kubernetes-7500-node]] | Tải DB/control plane tăng theo **lịch deploy**, không theo traffic | Đưa đường nạp ra khỏi DB nguồn (object storage + GET có điều kiện); tách lớp giữ kết nối khỏi lớp hay deploy; dàn đều việc thêm node |
| **Phục hồi sau sự cố** | Cloudflare 2025: restart Tenant Service làm mọi dashboard xác thực lại cùng lúc [[cloudflare-2025-outage-dashboard-api]]. Discord 2026: restart cả cụm voice thì tạo lại hàng triệu cuộc gọi [[discord-2026-voice-outage]]. Discord 2023: node vừa restart có row cache trống [[discord-2023-su-co-xac-thuc]] | Sự cố có **đợt hai** ngay sau khi "sửa" | Chặn hoặc rate limit đầu vào trước khi restart; mở lại từng phần; kiểm cache hit trước bước tiếp |
| **Retry** | Uber 2026: retry ở mọi hop nhân request theo luỹ thừa độ sâu [[uber-2026-chong-retry-storm]]. LinkedIn 2018: retry budget toàn cục dội đúng vào nhóm máy đang yếu [[linkedin-2018-feed-chiu-tai-dinh]]. Slack 2022: retry của client có backoff và jitter vẫn góp thêm tải [[slack-2022-su-co-2-22-22]] | Traffic vào service lỗi **tăng** khi lỗi tăng | Chỉ retry ở nơi lỗi phát sinh; budget theo đích; đánh dấu request là retry |
| **Hành vi đồng loạt do sản phẩm** | Monzo 2023: nhiều người mở app cùng lúc trước ngày lương hoặc khi nhận push [[monzo-2023-giam-tai-khi-spike]]. Canva 2024: hơn 270.000 request chờ cùng một asset rồi cùng gọi API khi asset tải xong [[canva-2024-su-co-api-gateway]]. Cloudflare 2025: vòng render React gọi API nhiều lần mỗi lần render [[cloudflare-2025-outage-dashboard-api]] | Đỉnh trùng với **một hành động của chính mình**: gửi push, ra bản client, release asset | Gắn lý do request (header như `push-notification`, `app-open`); cắt tải có điều kiện; timeout khi chờ tài nguyên chung |

Điều đáng chú ý khi đặt các dòng cạnh nhau: ba trong năm nguồn (deploy, phục hồi, sản phẩm) là **việc do chính đội vận hành kích hoạt**, nên về lý thuyết có thể biết trước. Postman ghi rằng đợt dâng sau deploy "có thể đoán trước" mà vẫn mất 6–8 giờ mới hồi ([[postman-2020-trieu-ket-noi-dong-thoi]]).

## 3. Bộ khuếch đại: bốn phép tính nên làm trước khi có sự cố

Phần lớn bộ khuếch đại đo được bằng phép nhân đơn giản. Bốn phép dưới đây lấy từ các nguồn; ví dụ số của wiki ghi rõ là minh hoạ.

**a. Retry theo độ sâu.** Theo phân tích của Uber, nếu mỗi hop retry một lần thì tầng ở độ sâu *d* nhận tới 2^d lần request gốc; retry budget 10% hạ cơ số xuống 1,1 nhưng vẫn là luỹ thừa ([[uber-2026-chong-retry-storm]]).
*Minh hoạ của wiki:* chuỗi 4 tầng, mỗi tầng thử tối đa 3 lần (1 lần đầu + 2 retry), service cuối có thể nhận tới 3^4 = 81 lần lượng request khi nó lỗi hoàn toàn. Đó là cấu hình "mặc định hợp lý" ở từng tầng.
Câu hỏi tự kiểm: *đường gọi sâu nhất của bạn có mấy hop, và bao nhiêu hop trong đó tự retry?*

**b. Hàng đợi hữu ích = capacity × timeout của client.** LinkedIn 2018 tính lại: máy chịu khoảng 1.200 QPS, client timeout 400 ms, nên chỉ khoảng 480 request đệm còn có ích; hàng đợi Jetty đặt 5.000, phần dư là RAM, GC và việc làm cho client đã bỏ đi ([[linkedin-2018-feed-chiu-tai-dinh]]). Hàng đợi quá dài không bảo vệ hệ, nó **trì hoãn** lúc từ chối và biến quá tải thành GC liên tục.

**c. Tải khởi động = số instance × dữ liệu nạp mỗi instance.** Canva 2026 chỉ ra tải này không phụ thuộc traffic người dùng; thêm read replica chỉ là chạy theo nó ([[canva-2026-session-revocations]]). Câu hỏi tự kiểm: *nếu ngày mai số pod gấp đôi, tải lúc deploy lên DB gấp mấy?*

**d. Miss khuếch đại theo số shard.** Ở Slack 2022, thành viên GDM nằm trên keyspace shard theo user, nên một lần cache miss là query trên **mọi shard**; tải đọc tăng siêu tuyến tính theo tỷ lệ miss ([[slack-2022-su-co-2-22-22]]). Query chỉ chạy nổi nhờ cache là một phụ thuộc ẩn: hệ chịu được **cache đầy**, không chịu được **cache vừa mất**.

## 4. Trạng thái siêu bền: vì sao gỡ nguyên nhân là chưa đủ

Một điểm chung khó chịu của các sự cố lớn trong nhóm này: **gỡ nguyên nhân kích hoạt không làm hệ tự lành**.

- Slack 2022 đã dừng việc restart Consul từ sớm, nhưng hệ vẫn ở trạng thái quá tải tự duy trì: query timeout nên cache không nạp lại được, cache không nạp nên query tiếp tục timeout ([[slack-2022-su-co-2-22-22]]).
- Canva 2024 thử scale tay số task, nhưng task mới vừa healthy đã bị traffic đè chết ([[canva-2024-su-co-api-gateway]]).
- Discord 2026 restart từng instance thì instance khoẻ phải gánh phần dư và đầy hàng đợi lại; restart cả cụm thì gặp thundering herd khởi động lạnh ([[discord-2026-voice-outage]]).

Cả ba cuối cùng làm cùng một việc theo ba cách: **giảm cầu từ bên ngoài, rồi mở lại từng bước nhỏ**. Slack throttle request boot (người chưa boot chờ, người đã vào dùng gần bình thường), và lần nới đầu tiên tăng quá tay làm tải vọt lại. Canva chặn toàn bộ traffic ở CDN rồi mở lại từ một vùng dưới rate limit chặt. Discord hạ rate limit, restart từng máy và gấp đôi cụm. Theo Discord, khi chạm giới hạn dung lượng thì đó là **bài toán kinh tế**: tăng cung hoặc giảm cầu.

Bài học rút ra cho runbook (tổng hợp của wiki): thứ tự là **chặn → ổn định → mở dần**, và bước "mở dần" cần nút điều chỉnh có sẵn từ trước (rate limit theo vùng, theo loại request, theo trạng thái phiên). Nút đó làm lúc sự cố thường là quá muộn.

## 5. Khi cơ chế bảo vệ quay lại cắn

Phần đáng đọc nhất của nhóm nguồn này là các trường hợp **một cơ chế tốt trở thành bộ khuếch đại**:

- **Gộp request (coalescing)** vốn chống thundering herd ở cache. Ở Canva 2024, chính nó giữ hơn 270.000 request chờ một luồng tải bị kẹt rồi thả tất cả cùng lúc, tạo khoảng 1,5 triệu req/s, gấp 3 đỉnh thường ([[canva-2024-su-co-api-gateway]]).
- **Control plane cache tốt hơn**: theo Slack, Mcrib góp phần vào sự cố không phải vì sai mà vì thay node chết nhanh hơn, làm cache churn nhiều hơn ([[slack-2022-su-co-2-22-22]]).
- **Bỏ việc vô ích**: Medium 2020 bỏ event no-op để tiết kiệm, nhưng chính các no-op từng làm phẳng tải cho service gợi ý phía sau; bỏ chúng thì request tới đó thành cụm đỉnh mỗi 10 phút ([[medium-2020-email-digest]]).
- **Retry budget**: LinkedIn 2018 giới hạn tổng lần thử 2 và 3 ở khoảng 2,5% traffic, nhưng vì giới hạn là toàn cục nên vẫn đủ để dội gấp đôi tải vào đúng nhóm máy đang yếu ([[linkedin-2018-feed-chiu-tai-dinh]]).
- **Rate limit theo host** ở Discord 2026 không được chỉnh lại sau khi chuyển sang Kubernetes: nhiều pod hơn nghĩa là tổng giới hạn lỏng hơn ([[discord-2026-voice-outage]]).
- **Jitter cho retry** không đủ: Slack 2022 đã có backoff và jitter mà retry vẫn góp thêm tải ([[slack-2022-su-co-2-22-22]]). Jitter phá đồng bộ, không giảm tổng lượng.

Mẫu chung (nhận định của wiki): mỗi cơ chế bảo vệ được thiết kế cho **một hình dạng tải**. Khi topology, hình dạng tải hay tốc độ phản ứng thay đổi, tham số của nó cần được tính lại, như mọi cấu hình khác. LinkedIn 2018 nhận xét các giá trị cấu hình được đặt nhiều năm trước, khi hệ chưa từng chịu tải vượt capacity, và không ai còn nhớ lý do.

## 6. Checklist thiết kế

Tổng hợp của wiki từ các nguồn trên; mỗi dòng ghi nguồn gợi ý nó.

**Lịch và job định kỳ**
- [ ] Không có job nào dùng mốc tròn (`:00`, nửa đêm) cho tác vụ chạy trên nhiều bản ghi hoặc nhiều khách; dùng độ lệch tất định theo định danh ([[shopify-2022-airflow]]).
- [ ] Scheduler "đến hạn thì chạy" có giới hạn tốc độ tính từ tổng khối việc, và được tính lại khi đổi chu kỳ hay số khách tăng ([[cloudflare-2026-scaling-security-scans]]).
- [ ] Nếu bạn là nhà cung cấp, có biểu đồ lỗi theo **giây trong phút** ([[gitlab-2019-tyranny-of-the-clock]]).

**Deploy và khởi động**
- [ ] Biết tải mà một lần deploy toàn bộ gây lên DB và control plane, theo số instance hiện tại và gấp đôi ([[canva-2026-session-revocations]], [[openai-2021-kubernetes-7500-node]]).
- [ ] Kết nối bền (websocket) không nằm chung process với code deploy nhiều lần mỗi ngày ([[postman-2020-trieu-ket-noi-dong-thoi]]).
- [ ] Scale-down chờ bàn giao trạng thái xong, không chỉ chờ một grace period cố định ([[discord-2026-voice-outage]]).

**Retry và timeout**
- [ ] Chỉ một tầng retry cho một loại lỗi; tầng trên biết lỗi đến từ đâu ([[uber-2026-chong-retry-storm]]).
- [ ] Retry budget tính theo đích, không theo tổng ([[linkedin-2018-feed-chiu-tai-dinh]]).
- [ ] Request retry được đánh dấu, để lúc sự cố phân biệt được retry với request mới ([[cloudflare-2025-outage-dashboard-api]]).
- [ ] Timeout của thư viện khớp timeout của ứng dụng; hàng đợi không dài hơn capacity × timeout ([[linkedin-2018-feed-chiu-tai-dinh]]).

**Cache**
- [ ] Biết những query nào chỉ chạy nổi nhờ cache, và chúng tốn bao nhiêu khi cache trống ([[slack-2022-su-co-2-22-22]]).
- [ ] Thao tác restart từng node kiểm cache hit rate trước bước tiếp, không chỉ chờ thời gian cố định ([[discord-2023-su-co-xac-thuc]]).
- [ ] Coalescing có timeout: request chờ chung không được chờ vô hạn ([[canva-2024-su-co-api-gateway]]).
- [ ] Có cách tìm và trải key nóng (ví dụ cache smearing) ([[etsy-2017-consistent-hashing-cache-smearing]]).

**Sản phẩm và client**
- [ ] Trước khi gửi push cho mọi người, biết tải mà nó tạo ra và có kế hoạch rải ([[monzo-2023-giam-tai-khi-spike]]).
- [ ] Client gửi kèm lý do request để server cắt tải có chọn lọc ([[monzo-2023-giam-tai-khi-spike]]).
- [ ] Dịch vụ dùng chung làm cho hành vi sai của client rẻ đi, thay vì chỉ trông vào việc giáo dục ([[google-2006-chubby]]).

## 7. Checklist lúc đang có sự cố

1. **Hỏi traffic tăng do ai**: người dùng mới, retry, hay việc nội bộ (deploy, job, restart)? Nếu không trả lời được, đó là việc cần làm sau sự cố ([[cloudflare-2025-outage-dashboard-api]]).
2. **Đừng thêm máy khi cầu còn dồn**: máy mới sẽ chết theo ([[canva-2024-su-co-api-gateway]]).
3. **Cắt tính năng không thiết yếu trước** (Discord 2023 tắt sự kiện đang gõ và đánh dấu đã đọc, khôi phục khoảng một nửa người dùng) ([[discord-2023-su-co-xac-thuc]]).
4. **Revert thường an toàn hơn vá** trong lúc sự cố (Cloudflare 2025 vá làm API sập đợt hai) ([[cloudflare-2025-outage-dashboard-api]]).
5. **Mở lại từng bước nhỏ** và theo dõi goodput sau mỗi bước ([[slack-2022-su-co-2-22-22]]).

## 8. Lộ trình đọc

Thứ tự gợi ý của wiki, từ dễ nhận ra tới khó. Mỗi bước có một câu hỏi để đọc có chủ đích.

**Chặng 1: nhận ra đám đông (Dễ → Trung bình)**
1. [[cloudflare-2025-outage-dashboard-api]] (2025, Dễ): một bug client, một lần deploy, một bản vá làm tệ hơn. *Hỏi: vì sao không ai biết traffic tăng là retry?*
2. [[gitlab-2019-tyranny-of-the-clock]] (2019, Trung bình): điều tra thuần tuý, từ packet capture tới giây trong phút. *Hỏi: con số `T` bị ước sai thì phép tính nào sai theo?*
3. [[medium-2020-email-digest]] (2020, Trung bình): tối ưu làm đổi hình dạng tải. *Hỏi: no-op đang đóng vai gì trong hệ của bạn?*
4. [[monzo-2023-giam-tai-khi-spike]] (2023, Trung bình): đo lãng phí rồi cắt tải theo lý do request. *Hỏi: request nào của bạn có thể trả 304 mà không tính lại?*

**Chặng 2: deploy, restart và cache (Trung bình → Khó)**
5. [[postman-2020-trieu-ket-noi-dong-thoi]] (2020, Trung bình): deploy là thundering herd.
6. [[canva-2026-session-revocations]] (2026, Khó): tải khởi động tỉ lệ số instance, và lời giải bằng object storage.
7. [[discord-2023-su-co-xac-thuc]] (2023, Trung bình): cache nguội sau restart, retry storm, biên an toàn bằng 0.
8. [[etsy-2017-consistent-hashing-cache-smearing]] (2017, Trung bình): khi tải dồn vào một key thay vì một thời điểm.

**Chặng 3: khuếch đại và trạng thái siêu bền (Khó → Nâng cao)**
9. [[linkedin-2018-feed-chiu-tai-dinh]] (2018, Trung bình): hàng đợi, retry budget, timeout; đọc kèm phép tính ở mục 3b.
10. [[canva-2024-su-co-api-gateway]] (2024, Trung bình): coalescing thành bộ khuếch đại.
11. [[slack-2022-su-co-2-22-22]] (2022, Khó): scatter query sau cache và trạng thái siêu bền.
12. [[uber-2026-chong-retry-storm]] (2026, Khó): toán khuếch đại và quyền sở hữu lỗi.
13. [[discord-2026-voice-outage]] (2026, Nâng cao): chuỗi dây chuyền đầy đủ, từ một thay đổi cấu hình tới gấp đôi cụm.

Đọc thêm nếu làm nền tảng: [[shopify-2022-airflow]] và [[cloudflare-2026-scaling-security-scans]] (lịch), [[openai-2021-kubernetes-7500-node]] (control plane), [[google-2006-chubby]] (thiết kế cho client hành xử sai).

## Câu hỏi mở

- Có nguồn nào **đo trước** tải tự gây ra (ví dụ một bài load test chuyên cho kịch bản "deploy toàn bộ" hay "restart cả cụm") thay vì phát hiện qua sự cố? [[load-test-va-capacity]] có diễn tập đỉnh do push, nhưng chưa thấy nguồn cho deploy hay phục hồi.
- Quyền sở hữu lỗi kiểu Uber cần phân tích phụ thuộc trên đường request. Với hệ nhỏ hơn không có service mesh, cách đơn giản nhất đạt được "chỉ một tầng retry" là gì? Chưa có nguồn so sánh.
- Jitter phá đồng bộ nhưng không giảm tổng lượng (Slack 2022). Ranh giới giữa "rải đều là đủ" và "phải cắt bớt" nằm ở đâu? Các nguồn hiện chỉ trả lời theo từng trường hợp.

## Liên hệ

- Concept: [[hot-partition-va-thundering-herd]] · [[load-shedding-va-backpressure]] · [[su-co-va-postmortem]] · [[cache-va-invalidation]] · [[deploy-va-release-an-toan]]
- Lộ trình tổng: [[overview]] (thứ tự đọc 26)

## Nguồn và ghi công

Mọi nguồn là bài engineering blog công khai của các công ty; wiki chỉ dẫn lại ý chính bằng lời của mình. Đọc bài gốc để có đầy đủ ngữ cảnh.

| Năm | Công ty | Trang wiki | Bài gốc |
|---|---|---|---|
| 2006 | Google (qua blog acolyer) | [[google-2006-chubby]] | [blog.acolyer.org](https://blog.acolyer.org/2015/02/13/the-chubby-lock-service-for-loosely-coupled-distributed-systems/) |
| 2017 | Etsy | [[etsy-2017-consistent-hashing-cache-smearing]] | [etsy.com/codeascraft](https://www.etsy.com/codeascraft/how-etsy-caches) |
| 2018 | LinkedIn | [[linkedin-2018-feed-chiu-tai-dinh]] | [engineering.linkedin.com](https://engineering.linkedin.com/blog/2018/05/making-linkedin-s-organic-feed-handle-peak-traffic) |
| 2019 | GitLab | [[gitlab-2019-tyranny-of-the-clock]] | [about.gitlab.com](https://about.gitlab.com/blog/tyranny-of-the-clock/) |
| 2020 | Medium | [[medium-2020-email-digest]] | [medium.engineering](https://medium.engineering/scaling-email-infrastructure-for-medium-digest-254223c883b8) |
| 2020 | Postman | [[postman-2020-trieu-ket-noi-dong-thoi]] | [medium.com/better-practices](https://medium.com/better-practices/how-postman-engineering-handles-a-million-concurrent-connections-15c8807f6393) |
| 2021 | OpenAI | [[openai-2021-kubernetes-7500-node]] | [openai.com](https://openai.com/research/scaling-kubernetes-to-7500-nodes) |
| 2022 | Shopify | [[shopify-2022-airflow]] | [Shopify Engineering](https://shopifyengineering.myshopify.com/blogs/engineering/lessons-learned-apache-airflow-scale) |
| 2022 | Slack | [[slack-2022-su-co-2-22-22]] | [slack.engineering](https://slack.engineering/slacks-incident-on-2-22-22/) |
| 2023 | Discord | [[discord-2023-su-co-xac-thuc]] | [discord.com/blog](https://discord.com/blog/authentication-outage) |
| 2023 | Monzo | [[monzo-2023-giam-tai-khi-spike]] | [monzo.com/blog](https://monzo.com/blog/2023/10/12/protecting-our-platform-from-spikes-in-usage-by-reducing-load-from-the-monzo) |
| 2024 | Canva | [[canva-2024-su-co-api-gateway]] | [canva.dev](https://www.canva.dev/blog/engineering/canva-incident-report-api-gateway-outage/) |
| 2025 | Cloudflare | [[cloudflare-2025-outage-dashboard-api]] | [blog.cloudflare.com](https://blog.cloudflare.com/deep-dive-into-cloudflares-sept-12-dashboard-and-api-outage/) |
| 2026 | Canva | [[canva-2026-session-revocations]] | [canva.dev](https://www.canva.dev/blog/engineering/session-revocations-at-scale/) |
| 2026 | Cloudflare | [[cloudflare-2026-scaling-security-scans]] | [blog.cloudflare.com](https://blog.cloudflare.com/scaling-security-scans/) |
| 2026 | Discord | [[discord-2026-voice-outage]] | [discord.com/blog](https://discord.com/blog/behind-the-scenes-of-the-3-25-26-voice-outage) |
| 2026 | Uber | [[uber-2026-chong-retry-storm]] | [uber.com/blog](https://www.uber.com/us/en/blog/protecting-against-retry-storms/) |
