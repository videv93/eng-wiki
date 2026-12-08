---
type: deep-dive
format: "Bài học xuyên nguồn + checklist theo mốc thời gian + lộ trình đọc"
is_premium: true
written: 2026-11-25
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
concepts: [load-test-va-capacity, load-shedding-va-backpressure, deploy-va-release-an-toan, tu-dong-hoa-van-hanh, cache-va-invalidation, hot-partition-va-thundering-herd, chi-phi-ha-tang]
sources: [meta-2008-election-counter, meta-2009-live-feed-inauguration, meta-2009-hammering-usernames, meta-2009-username-land-rush, twitter-2013-tweets-per-second, hotstar-2019-traffic-song-than, tinder-2020-ultimate-load-test, riotgames-2020-load-test-valorant, dream11-2021-scale-in-scale-out, dream11-2021-torque-performance-testing, etsy-2021-chuan-bi-mua-le-2020, meta-2023-ha-tang-threads, meta-2026-world-cup-ky-luc-traffic]
---
# Đỉnh tải có hẹn trước: chuẩn bị cho ngày sự kiện, từ Facebook 2008 tới Meta 2026

> **Deep-dive (nội dung trả phí).** Đây là bài tổng hợp của wiki từ 13 trang source (7 công ty, 2008–2026), không phải bản dịch hay tóm tắt một bài nào. Chi tiết của từng hệ thống lấy từ trang source tương ứng (mỗi trang có link bài gốc). Phần khung "ba điều chưa biết", năm việc chuẩn bị, phép tính minh hoạ, bảng triệu chứng, checklist và lộ trình đọc là của wiki. Số liệu là theo công ty viết bài, kèm năm. Tên công ty theo thời điểm bài: "Facebook" cho các bài 2008–2009, "Meta" cho các bài 2023 và 2026; "Hotstar" cho bài 2019.

## Vì sao cần một trang riêng

Concept [[load-test-va-capacity]] trả lời câu hỏi "test thế nào": sinh tải ra sao, chạy ở môi trường nào, khi nào gọi là qua. Trang này hỏi câu rộng hơn: **khi biết trước ngày giờ của một đỉnh tải** (bầu cử, World Cup, mùa giải IPL, Cyber Monday, ngày ra mắt game hay sản phẩm), cả đội phải làm những gì trong mấy tuần trước đó, trong đêm sự kiện, và sau đó?

Đọc liền 13 nguồn thì thấy cùng một bộ việc lặp lại ở các công ty không liên quan nhau, và ở Facebook/Meta thì bộ việc đó tiến hoá rõ qua 18 năm: từ một script viết trong một ngày (2008) tới một runbook dùng lại cho Olympic 2028 (2026). Trang này gom các nguồn theo việc, không theo năm, để một đội nhỏ hơn cũng dùng được: một shop chuẩn bị cho flash sale, một app ngân hàng trước đợt hoàn thuế, một hệ đặt vé trước ngày mở bán.

## 1. Biết ngày, chưa biết ba thứ

*Tổng hợp của wiki.* Sự kiện có hẹn trước khác tăng trưởng thường ở chỗ **ngày giờ đã biết**, nên có thời gian chuẩn bị, nhưng không rollout dần được: mọi user tới cùng lúc ([[meta-2009-live-feed-inauguration]], [[tinder-2020-ultimate-load-test]]). Trong các nguồn, thứ chưa biết luôn thuộc một trong ba loại:

1. **Độ lớn.** Facebook 2009 không đoán được bao nhiêu trong 200 triệu user sẽ vào chọn username ([[meta-2009-hammering-usernames]]). Tinder ước 1,2 lần traffic Chủ nhật thường, đặt mục tiêu chịu 3 lần, và traffic ngày ra mắt vượt xa ước lượng ban đầu ([[tinder-2020-ultimate-load-test]]). Etsy 2020 nói thẳng mùa lễ năm đó không đoán được ([[etsy-2021-chuan-bi-mua-le-2020]]).
2. **Hình dạng.** Đỉnh nhọn tới mức nào, kéo dài bao lâu, rơi vào giờ nào. Phần lớn công sức ở mục 2 là để trả lời câu này.
3. **Hành vi của client.** Code client chạy trên hàng triệu máy sinh ra tải mà server không chọn: poll đều đặn, chuyển tab, bấm lại ([[meta-2009-live-feed-inauguration]]).

