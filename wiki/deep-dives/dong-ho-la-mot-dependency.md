---
type: deep-dive
format: "Bài học xuyên nguồn + bảng precision theo năm + lộ trình đọc"
is_premium: true
written: 2026-12-16
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
concepts: [do-tin-cay-va-multi-region, giao-dich-phan-tan, bao-mat-ha-tang-va-secret, hot-partition-va-thundering-herd, cache-va-invalidation, kiem-thu-do-tin-cay]
sources: [meta-2009-live-feed-inauguration, jepsen-2013-cassandra-2-0, segment-2017-ksuid, meta-2017-zero-protocol, meta-2018-mobilelab, gitlab-2019-tyranny-of-the-clock, capitalone-2020-active-active-shared-nothing, meta-2020-ntp-time-service, meta-2022-ptp-future-computing, meta-2022-ptp-deployment, meta-2023-short-lived-certificates, meta-2024-simple-precision-time-protocol-sptp-meta, dropbox-2024-chrono-metadata-cache, go-2025-testing-synctest, meta-2026-nts-authenticated-time]
---
# Đồng hồ là một dependency: mười lăm nguồn về thời gian trong hệ phân tán (2009–2026)

> **Deep-dive (nội dung trả phí).** Đây là bài tổng hợp của wiki từ mười lăm trang source của Meta (Facebook), GitLab, Jepsen, Segment, Capital One, Dropbox và đội Go, không phải bản dịch hay tóm tắt một bài nào. Chi tiết từng nguồn lấy từ trang source tương ứng (mỗi trang có link bài gốc). Khung ba vai của đồng hồ, bảng precision, phép tính minh hoạ, bảng triệu chứng, checklist và lộ trình đọc là của wiki. Số liệu là theo công ty viết bài, kèm năm.

## Vì sao cần một trang riêng

Wiki đã có trang về thundering herd ([[hot-partition-va-thundering-herd]]), distributed transaction ([[giao-dich-phan-tan]]) và bảo mật hạ tầng ([[bao-mat-ha-tang-va-secret]]). Mỗi trang nhắc đồng hồ ở một chỗ nhỏ: job cron cùng chạy đầu phút, timestamp để xếp thứ tự ghi, hạn của certificate. Đọc xuyên mười lăm nguồn thì thấy cùng một thứ nằm dưới cả ba: **đồng hồ là một dependency như database hay DNS, nhưng thường không có owner, không có SLO và không có monitor**.

Trang này không dạy giao thức NTP hay PTP. Nó trả lời ba câu hỏi cho một team vài chục người: hệ thống của ta đang tin đồng hồ ở đâu, tin tới độ chính xác nào, và nếu đồng hồ sai thì cái gì hỏng đầu tiên.

## 1. Khung ba vai của đồng hồ

*Khung của wiki, rút từ mười lăm nguồn; không nguồn nào dùng thuật ngữ này.*

1. **Đồng hồ là thước xếp thứ tự**: timestamp quyết định ghi nào thắng, đọc nào thấy ghi nào. Sai số đồng hồ thành sai thứ tự.
2. **Đồng hồ là thước hạn dùng**: certificate, token, replay window, 0-RTT. Sai số đồng hồ thành quyết định bảo mật.
3. **Đồng hồ là nguồn đồng bộ của con người và của test**: lịch tròn của người dùng khiến tải dồn vào cùng một giây; đồng hồ thật khiến test chậm và flaky. Đồng hồ ở đây không sai, chính việc nó chạy đúng mới gây vấn đề.

| Vai | Nguồn | Điều đồng hồ làm |
|---|---|---|
| Thứ tự | [[jepsen-2013-cassandra-2-0]], [[capitalone-2020-active-active-shared-nothing]], [[meta-2020-ntp-time-service]], [[meta-2022-ptp-deployment]], [[dropbox-2024-chrono-metadata-cache]], [[segment-2017-ksuid]] | quyết định ghi nào thắng, replica nào đã đủ mới để đọc, ID nào đứng trước |
| Hạn dùng | [[meta-2023-short-lived-certificates]], [[meta-2026-nts-authenticated-time]], [[meta-2017-zero-protocol]] | quyết định certificate còn hạn không, 0-RTT data còn tươi không |
| Con người và test | [[gitlab-2019-tyranny-of-the-clock]], [[meta-2009-live-feed-inauguration]], [[meta-2018-mobilelab]], [[go-2025-testing-synctest]] | dồn tải vào đầu phút, client có đồng hồ không tin được, test lệ thuộc giờ thật |

## 2. Vai thứ nhất: thước xếp thứ tự

### 2.1. Hai kiểu lệ thuộc: tin timestamp và tin đồng hồ

Jepsen (2013) cho thấy Cassandra 2.0.0 theo mô hình Dynamo nhưng bỏ vector clock để dùng last-write-wins, một round-trip mỗi ghi thay vì hai. Kết quả: sửa một cell không an toàn, dù sync đồng hồ hoàn hảo, QUORUM và khoá ngoài như tài liệu gợi ý, 285 trong 1.009 ghi được ack bị mất (28%). Chi tiết nhỏ hơn mà đáng đọc: đâu đó trong stack timestamp chỉ có độ phân giải mili giây, nên hai ghi trùng timestamp được giải bằng thứ tự từ điển của từng cell và một dòng có thể ghép cell từ hai ghi khác nhau, khoảng 1/200 dòng hỏng ([[jepsen-2013-cassandra-2-0]]).

Capital One (2020) liệt kê cách giải xung đột cho active-active từ đơn giản tới phức tạp: ai đến sau thắng, theo timestamp (cần đồng hồ sync), theo trọng số vùng, theo trọng số ứng dụng. Theo tác giả, mọi cách đều là vứt bỏ một thay đổi nên không cách nào trong suốt với nghiệp vụ ([[capitalone-2020-active-active-shared-nothing]]).

*Nhận định của wiki:* hai nguồn cùng nói rằng **đồng hồ tốt không cứu được thiết kế dựa trên "timestamp lớn hơn thắng"**. Đồng hồ chỉ quyết định mức độ vô lý của kết quả, không quyết định có vô lý hay không.

### 2.2. Hai cách thoát: bỏ đồng hồ khỏi đường an toàn, hoặc đo sai số rồi chờ nó

**Cách một: đưa đồng hồ ra khỏi phần an toàn.** KSUID của Segment (2017) có 32 bit timestamp độ phân giải 1 giây cộng 128 bit ngẫu nhiên, không dùng host ID và không dựa vào đồng hồ để đảm bảo duy nhất; timestamp chỉ phục vụ sắp xếp theo thời gian ([[segment-2017-ksuid]]). Theo bài, Flake (2012) vẫn phụ thuộc đồng hồ tiến lên, còn Cassandra TimeUUID có vấn đề khi clock skew. Dropbox (2024) làm tương tự cho cache: Chrono giữ timestamp lần thử ghi gần nhất của mỗi key, ghi Panda với `maxPermittedCommitTimestamp` bằng đúng giá trị đã đăng ký. Theo bài, tính an toàn không phụ thuộc đồng hồ; chỉ liveness cần đồng hồ đồng bộ lỏng ([[dropbox-2024-chrono-metadata-cache]]).

**Cách hai: biết sai số rồi chờ hết sai số.** Meta triển khai PTP (2022) và đưa API `fbclock`: không trả `time.Now()` mà trả khoảng `earliest`–`latest`; ứng dụng chờ hết khoảng đó để bảo đảm thứ tự transaction. Động lực theo bài: nếu mọi node có timestamp chính xác, replica chỉ cần chờ tới khi bắt kịp read timestamp cộng Window of Uncertainty (WOU), thay vì đọc nhiều replica rồi chờ quorum ([[meta-2022-ptp-deployment]]). Cách này chỉ có ý nghĩa khi WOU hẹp, nên toàn bộ phần còn lại của Meta là cuộc đua giảm sai số (mục 3).

Hai cách khác nhau ở chỗ ai trả giá: cách một trả bằng thiết kế dữ liệu (ID lớn hơn, thêm một service nhỏ), cách hai trả bằng phần cứng và nhiều năm vận hành. Bài của Meta nói rõ cái giá thứ hai: hành trình mất nhiều năm, làm lại từ antenna tới API client ([[meta-2022-ptp-deployment]]).

## 3. Cuộc đua giảm sai số của Meta, 2020 tới 2026

*Bảng của wiki, ghép số liệu từ năm trang source của Meta; mỗi hàng đo trong điều kiện riêng của bài đó nên không so sánh trực tiếp từng con số.*