| Năm | Công ty, sự kiện | Đã biết trước | Con số theo bài | Nguồn |
|---|---|---|---|---|
| 2008 | Facebook, counter "I voted!" ngày bầu cử Mỹ | Ngày bầu cử; tính năng chốt trước một ngày | Hơn 5,4 triệu click, hơn 3,6 tỉ request trong chưa tới 24 giờ | [[meta-2008-election-counter]] |
| 2009 | Facebook, live feed lễ nhậm chức | Ngày lễ nhậm chức (20/1/2009) | 2 triệu status, đỉnh hơn 1 triệu user đồng thời | [[meta-2009-live-feed-inauguration]] |
| 2009 | Facebook, mở đăng ký username | Facebook tự chọn giờ mở | Hơn 200.000 tên trong 3 phút đầu, hơn 1 triệu trong giờ đầu | [[meta-2009-hammering-usernames]], [[meta-2009-username-land-rush]] |
| 2013 | Twitter, đỉnh tweet | 3/8/2013, lúc TV Nhật chiếu *Castle in the Sky*; bài không kể chuẩn bị riêng cho buổi chiếu, chỉ kể việc thiết kế lại sau World Cup 2010 | 143.199 tweet/giây, khoảng 25 lần mức thường | [[twitter-2013-tweets-per-second]] |
| 2019 | Hotstar, cricket (IPL) | Lịch thi đấu | Scale-up mất khoảng 4 phút, tức "lỡ khoảng 2 triệu người" | [[hotstar-2019-traffic-song-than]] |
| 2019 | Tinder, Swipe Night | Tối 6/10/2019, khung 18h–24h | Mục tiêu 3 lần traffic Chủ nhật | [[tinder-2020-ultimate-load-test]] |
| 2020 | Riot Games, ra mắt VALORANT | Ngày ra mắt (6/2020) | Mục tiêu 2 triệu người đồng thời mỗi shard | [[riotgames-2020-load-test-valorant]] |
| 2020 | Dream11, mùa IPL | Lịch thi đấu | Hơn 5,5 triệu user đồng thời; benchmark ở 5 lần tải thường | [[dream11-2021-scale-in-scale-out]], [[dream11-2021-torque-performance-testing]] |
| 2020 | Etsy, mùa lễ cuối năm | Lịch Cyber Monday | MySQL shard khoảng 1,5 triệu query/giây, Memcache hơn 20 triệu request/giây | [[etsy-2021-chuan-bi-mua-le-2020]] |
| 2023 | Meta, ra mắt Threads | Team hạ tầng biết trước hai ngày | Hơn 100 triệu lượt đăng ký trong năm ngày | [[meta-2023-ha-tang-threads]] |
| 2026 | Meta, World Cup | Lịch 104 trận trong 39 ngày | WhatsApp hơn 30 triệu tin/giây ở trận chung kết | [[meta-2026-world-cup-ky-luc-traffic]] |

Dòng Twitter là ngoại lệ có chủ ý: đó là con đường thứ hai, **thiết kế cho đỉnh** để không phải chuẩn bị riêng cho từng sự kiện. World Cup 2010 làm Twitter liên tục không truy cập được; ba năm sau, sau khi chuyển từ Ruby monolith sang service trên JVM, đỉnh gấp khoảng 25 lần đi qua mà user không thấy gián đoạn ([[twitter-2013-tweets-per-second]]). Mục 4 quay lại ý này với Meta.

## 2. Hình dạng đỉnh quan trọng hơn con số

*Tổng hợp của wiki.* Bốn nguồn (Hotstar, Dream11, Tinder, Meta 2026) mô tả kỹ hình dạng đỉnh hơn là độ lớn. Đọc chung thì có ba trục:

**Độ dốc so với thời gian scale-up.** Hotstar gọi traffic cricket là "sóng thần": số user đồng thời tăng vọt trong vài phút khi đội Ấn Độ ra sân. Thêm node khoảng 90 giây, tạo container và khởi động app khoảng 75 giây, cộng thời gian thu metric và quyết định, tổng khoảng 4 phút ([[hotstar-2019-traffic-song-than]]). Dream11 liệt kê các lý do autoscaling không kịp: cấp máy chậm, spot khan đúng giờ cao điểm, load balancer phải pre-warm, API của cloud bị rate limiting ([[dream11-2021-scale-in-scale-out]]). Ở Tinder, autoscaler của Dynamo mất 10 phút để phản ứng khi push toàn quốc dồn tới ([[tinder-2020-ultimate-load-test]]).

**Đỉnh rơi vào khoảnh khắc nào.** Meta đối chiếu diễn biến trận với egress toàn cầu và thấy đỉnh chia sẻ rơi vào giờ nghỉ, giữa hiệp, hết giờ và trao giải, không phải lúc bóng lăn; lớn nhất là tiếng còi hết thời gian chính thức của trận chung kết: +46% trong khoảng 4 phút ([[meta-2026-world-cup-ky-luc-traffic]]). Dream11 thấy traffic trước và sau giờ bắt đầu trận khác hẳn nhau và dồn vào các nhóm service khác nhau, nên mô hình tải phải theo hình dạng ngày thi đấu, không chỉ một con số RPM ([[dream11-2021-torque-performance-testing]]).