| Năm | Bước | Con số theo bài | Cơ chế chính | Nguồn |
|---|---|---|---|---|
| 2020 | ntpd sang chrony | ntpd lệch từ −10 ms tới 3 ms; chrony trong ±200 µs; chrony cộng hardware timestamp phần lớn trong ±100 µs | bỏ ntpd, bật hardware timestamp trên NIC, đo bằng 1PPS thay vì tin offset daemon báo | [[meta-2020-ntp-time-service]] |
| 2022 | PTP | WOU khoảng 436 ns ở độ tin cậy 99,9999% (cộng variance dọc cây đồng hồ: GNSS 12 ns, atomic clock 43 ns, ts2phc 52 ns, ptp4l 61 ns, khoảng 92 ns trước khi nhân 4,745) | Time Appliance (GNSS + atomic clock), transparent clock trên switch, bỏ boundary clock | [[meta-2022-ptp-deployment]], [[meta-2022-ptp-future-computing]] |
| 2024 | SPTP | không giảm độ chính xác so với PTP trên một client; một appliance phục vụ cả network thì CPU, memory, network cải thiện hơn 40%, 70%, 50% | bỏ subscription và state, client tự hỏi nhiều server | [[meta-2024-simple-precision-time-protocol-sptp-meta]] |
| 2026 | NTS | không phải bài về precision: thêm xác thực cho NTP | TLS 1.3 key exchange một lần, cookie không cần state | [[meta-2026-nts-authenticated-time]] |

Bốn điều bảng này cho thấy, đều lấy từ bài:

1. **Con số daemon tự báo không đáng tin.** Ntpd báo lệch 0,185 ms thì thực tế có thể ±2 ms, vì nó giả định network path đối xứng, OS gửi packet ngay khi gọi `send()`, và nhiệt độ lẫn điện áp oscillator không đổi ([[meta-2020-ntp-time-service]]). Meta phải đo bằng thiết bị riêng (1PPS, thiết bị có GNSS và atomic clock).
2. **Sai số nằm ở latency không ổn định và không đối xứng, không ở giao thức.** Bài tổng quan PTP nói sync qua network chỉ đo được offset khi latency ổn định và đối xứng hai chiều ([[meta-2022-ptp-future-computing]]). Bài kỹ thuật cho ví dụ: bỏ transparent clock trên một switch thì offset nhảy từ khoảng ±100 ns lên −400 µs mà không có cách đơn giản để phát hiện ([[meta-2022-ptp-deployment]]).
3. **Giá trị của một nguồn tốt phụ thuộc vào việc bạn có kiểm được nó không.** PTP không chọn theo quorum như NTP, nên Meta thêm linearizability check: fbclock hỏi song song các time server khác, nếu đa số lệch nhiều thì server đang theo mới là thứ sai ([[meta-2022-ptp-deployment]]). SPTP đẩy ý này thành thiết kế: client hỏi nhiều server cùng lúc, loại clock lệch bằng tiêu chí Chauvenet trên 400 mẫu gần nhất ([[meta-2024-simple-precision-time-protocol-sptp-meta]]).
4. **Giao thức đơn giản hơn thắng ở quy mô lớn.** Theo bài, luồng PTPv2 unicast dùng khoảng 11 loại message và buộc cả hai phía giữ state; client crash để lại "abandoned sync" kéo dài tới khi subscription hết hạn, có thể hàng giờ ([[meta-2024-simple-precision-time-protocol-sptp-meta]]).

## 4. Vai thứ hai: thước hạn dùng và biên bảo mật

Ba nguồn cho thấy đồng hồ lệch thành sự kiện bảo mật hoặc vận hành:

- **Certificate.** Theo bài NTS (2026), NTP không xác thực: client gửi 48 byte, nhận 48 byte và tin luôn. MITM chỉ cần trả lời trước server thật; lùi đồng hồ làm certificate hết hạn hợp lệ lại, đẩy qua năm 2036 (field 32 bit của NTP quay vòng) có thể làm thiết bị không mở được TLS để nhận bản vá. Cùng bài: theo ballot SC-081v3 của CA/Browser Forum, hạn certificate TLS công khai giảm còn 200 ngày từ 3/2026, 100 ngày từ 3/2027 và 47 ngày từ 3/2029, nên renew gần như hằng tháng và tự động; host lệch giờ sẽ renew sai mà không ai thấy ([[meta-2026-nts-authenticated-time]]).
- **Certificate sống ngắn.** Meta (2023) rotate certificate hằng ngày: tải rotation tăng khoảng 10 lần, pipeline gần như không được phép lỗi. Về đồng hồ, bài ghi clock skew được coi là ổn nhờ cấp certificate sớm 10 ngày ([[meta-2023-short-lived-certificates]]). Cấp sớm là cách đổi một khoảng đệm lấy sự không cần biết skew chính xác.
- **0-RTT.** Trong Zero protocol (2017), client gửi thời điểm bắt đầu connection và data quá hạn bị từ chối. Hạ ngưỡng thì client có clock skew lớn bị từ chối nhầm; server gửi giá trị chỉnh clock skew sau mỗi lần connect thành công, và vì độ dao động skew không lớn nên giữ được ngưỡng chặt ([[meta-2017-zero-protocol]]). Đây là ví dụ của việc **đo skew của từng client thay vì tin đồng hồ của nó**; năm 2009 đội live feed đã nói gọn hơn: "không tin được đồng hồ client" ([[meta-2009-live-feed-inauguration]]).

*Nhận định của wiki:* ba nguồn dùng ba chiến thuật khác nhau cho cùng một rủi ro: tăng độ tin của nguồn giờ (NTS), che bằng khoảng đệm (cấp sớm 10 ngày), và bù skew theo từng client (Zero). Chiến thuật nào cũng đòi biết skew tối đa bạn chấp nhận; nếu chưa ai ghi con số đó thì chưa chọn được chiến thuật.

## 5. Vai thứ ba: đồng hồ chạy đúng nên mới gây hại

**Lịch tròn của con người.** Trong incident SSH của GitLab (2019), lỗi `ssh_exchange_identification: connection closed by remote host` dồn vào 10 giây đầu mỗi phút, cao nhất khoảng giây 5–6, đỉnh trung bình gấp 3 lần nền. Tác giả gọi đó là "the tyranny of the clock": cron và scheduler của người dùng khắp internet chạy đúng đầu phút hoặc đầu giờ, và NTP làm chúng đồng bộ hoàn hảo. Nguyên nhân là `MaxStartups` của sshd (số kết nối đang ở giai đoạn chưa xác thực). Ở đỉnh, khoảng 1,5% kết nối SSH bị rớt. Bản sửa gồm tăng `MaxStartups`, rate limit phiên mới ở HAProxy (kết nối vượt ngưỡng chờ trên socket, không bị từ chối), và đổi `balance source` sang `leastconn`, sau đó lỗi về 0. Lời khuyên cho người dùng dịch vụ tập trung: thêm sleep ngẫu nhiên khoảng 30 giây hoặc chọn phút ngẫu nhiên trong giờ ([[gitlab-2019-tyranny-of-the-clock]]).

Đọc cùng [[meta-2020-ntp-time-service]]: một fleet sync tốt hơn thì các job trên fleet đó cũng đồng pha hơn. Hai bài không nối với nhau, nhưng đó là hệ quả logic mà wiki muốn nêu: **độ chính xác đồng hồ tăng thì đỉnh tải do lịch tròn không giảm, nếu không ai thêm jitter**.

**Đồng hồ trong test.** Go (2025) viết `testing/synctest` vì test dùng thời gian thật thì chậm và flaky, còn đồng hồ giả buộc code nhận clock tuỳ chọn. Trong bubble, package `time` chạy trên đồng hồ giả: thời gian chỉ tiến khi mọi goroutine đều bị chặn bền; nếu không còn mốc nào thì bubble deadlock và `Run` panic. Mục tiêu theo bài: test code đồng thời đơn giản, nhanh và tin cậy mà không bắt code production thiết kế quanh clock giả ([[go-2025-testing-synctest]]). MobileLab của Meta (2018) làm ngược lại ở tầng thiết bị: đặt lại đồng hồ thiết bị vì code TTL của cache đổi nhánh theo thời gian, thành một trong các nguồn nhiễu phải loại để bắt được regression nhỏ tới 1% ([[meta-2018-mobilelab]]).

## 6. Năm nhận xét xuyên nguồn

*Nhận định của wiki.*