**Các region cùng lúc hay lệch pha.** Với sự kiện như Giao thừa, đỉnh ở các region lệch nhau hàng giờ nên region rảnh đỡ region bận. World Cup 2026 thì mọi region đạt đỉnh cùng lúc, không có capacity rảnh để mượn, nên phần WhatsApp của bài kể việc dự báo đỉnh riêng cho từng region thay vì nhân một hệ số toàn cầu ([[meta-2026-world-cup-ky-luc-traffic]]).

*Nhận định của wiki.* Trục thứ ba ít được nhắc nhất nhưng đổi chiến lược nhiều nhất: dời tải giữa các region là cách rẻ nhất chừng nào đỉnh còn lệch pha, và mất tác dụng đúng vào sự kiện lớn nhất. Một hệ chỉ có một region (phần lớn hệ thống ở Việt Nam) thì luôn ở trường hợp "cùng lúc".

## 3. Năm việc chuẩn bị

*Tổng hợp của wiki: năm việc sau xuất hiện ở ít nhất ba nguồn mỗi việc. Mỗi việc kèm dòng "Cái giá" lấy từ nguồn; nguồn không nói thì ghi rõ.*

### 3.1. Đo trên traffic thật trước ngày

Load test tổng hợp có, nhưng các nguồn coi trọng hơn việc **cho code của đêm sự kiện chạy trên traffic thật** từ trước:

- **Dark launch.** Hai tuần trước khi mở username, Facebook cho một phần query của user gọi "im lặng" vào backend sẽ gánh traffic đêm launch ([[meta-2009-hammering-usernames]]). Vài tuần trước lễ nhậm chức, JavaScript của live feed được dark launch trên home.php, tăng giảm được rate, và client gửi stat về vì server không thấy phần đi qua CDN ([[meta-2009-live-feed-inauguration]]).
- **Traffic production có kill switch.** Tinder gửi request fire-and-forget từ một service lúc mở app để giả lập người xem Swipe Night, tăng 1% → 10% → 25% → 100% trong khi theo dõi p50/p90/p99; buổi diễn tập cuối là gửi push thật trong 5 phút tới mọi member ở Mỹ có bật loại notification đó ([[tinder-2020-ultimate-load-test]]).
- **Replay chồng lên traffic thật.** "Scale day" của Etsy đầu 10/2020: hơn 15 đội nâng capacity cho 3 lần traffic tháng 8, rồi replay request chồng lên traffic thật, tăng dần ([[etsy-2021-chuan-bi-mua-le-2020]]).
- **Game day theo mức dự báo.** Dream11 chạy game day bằng Torque để tìm điểm bão hoà và giới hạn của chính cloud provider ([[dream11-2021-scale-in-scale-out]]); Riot tăng gấp đôi từng bậc từ 1.000 người, lần 2 triệu người đầu tiên qua khi còn chưa tới hai tuần trước ngày ra mắt ([[riotgames-2020-load-test-valorant]]).

Thứ lộ ra hiếm khi là code nghiệp vụ: log quá nhiều làm nghẽn khâu phân tích, network nghẽn (dark launch username); network cấu hình sai, nghẽn sinh id trong database, nghẽn ghi từ data center bờ Đông (load test hơn 10 lần tải thật, [[meta-2009-username-land-rush]]); bottleneck cấu hình ở vài cluster Memcache và relay StatsD ([[etsy-2021-chuan-bi-mua-le-2020]]).

**Cái giá.** Tác giả bài Etsy vốn hoài nghi load test toàn site, vì hệ thống được làm an toàn để test thường khác production; kết luận của bài là scale day hữu ích để kiểm quota, công cụ scale và bottleneck cấu hình, không phải để chứng minh chính xác mức tải chịu được. Về công sức, Riot phải viết riêng harness giả lập người chơi và game server giả; Dream11 dựng cả một framework (Torque) để điều phối nhiều máy sinh tải. Các bài không nêu chi phí tiền của những lần chạy này.

### 3.2. Có capacity sẵn trước khi cần

Năm nguồn dưới đây đi tới cùng một chỗ: với đỉnh dốc, **capacity phải có trước**, autoscaler chỉ là lớp phụ.

- **Buffer bằng độ dốc nhân thời gian scale-up.** Hotstar định nghĩa buffer là mức tăng tối đa có thể xảy ra trong khoảng thời gian scale-up, và trong sự kiện live đặt +2 triệu user (chính sách bậc thang) hoặc +30% traffic (chính sách theo traffic) ([[hotstar-2019-traffic-song-than]]).
- **Dự báo rồi scale theo lịch.** Dream11 dự báo concurrency theo giờ bằng XGBoost với hàm loss không chấp nhận dự báo thiếu, rồi scale trước, trong và sau trận theo các bậc đã kiểm chứng ở game day ([[dream11-2021-scale-in-scale-out]]).
- **Buffer cấp trước ở mọi tầng.** Với Instagram trong World Cup 2026, theo Meta đây là lever hiệu quả nhất của cả giải: đỉnh không phải chờ autoscaling ([[meta-2026-world-cup-ky-luc-traffic]]).
- **Capacity nằm ngoài tay mình.** Etsy xin quota GCP trước đầu tháng 9 và báo GCP ước lượng cận trên nhiều tuần trước để có đúng loại máy ở đúng region ([[etsy-2021-chuan-bi-mua-le-2020]]). Đội edge của Meta làm việc với ISP hàng tháng trước giải ([[meta-2026-world-cup-ky-luc-traffic]]).
- **Khi chỉ được báo trước hai ngày.** Xin capacity mới cho Threads mất vài ngày, nên ngắn hạn ZippyDB dựa vào multi-tenancy: chuyển allocation chưa dùng giữa các keyspace, dùng slack và buffer DR, cho host chạy utilization cao hơn trong vài ngày, tất cả là thay đổi config thường ngày ([[meta-2023-ha-tang-threads]]).

**Cái giá.** Trước 2019, Hotstar scale trước sự kiện "một cách bi quan" và tốn rất nhiều chi phí hạ tầng; sau khi có auto-scaler, IPL 2019 chạy hơn 2 lần tải với lượng compute ít hơn 10 lần, nhưng chính Hotstar cho rằng phần lớn là nhờ làm service gọn hơn ([[hotstar-2019-traffic-song-than]]). Dream11 báo chi phí hạ tầng hằng tháng giảm 50% khi scale theo dự báo ([[dream11-2021-scale-in-scale-out]]). *Nhận định của wiki:* cách làm của Threads là tạm tiêu vào phần dự phòng cho DR và vào biên utilization; bài không nêu rủi ro của mấy ngày đó.

### 3.3. Dựng lại hot path cho đúng kiểu tải của sự kiện

Sự kiện thường dồn tải vào **một chỗ** mà ngày thường không nóng. Các nguồn sửa chỗ đó trước ngày, không trông vào scale chung:

- **Một key mà mọi client cùng đọc.** Counter bầu cử 2008: script tail log Scribe, cộng theo bang, ghi vào một key memcached; browser poll mỗi 10 giây, key được nhân 20 bản trên nhiều server ([[meta-2008-election-counter]]). Tab "Everyone" của live feed 2009: script nạp status vào một key memcache được replicate, client lấy qua CDN với invalidation interval ngắn vì dữ liệu public ([[meta-2009-live-feed-inauguration]]).
- **Một câu hỏi mà database không chịu nổi.** Kiểm tên còn trống cho 200 triệu user: Facebook đưa database ra khỏi read path bằng một tier memcache riêng chứa mọi tên đã gán (khoảng 1 TB), database vẫn là source of truth cuối, tranh chấp phát hiện bằng optimistic concurrency control ([[meta-2009-username-land-rush]]).
- **Chia dữ liệu trước khi cần.** Team ZippyDB reshard trước cho Threads để chịu tăng 100 lần, xong vừa kịp lúc mở traffic ([[meta-2023-ha-tang-threads]]). Riot chia người chơi vào 64 bảng theo hash ID ngay từ đầu để thêm database chỉ là dời bảng ([[riotgames-2020-load-test-valorant]]).
- **Việc nặng không chặn user.** Việc follow lại những người đã follow trên Instagram chạy qua Async; số job cao hơn dự kiến vài bậc nhưng được xếp queue trong rate limit, bảo vệ database social graph phía sau ([[meta-2023-ha-tang-threads]]).

**Cái giá.** Memcache của username land rush thành dữ liệu phải giữ: vài tuần sau hai node chết và phải dựng lại bằng replay log Scribe ([[meta-2009-username-land-rush]]). CDN cho dữ liệu động sinh lỗi mới: client hỏi theo timestamp lớn nhất đã nhận, nên khi không có story mới thì response rỗng bị cache mãi và client lặp vô hạn ([[meta-2009-live-feed-inauguration]]). Scribe flush 30 giây một lần nên counter nhảy chậm, client phải được sửa để tiến dần tới số thật ([[meta-2008-election-counter]]).

### 3.4. Lever giảm tải, xếp theo mức hy sinh

- **Facebook 2009, username:** đa số lever đổi trong dưới một phút: bỏ typing notification của Chat, giảm số story mặc định, tắt chat bar, People You May Know, comment/like. Phương án cuối ("nuclear option") là tắt Chat, tắt Home, cắt gần hết Profile ([[meta-2009-hammering-usernames]]).
- **Facebook 2009, lễ nhậm chức:** ba mươi lever như số story, tần suất refresh ([[meta-2009-live-feed-inauguration]]).
- **Meta 2026, Instagram:** graceful degradation theo quốc gia cho trận rủi ro cao (bỏ tải nền không quan trọng ở Brazil, Argentina, Ấn Độ, Indonesia, Tây Ban Nha), chặn đỉnh ở serving layer lan xuống hệ dữ liệu, cảnh báo sớm trước khi chạm ngưỡng ([[meta-2026-world-cup-ky-luc-traffic]]).