**6.1. Hỏi "nếu đồng hồ lệch X thì sao" hiếm khi có câu trả lời ghi sẵn.** Meta (2023) có một con số hiếm: cấp certificate sớm 10 ngày, và họ quan sát không thấy tăng lỗi handshake khi deploy ([[meta-2023-short-lived-certificates]]). Các nguồn còn lại thường nêu sai số đo được, không nêu sai số hệ thống chịu được.

**6.2. Thứ đo được mới có thể giảm.** Meta không tin offset do ntpd báo, dựng oscilloscope rồi thiết bị lab để đo; chính các phép đo đó cho thấy chrony tốt hơn ntpd và hardware timestamp tốt hơn nữa ([[meta-2020-ntp-time-service]]). Với PTP, họ đo từng appliance bằng thiết bị Calnex Sentinel độc lập, tool ptpcheck và counter trong fbclock ([[meta-2022-ptp-deployment]]).

**6.3. Một nguồn duy nhất là single point of failure, và tệ hơn khi nó sai mà vẫn đồng bộ hoàn hảo.** NTS dùng `pool` thay `server` với lý do chính xác này ([[meta-2026-nts-authenticated-time]]); PTP cần linearizability check ([[meta-2022-ptp-deployment]]); SPTP cho client đối chiếu nhiều nguồn ([[meta-2024-simple-precision-time-protocol-sptp-meta]]). Ba bài, ba năm, cùng kết luận.

**6.4. Bỏ state để bỏ cả một lớp lỗi.** SPTP bỏ subscription nên không còn abandoned sync và không còn giới hạn số subscriber ([[meta-2024-simple-precision-time-protocol-sptp-meta]]). Cookie NTS không cần state: mỗi server tự tính khoá niêm phong bằng HKDF-SHA256 từ master secret chung và số ngày tính từ Unix epoch (chu kỳ 24 giờ), chấp nhận hai ngày trước và một ngày sau; không key ring, không replicate, không session table ([[meta-2026-nts-authenticated-time]]). Chrono chỉ giữ một thứ nhỏ (timestamp lần thử ghi gần nhất) để cache và database scale độc lập ([[dropbox-2024-chrono-metadata-cache]]). Điểm chung: chuyển thứ cần phối hợp thành thứ có thể tính lại từ đồng hồ.

**6.5. Đồng hồ vẫn có thể lùi.** Bài NTS ghi rõ NTS không chống delay attack (lệch tới một nửa latency thêm vào), không giải bootstrapping vì TLS cần giờ gần đúng, và wall clock vẫn có thể lùi; khuyến nghị đo khoảng thời gian bằng monotonic clock ([[meta-2026-nts-authenticated-time]]). Meta xử lý leap second bằng smearing theo đường sin trong khoảng 18 giờ, chạy cùng lúc trên rất nhiều server stratum 2 và dùng cùng thuật toán để các bước chỉnh gần như giống nhau; NTP client so các nguồn với nhau nên nguồn lệch bị coi là hỏng ([[meta-2020-ntp-time-service]]).

## 7. Phép tính minh hoạ

*Minh hoạ của wiki; các con số giả định không lấy từ bài nào, trừ khi có dẫn nguồn.*

**Commit-wait theo độ rộng khoảng.** Giả sử một hệ thống chờ hết khoảng không chắc chắn của đồng hồ trước khi coi một ghi là đã xếp thứ tự, tức chờ khoảng hai lần WOU. Với WOU 2 ms, con số mà bài NTP nêu như sai số thật có thể có khi daemon báo 0,185 ms ([[meta-2020-ntp-time-service]]), mỗi ghi chờ khoảng 4 ms. Với WOU khoảng 436 ns của PTP ([[meta-2022-ptp-deployment]]), mỗi ghi chờ khoảng 0,9 µs, nhỏ hơn khoảng 4.600 lần. Đây không phải số đo của Meta; nó chỉ cho thấy vì sao cách hai ở mục 2.2 chỉ khả thi sau khi sai số xuống cấp nanosecond: với NTP, chờ hết khoảng thành chi phí không chịu nổi mỗi ghi.

**Đỉnh đầu phút và bài toán xác thực.** GitLab (2019) có khoảng 300 kết nối SSH mỗi giây trung bình, và đỉnh đầu phút gấp 3 lần nền ([[gitlab-2019-tyranny-of-the-clock]]). Nếu nền đứng ở 300/giây thì đỉnh ở khoảng 900/giây. Với thời gian xác thực một phiên T khoảng 3 giây (khoảng 2,7–3,4 giây theo suy ngược của bài), số kết nối đang chờ xác thực cùng lúc xấp xỉ 900 × 3 = 2.700 trên toàn fleet. Phép chia này là của wiki và bỏ qua việc chia theo backend; nó chỉ nhắc rằng đại lượng quyết định là tốc độ đến nhân với T, và bài cũng ghi chính T ước sai làm cả phép tính sai.