*Nhận định của wiki.* Hai bài 2009 có cùng một kết quả đáng chú ý: không dùng nuclear option nào, và qua peak lễ nhậm chức không phải giảm tính năng nào. Giá trị của lever nằm ở chỗ **có sẵn và đổi được trong một phút**, kể cả khi không bao giờ kéo. Lever 2026 hẹp hơn lever 2009: cắt theo quốc gia và chỉ cắt tải nền, thay vì tắt cả một tính năng cho mọi người.

**Cái giá.** User mất tính năng khi lever được kéo; phương án cuối của Facebook là cắt gần hết Profile. Bài 2026 không nêu tải nền nào bị bỏ hay user thấy gì.

### 3.5. Chính sách thay đổi trong cửa sổ sự kiện

Ba nguồn nằm ở ba điểm khác nhau trên cùng một trục:

| Chính sách | Ai, khi nào | Lý do theo bài |
|---|---|---|
| Freeze: dừng continuous deployment, hoãn diễn tập DR | "Playbook thường" của Meta trước World Cup 2026 | Bài chỉ nói đây là việc thường làm |
| Slush: vài tuần hạn chế deploy thay đổi có thể làm phiền người bán, đội hỗ trợ hoặc hạ tầng; thay đổi cần thiết vẫn đẩy | Etsy, hơn mười năm | "Capacity" còn là sức của người bán và nhân viên |
| Không freeze, ship như thường cả lúc đỉnh | Meta, World Cup 2026 | Nhiều năm đầu tư độ tin cậy |

Nguồn: [[meta-2026-world-cup-ky-luc-traffic]], [[etsy-2021-chuan-bi-mua-le-2020]]. Etsy vẫn deploy một thay đổi nhỏ (báo chậm giao hàng của bưu điện) vào giờ cao điểm Cyber Monday 2020, biên dịch lại code trên hơn 1.000 host, không có incident. Twitter 2013 cho thấy công cụ làm việc này an toàn: Decider bật tắt tính năng theo % traffic, code deploy ở trạng thái "off" rồi tăng dần, tách deploy khỏi release ([[twitter-2013-tweets-per-second]]).

**Cái giá.** Cả hai bài ghi việc không freeze là **kết quả** của nhiều năm đầu tư (continuous deployment, postmortem không đổ lỗi và ít công cụ quen thuộc ở Etsy; độ tin cậy tích luỹ ở Meta), không phải điểm xuất phát. Không nguồn nào nêu cái giá của freeze.

## 4. Facebook đến Meta: từ hack một ngày tới runbook

*Tổng hợp của wiki từ sáu nguồn Facebook/Meta.*

| Năm | Cách chuẩn bị | Ai gánh phần chính | Nguồn |
|---|---|---|---|
| 2008 | Một tính năng chốt trước một ngày; Scribe + script + memcached, heartbeat báo khi script chết | Một nhóm nhỏ, code riêng cho sự kiện | [[meta-2008-election-counter]] |
| 2009 | Dark launch vài tuần, ba mươi lever, CDN cho dữ liệu public | Đội của tính năng | [[meta-2009-live-feed-inauguration]] |
| 2009 | Tách tài nguyên, war room nhiều đội, dark launch hai tuần, load test hơn 10 lần, lever và nuclear option; Facebook tự chọn giờ thấp điểm (thứ Sáu 21:00 Pacific) | War room gồm dev, network, system, security, SRE, product | [[meta-2009-hammering-usernames]], [[meta-2009-username-land-rush]] |
| 2023 | Báo trước hai ngày; hạ tầng chung hấp thụ bằng config thường ngày, reshard trước, Async tự điều nhịp | Hạ tầng chung (ZippyDB, Async) | [[meta-2023-ha-tang-threads]] |
| 2026 | Taiji, Katran, Proxygen, global load balancing và AutoScaling tự động; buffer cấp trước (Instagram), dự báo từng region và load test hơn 100 service (WhatsApp); không freeze; runbook cho Olympic 2028 | Các lớp tự động + runbook | [[meta-2026-world-cup-ky-luc-traffic]] |

*Nhận định của wiki.* Năm 2009, mỗi sự kiện là một dự án riêng có war room. Năm 2023, theo Meta, ngoài việc xin capacity gấp thì mọi thứ (phân bổ lại, load balancing, scale up) tự động. Năm 2026, việc chuẩn bị là một runbook dùng lại. Đó là con đường Twitter đi sau 2010 (mục 1): đầu tư vào nền tảng để sự kiện thôi là dự án. Nhưng hai thứ không biến mất qua 18 năm: **buffer có trước** và **lever giảm tải chuẩn bị trước**. Cả hai có trong bài 2009 lẫn bài 2026.

Một chi tiết nhỏ: khi công ty tự chọn giờ (username 2009, mở traffic Threads lúc nửa đêm giờ Anh), giờ mở được chọn; khi sự kiện từ bên ngoài (lễ nhậm chức, World Cup) thì không. Bài username ghi đó là giờ thấp điểm; bài Threads không nói vì sao chọn giờ đó.

**Giới hạn của nguồn.** Bài World Cup 2026 là bài tổng kết ngắn, ít chi tiết kỹ thuật; mọi nhận định trong đó là theo Meta. Wiki không có nguồn Meta nào kể một sự kiện có hẹn trước đi sai.

## 5. Phép tính minh hoạ

*Minh hoạ của wiki, không phải cách các công ty tự tính.*

**Buffer của Hotstar là một phép nhân.** Hotstar nói scale-up khoảng 4 phút tương đương "lỡ khoảng 2 triệu người", tức độ dốc khoảng 500.000 user/phút. Buffer +2 triệu user cho sự kiện live đúng bằng độ dốc nhân thời gian scale-up, khớp với định nghĩa buffer của chính bài ([[hotstar-2019-traffic-song-than]]). Hệ quả: rút thời gian scale-up còn 2 phút thì buffer cần giảm một nửa. Bài học "rút ngắn khởi động thì rẻ hơn giữ dư" của trang source là từ đây.

**Áp cùng công thức vào một đỉnh của Meta.** Đỉnh lớn nhất World Cup 2026 là +46% trong khoảng 4 phút ([[meta-2026-world-cup-ky-luc-traffic]]). Nếu, giả sử, một hệ cần 4 phút để scale như Hotstar 2019, thì muốn không lỡ ai, nó phải có sẵn khoảng 46% capacity trên mức ngay trước đỉnh. Đây là số giả định ghép từ hai công ty, chỉ để thấy vì sao buffer cấp trước được Meta gọi là lever hiệu quả nhất; bài không nêu thời gian scale-up của Meta.

**Counter bầu cử 2008 chịu bao nhiêu request mỗi giây.** Hơn 3,6 tỉ request trong chưa tới 24 giờ ([[meta-2008-election-counter]]) là trung bình **ít nhất** khoảng 3,6 × 10⁹ / 86.400 ≈ 41.700 request/giây. Nếu gần như mọi request là lần poll 10 giây, tương đương khoảng 417.000 browser poll cùng lúc ở mức trung bình; chia đều cho 20 bản của key thì mỗi bản khoảng 2.100 request/giây. Đỉnh chắc chắn cao hơn trung bình; bài không nêu tải từng server.

**Biên an toàn của Tinder.** Mục tiêu 3 lần so với ước lượng 1,2 lần là biên khoảng 2,5 lần trên chính ước lượng ([[tinder-2020-ultimate-load-test]]). Bài nói traffic thật vượt xa ước lượng ban đầu nhưng không nói có vượt mục tiêu 3 lần không, nên không kết luận được biên đó đủ hay thừa.

## 6. Bảng triệu chứng: các nguồn đã vấp ở đâu

*Tổng hợp của wiki; mỗi dòng là điều nguồn tự kể.*

| Triệu chứng | Nguyên nhân theo nguồn | Cách xử lý đã dùng | Mở đọc |
|---|---|---|---|
| Autoscaler phản ứng sau đỉnh | Scale-up mất khoảng 4 phút (Hotstar), 10 phút (Dynamo ở Tinder) | Buffer theo độ dốc, scale trước theo lịch | [[hotstar-2019-traffic-song-than]], [[tinder-2020-ultimate-load-test]] |
| Scale không được dù có tiền | Spot khan, API cloud bị rate limiting, ELB chưa pre-warm, quota chưa xin | AMI dựng sẵn, nhiều loại instance qua nhiều AZ, xin quota sớm | [[dream11-2021-scale-in-scale-out]], [[etsy-2021-chuan-bi-mua-le-2020]] |
| Client lặp vô hạn sau khi đưa dữ liệu động qua CDN | Response rỗng bị cache, client hỏi theo con trỏ | Kiểm riêng trường hợp rỗng; không tin đồng hồ client | [[meta-2009-live-feed-inauguration]] |
| Số trên màn hình nhảy cục | Log flush 30 giây một lần | Client tiến dần tới số thật | [[meta-2008-election-counter]] |
| Dark launch làm nghẽn hệ phụ | Log quá nhiều làm nghẽn khâu phân tích | Sửa trước đêm launch nhờ dark launch | [[meta-2009-hammering-usernames]] |
| Bảng database bị throttle lúc push | Vượt burst capacity | Scale trước, làm autoscaler nhanh hơn | [[tinder-2020-ultimate-load-test]] |
| Node cache chết, mất dữ liệu đọc chính | Cache được dùng như nguồn đọc chính | Replay log để dựng lại; database quyết định cuối | [[meta-2009-username-land-rush]] |
| Job nền nổ vài bậc so với dự kiến | Tính năng mới kéo theo việc hàng loạt | Queue có rate limit, tự điều nhịp theo service phía sau | [[meta-2023-ha-tang-threads]] |

## 7. Checklist theo mốc thời gian