**Khoảng đệm certificate.** Meta cấp certificate sớm 10 ngày ([[meta-2023-short-lived-certificates]]). Nếu NTP không xác thực bị MITM và đồng hồ bị lùi (bài NTS nêu kịch bản này: certificate hết hạn hợp lệ lại, [[meta-2026-nts-authenticated-time]]), khoảng đệm 10 ngày không bảo vệ gì, vì nó chỉ che skew vô tình chứ không che đồng hồ bị cố ý chỉnh. Hai bài giải hai loại rủi ro khác nhau.

## 8. Bảng triệu chứng: dấu hiệu bạn đang tin đồng hồ quá mức

| Dấu hiệu | Giả định nghi vấn | Ví dụ |
|---|---|---|
| Quy tắc giải xung đột là "timestamp lớn hơn thắng" | đồng hồ các node đủ gần nhau và đủ mịn | [[jepsen-2013-cassandra-2-0]], [[capitalone-2020-active-active-shared-nothing]] |
| Lỗi dồn vào giây đầu phút, đầu giờ, mỗi 15 hoặc 30 phút | khách và job nội bộ đồng pha | [[gitlab-2019-tyranny-of-the-clock]] |
| Kiểm tra hạn certificate hoặc token dùng giờ của host | host có giờ đúng và chưa bị ai chỉnh | [[meta-2026-nts-authenticated-time]] |
| Server tin timestamp client gửi lên | client có đồng hồ đáng tin | [[meta-2017-zero-protocol]], [[meta-2009-live-feed-inauguration]] |
| Offset đo bằng chính daemon sync | network path đối xứng, gửi tức thì | [[meta-2020-ntp-time-service]] |
| Fleet theo một nguồn thời gian duy nhất | nguồn đó không bao giờ sai | [[meta-2022-ptp-deployment]] |
| Test dùng `sleep` hoặc giờ thật | thời gian thật là chấp nhận được trong test | [[go-2025-testing-synctest]] |
| Benchmark giữa hai bản build khác nhau vì cache TTL | đồng hồ thiết bị giống nhau giữa các lần chạy | [[meta-2018-mobilelab]] |

## 9. Checklist cho team của bạn

*Của wiki, rút từ các nguồn trên; thứ tự là thứ tự nên làm.*

1. **Viết ra mọi chỗ hệ thống dùng wall clock để quyết định** (thứ tự ghi, hạn, TTL, dedupe window) và con số skew tối đa mỗi chỗ chịu được. Meta có một con số như vậy cho certificate: 10 ngày ([[meta-2023-short-lived-certificates]]).
2. **Nếu thứ tự ghi dựa vào timestamp, đọc lại thiết kế trước khi đầu tư vào sync**: đồng hồ tốt vẫn mất 28% ghi trong thử nghiệm Cassandra 2.0.0 ([[jepsen-2013-cassandra-2-0]]). Cân nhắc kiểu Chrono, tách phần an toàn khỏi đồng hồ ([[dropbox-2024-chrono-metadata-cache]]).
3. **Đo skew bằng nguồn độc lập, không bằng chính daemon sync** ([[meta-2020-ntp-time-service]]). Cho team nhỏ, tối thiểu là so giờ giữa nhiều host với nhiều nguồn và cảnh báo khi chênh.
4. **Dùng nhiều nguồn giờ** (`pool` thay `server`) và tin tưởng chỉ khi đa số đồng ý ([[meta-2026-nts-authenticated-time]], [[meta-2024-simple-precision-time-protocol-sptp-meta]]).
5. **Coi nguồn giờ là một phần của security boundary** khi hạn certificate và token ngắn; hạn càng ngắn thì lệch giờ càng thành lỗi vận hành hằng tháng ([[meta-2026-nts-authenticated-time]]).
6. **Đo khoảng thời gian bằng monotonic clock** và đừng đặt logic hạn trên wall clock chưa xác thực ([[meta-2026-nts-authenticated-time]]).
7. **Đo skew của client thay vì tin đồng hồ của nó**, nếu server dựa vào timestamp client ([[meta-2017-zero-protocol]]).
8. **Thêm jitter cho job định kỳ của chính bạn**, và rate limit phiên mới ở proxy theo kiểu chờ trên socket thay vì từ chối, khi bạn là dịch vụ tập trung ([[gitlab-2019-tyranny-of-the-clock]]).
9. **Cố định hoặc giả đồng hồ trong test và benchmark** để loại nhiễu theo giờ ([[go-2025-testing-synctest]], [[meta-2018-mobilelab]]).
10. **Khi triển khai smearing leap second, chạy cùng thuật toán trên mọi server cùng tầng** ([[meta-2020-ntp-time-service]]).