*Của wiki: xếp các việc ở mục 3 theo thời điểm làm. Mỗi dòng ghi nguồn gốc ý tưởng.*

**Vài tháng trước**
- [ ] Vẽ hình dạng đỉnh từ sự kiện tương tự: khoảnh khắc nào, độ dốc bao nhiêu, các region cùng lúc hay lệch pha ([[meta-2026-world-cup-ky-luc-traffic]], [[dream11-2021-torque-performance-testing]]).
- [ ] Xin những capacity nằm ngoài tay mình: quota cloud, ISP, loại máy ở đúng region ([[etsy-2021-chuan-bi-mua-le-2020]], [[meta-2026-world-cup-ky-luc-traffic]]).
- [ ] Tìm hot path riêng của sự kiện (một key, một câu hỏi, một bảng) và sửa nó: nhân bản key, tier cache riêng, reshard trước ([[meta-2008-election-counter]], [[meta-2009-username-land-rush]], [[meta-2023-ha-tang-threads]]).

**Vài tuần trước**
- [ ] Dark launch code của đêm sự kiện trên traffic thật, kèm kill switch và rate chỉnh được ([[meta-2009-hammering-usernames]], [[tinder-2020-ultimate-load-test]]).
- [ ] Chạy game day hoặc scale day, tăng theo bậc; mục tiêu là lộ bottleneck cấu hình và kiểm công cụ scale ([[etsy-2021-chuan-bi-mua-le-2020]], [[riotgames-2020-load-test-valorant]]).
- [ ] Viết danh sách lever xếp theo mức hy sinh, mỗi lever đổi được trong khoảng một phút, và thử kéo từng cái ([[meta-2009-hammering-usernames]]).
- [ ] Đẩy việc nặng không chặn user sang queue có rate limit ([[meta-2023-ha-tang-threads]]).

**Ngày sự kiện**
- [ ] Scale lên theo bậc đã kiểm chứng trước giờ đỉnh, buffer ≥ độ dốc × thời gian scale-up ([[hotstar-2019-traffic-song-than]], [[dream11-2021-scale-in-scale-out]]).
- [ ] Chốt chính sách thay đổi (freeze, slush hay ship như thường) theo độ tin cậy thật của quy trình deploy ([[etsy-2021-chuan-bi-mua-le-2020]], [[meta-2026-world-cup-ky-luc-traffic]]).
- [ ] Nếu tự chọn được giờ thì chọn giờ thấp điểm; lập war room có đủ các đội ([[meta-2009-hammering-usernames]]).
- [ ] Cảnh báo sớm trước ngưỡng capacity, không phải khi đã chạm ([[meta-2026-world-cup-ky-luc-traffic]]).

**Sau sự kiện**
- [ ] Ghi lại cái đã vỡ và cái không cần dùng tới (lever chưa kéo, nuclear option) ([[meta-2009-hammering-usernames]], [[meta-2009-live-feed-inauguration]]).
- [ ] Biến cách làm thành runbook dùng lại, giữ phần capacity nâng cấp có ích lâu dài ([[meta-2026-world-cup-ky-luc-traffic]]).

## 8. Lộ trình đọc

Thứ tự gợi ý của wiki, mỗi chặng trả lời một câu hỏi:

1. **Một sự kiện nhỏ, làm trong một ngày.** [[meta-2008-election-counter]]. Ngắn, đủ thấy hot key và hành vi client.
2. **Hai mặt của một đêm launch.** [[meta-2009-hammering-usernames]] (góc SRE: dark launch, lever, war room) → [[meta-2009-username-land-rush]] (góc thiết kế: cache làm nguồn đọc chính) → [[meta-2009-live-feed-inauguration]] (CDN cho dữ liệu động và lỗi nó sinh ra).
3. **Khi autoscaler không kịp.** [[hotstar-2019-traffic-song-than]] → [[dream11-2021-scale-in-scale-out]]. Buffer, dự báo, scale theo lịch.
4. **Test trước ngày ra mắt.** [[tinder-2020-ultimate-load-test]] → [[riotgames-2020-load-test-valorant]] → [[dream11-2021-torque-performance-testing]]. Đọc cùng [[load-test-va-capacity]].
5. **Cloud, quota và con người.** [[etsy-2021-chuan-bi-mua-le-2020]]. Scale day và slush.
6. **Thiết kế cho đỉnh thay vì chuẩn bị cho từng đỉnh.** [[twitter-2013-tweets-per-second]] → [[meta-2023-ha-tang-threads]].
7. **Ghép tất cả lại.** [[meta-2026-world-cup-ky-luc-traffic]]. Đọc cuối, vì bài ngắn và dùng hầu hết các ý ở trên mà không giải thích lại.

Liên quan: đỉnh do chính hệ thống tạo ra (push notification, cron, retry) ở deep-dive [[tai-do-chinh-he-thong-tao-ra]]; Tinder là nguồn chung của hai trang.

## Câu hỏi mở

- Không nguồn nào kể một sự kiện có hẹn trước đi sai sau khi đã chuẩn bị; World Cup 2010 của Twitter chỉ được nhắc một câu. Wiki chỉ có các câu chuyện thành công do chính công ty kể.
- Freeze hay không freeze: Meta và Etsy đều nói không freeze là nhờ nhiều năm đầu tư, nhưng không ai đo freeze tốn gì hay không freeze rủi ro bao nhiêu.
- Hotstar cho rằng phần lớn mức giảm compute là nhờ làm service gọn chứ không phải auto-scaling; không nguồn nào tách được phần đóng góp của từng việc.
- Lever giảm tải trong hai bài 2009 không được kéo. Wiki chưa có nguồn kể một lever được kéo thật trong sự kiện có hẹn trước và user thấy gì.
- Dự báo từng region (Meta 2026) và dự báo bằng XGBoost (Dream11) chính xác tới đâu: các bài không nêu sai số.

## Liên hệ

- Concept: [[load-test-va-capacity]] · [[load-shedding-va-backpressure]] · [[deploy-va-release-an-toan]] · [[tu-dong-hoa-van-hanh]] · [[cache-va-invalidation]] · [[hot-partition-va-thundering-herd]] · [[chi-phi-ha-tang]]
- Công ty: [[meta]] · [[twitter]] · [[disney-hotstar]] · [[tinder]] · [[riot-games]] · [[dream11]] · [[etsy]]
- Lộ trình tổng: [[overview]] (thứ tự đọc 121)

## Nguồn và ghi công

Mọi nguồn là bài engineering blog công khai của các công ty; wiki chỉ dẫn lại ý chính bằng lời của mình. Đọc bài gốc để có đầy đủ ngữ cảnh.

| Năm | Công ty | Trang wiki | Bài gốc |
|---|---|---|---|
| 2008 | Facebook | [[meta-2008-election-counter]] | [How to Hack Out an Election Counter](https://engineering.fb.com/2008/11/19/web/how-to-hack-out-an-election-counter/) |
| 2009 | Facebook | [[meta-2009-live-feed-inauguration]] | [Scaling Facebook Live Feed for the Inauguration](https://engineering.fb.com/2009/04/07/video-engineering/scaling-facebook-live-feed-for-the-inauguration/) |
| 2009 | Facebook | [[meta-2009-hammering-usernames]] | [Hammering Usernames](https://engineering.fb.com/2009/07/01/web/hammering-usernames/) |
| 2009 | Facebook | [[meta-2009-username-land-rush]] | [Designing the Facebook username land rush](https://engineering.fb.com/2009/08/12/web/designing-the-facebook-username-land-rush/) |
| 2013 | Twitter | [[twitter-2013-tweets-per-second]] | [New Tweets per second record, and how!](https://blog.twitter.com/engineering/en_us/a/2013/new-tweets-per-second-record-and-how) |
| 2019 | Hotstar | [[hotstar-2019-traffic-song-than]] | [Scaling for Tsunami traffic](https://blog.hotstar.com/scaling-for-tsunami-traffic-2ec290c37504) |
| 2020 | Tinder | [[tinder-2020-ultimate-load-test]] | [The Ultimate Load Test](https://medium.com/tinder-engineering/the-ultimate-load-test-c32b37adc11b) |
| 2020 | Riot Games | [[riotgames-2020-load-test-valorant]] | [Scalability and Load Testing for VALORANT](https://technology.riotgames.com/news/scalability-and-load-testing-valorant) |
| 2021 | Dream11 | [[dream11-2021-scale-in-scale-out]] | [To Scale In Or Scale Out? Here's How We Scale at Dream11](https://blog.dream11engineering.com/to-scale-in-or-scale-out-heres-how-we-scale-at-dream11-f88ef5e71cbc) |
| 2021 | Dream11 | [[dream11-2021-torque-performance-testing]] | [Finding Order in Chaos: How We Automated Performance Testing with Torque](https://blog.dream11engineering.com/finding-order-in-chaos-how-we-automated-performance-testing-with-torque-6eb63706fcea) |
| 2021 | Etsy | [[etsy-2021-chuan-bi-mua-le-2020]] | [How Etsy Prepared for Historic Volumes of Holiday Traffic in 2020](https://codeascraft.com/2021/02/25/how-etsy-prepared-for-historic-volumes-of-holiday-traffic-in-2020/) |
| 2023 | Meta | [[meta-2023-ha-tang-threads]] | [How Meta built the infrastructure for Threads](https://engineering.fb.com/2023/12/19/core-infra/how-meta-built-the-infrastructure-for-threads/) |
| 2026 | Meta | [[meta-2026-world-cup-ky-luc-traffic]] | [2026 World Cup: record traffic, reliability at scale](https://engineering.fb.com/2026/10/15/production-engineering/2026-world-cup-record-traffic-reliability-at-scale/) |