Cái giá cần tính trước (theo các bài): chrony cộng cách đo bằng 1PPS cần cáp đồng trục, NIC và server riêng nên chỉ dùng để kiểm chứng, và bài không nêu cái giá vận hành của việc chuyển cả fleet sang chrony ([[meta-2020-ntp-time-service]]); PTP cần phần cứng đặc biệt, bỏ transparent clock trên một switch làm offset nhảy vọt mà khó phát hiện, và NIC multi-host chia một đồng hồ cho nhiều host vẫn là trường hợp khó ([[meta-2022-ptp-deployment]]); SPTP mất signaling message nên chưa hợp hệ cần subscription và authentication ([[meta-2024-simple-precision-time-protocol-sptp-meta]]); NTS không chống delay attack và client gốc của Android (SNTP) và Apple chưa có NTS ([[meta-2026-nts-authenticated-time]]); KSUID chấp nhận ID 160 bit và thời gian chỉ chính xác tới giây ([[segment-2017-ksuid]]); certificate sống ngắn tăng tải rotation khoảng 10 lần ([[meta-2023-short-lived-certificates]]).

## 10. Lộ trình đọc

Đọc theo thứ tự, mỗi bước trả lời một câu hỏi:

1. [[jepsen-2013-cassandra-2-0]]: vì sao "timestamp lớn hơn thắng" không an toàn kể cả khi đồng hồ tốt.
2. [[segment-2017-ksuid]] → [[dropbox-2024-chrono-metadata-cache]]: hai cách đưa đồng hồ ra khỏi đường an toàn, một ở ID và một ở cache.
3. [[meta-2020-ntp-time-service]]: vì sao con số offset của daemon không đáng tin và Meta đo thế nào.
4. [[meta-2022-ptp-future-computing]] → [[meta-2022-ptp-deployment]]: bài tổng quan trước, bài kỹ thuật sau; đọc phần WOU và phần giám sát.
5. [[meta-2024-simple-precision-time-protocol-sptp-meta]]: khi giao thức nhiều state thành gánh nặng.
6. [[meta-2026-nts-authenticated-time]] → [[meta-2023-short-lived-certificates]]: đồng hồ như biên bảo mật, và cách đệm bằng cấp certificate sớm.
7. [[meta-2017-zero-protocol]] và [[meta-2009-live-feed-inauguration]]: client có đồng hồ không tin được.
8. [[gitlab-2019-tyranny-of-the-clock]]: vai thứ ba, đồng hồ chạy đúng mà vẫn gây incident.
9. [[go-2025-testing-synctest]] và [[meta-2018-mobilelab]]: loại đồng hồ khỏi test và benchmark.
10. [[capitalone-2020-active-active-shared-nothing]]: đọc cuối để thấy vì sao giải xung đột luôn là vứt bỏ một thay đổi.

## Câu hỏi mở

- Phần lớn nguồn về precision là của Meta; wiki chưa có nguồn từ công ty khác kể chi tiết triển khai PTP hoặc đồng hồ kiểu TrueTime, nên chưa biết các con số ở mục 3 có đại diện cho nơi không tự làm phần cứng hay không.
- Các bài không nêu sai số đồng hồ mà hệ thống chịu được, trừ certificate sống ngắn của Meta; chưa có nguồn nào kể cách một team tìm ra con số đó.
- Bài GitLab (2019) và bài NTP của Meta (2020) không nối nhau; chưa có nguồn đo xem fleet sync tốt hơn có làm đỉnh đầu phút nhọn hơn không. Mục 5 là suy luận của wiki.
- Chưa có nguồn nào trong wiki đo chi phí của chờ hết khoảng không chắc chắn bằng số thật trên workload thật; phép tính ở mục 7 chỉ là minh hoạ.

## Liên hệ

- Concept: [[do-tin-cay-va-multi-region]] · [[giao-dich-phan-tan]] · [[bao-mat-ha-tang-va-secret]] · [[hot-partition-va-thundering-herd]] · [[cache-va-invalidation]] · [[kiem-thu-do-tin-cay]]
- Đọc cùng: [[tai-do-chinh-he-thong-tao-ra]] (đỉnh tải do lịch tròn là một dạng khuếch đại) · [[loi-nam-im-bi-che]] (giả định về đồng hồ cũng là một lớp che) · Lộ trình tổng: [[overview]]

## Nguồn và ghi công

Mười lăm nguồn là bài trên blog engineering của các công ty hoặc bài của Jepsen. Wiki chỉ dẫn lại ý chính bằng lời của mình. Đọc bài gốc để có đầy đủ ngữ cảnh.

| Năm | Công ty | Trang wiki | Bài gốc |
|---|---|---|---|
| 2009 | Facebook | [[meta-2009-live-feed-inauguration]] | [Scaling Facebook Live Feed for the Inauguration](https://engineering.fb.com/2009/04/07/video-engineering/scaling-facebook-live-feed-for-the-inauguration/) |
| 2013 | Jepsen | [[jepsen-2013-cassandra-2-0]] | [Call me maybe: Cassandra](https://aphyr.com/posts/294-call-me-maybe-cassandra) |
| 2017 | Segment | [[segment-2017-ksuid]] | [A Brief History of the UUID](https://segment.com/blog/a-brief-history-of-the-uuid) |
| 2017 | Facebook | [[meta-2017-zero-protocol]] | [Building Zero protocol for fast, secure mobile connections](https://engineering.fb.com/2017/01/27/android/building-zero-protocol-for-fast-secure-mobile-connections/) |
| 2018 | Facebook | [[meta-2018-mobilelab]] | [MobileLab](https://engineering.fb.com/2018/10/19/android/mobilelab/) |
| 2019 | GitLab | [[gitlab-2019-tyranny-of-the-clock]] | [6 Lessons we learned when debugging a scaling problem on GitLab.com](https://about.gitlab.com/blog/tyranny-of-the-clock/) |
| 2020 | Capital One | [[capitalone-2020-active-active-shared-nothing]] | [Active-Active Shared-Nothing Database Architecture](https://medium.com/capital-one-tech/active-active-shared-nothing-database-architecture-304957ffb89) |
| 2020 | Facebook | [[meta-2020-ntp-time-service]] | [Building a more accurate time service at Facebook scale](https://engineering.fb.com/2020/03/18/production-engineering/ntp-service/) |
| 2022 | Meta | [[meta-2022-ptp-future-computing]] | [PTP: Timing accuracy and precision for the future of computing](https://engineering.fb.com/2022/11/21/production-engineering/future-computing-ptp/) |
| 2022 | Meta | [[meta-2022-ptp-deployment]] | [How Precision Time Protocol is being deployed at Meta](https://engineering.fb.com/2022/11/21/production-engineering/precision-time-protocol-at-meta/) |
| 2023 | Meta | [[meta-2023-short-lived-certificates]] | [Using short-lived certificates to protect TLS secrets](https://engineering.fb.com/2023/08/07/security/short-lived-certificates-protect-tls-secrets/) |
| 2024 | Meta | [[meta-2024-simple-precision-time-protocol-sptp-meta]] | [Simple Precision Time Protocol at Meta](https://engineering.fb.com/2024/02/07/production-engineering/simple-precision-time-protocol-sptp-meta/) |
| 2024 | Dropbox | [[dropbox-2024-chrono-metadata-cache]] | [Meet Chrono, our scalable, consistent, metadata caching solution](https://dropbox.tech/infrastructure/meet-chrono-our-scalable-consistent-metadata-caching-solution) |
| 2025 | Go | [[go-2025-testing-synctest]] | [Testing concurrent code with testing/synctest](https://go.dev/blog/synctest) |
| 2026 | Meta | [[meta-2026-nts-authenticated-time]] | [NTS: Authenticated Time at Meta](https://engineering.fb.com/2026/10/06/production-engineering/nts-authenticated-time-at-meta/) |
