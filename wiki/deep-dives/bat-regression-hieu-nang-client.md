---
type: deep-dive
format: "Bài học xuyên nguồn + lộ trình đọc"
is_premium: true
written: 2026-12-02
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
concepts: [observability-va-monitoring, kien-truc-frontend, ci-va-build-quy-mo-lon, kiem-thu-do-tin-cay, deploy-va-release-an-toan, su-co-va-postmortem]
sources: [meta-2012-timed-mobile-releases, meta-2013-faster-messenger, meta-2014-ios-file-corruption, meta-2014-news-feed-ios-faster, meta-2015-augmented-traffic-control, meta-2015-android-device-network-classes, meta-2015-ct-scan-mobile-performance, meta-2015-ios-scroll-performance, meta-2015-ios-fooms, meta-2015-android-performance-instrumentation, meta-2015-ios-start-time, meta-2016-react-native-performance, meta-2016-ios-memory-leak-detection, meta-2016-mobile-device-lab, meta-2016-browserlab, pinterest-2021-su-co-oom-ios]
---
# Bắt regression hiệu năng trước khi user thấy: Facebook dựng hệ đo cho app và web (2012–2016)

> **Deep-dive (nội dung trả phí).** Đây là bài tổng hợp của wiki từ 16 trang source (15 bài của Facebook ở đợt 70–74, một incident của Pinterest), không phải bản dịch hay tóm tắt một bài nào. Chi tiết từng hệ thống lấy từ trang source tương ứng (mỗi trang có link bài gốc). Bốn câu hỏi, bảng khử nhiễu, phép tính minh hoạ, bảng triệu chứng, checklist và lộ trình đọc là của wiki. Số liệu là theo công ty viết bài, kèm năm. Các bài Facebook đều trước 28/10/2021 nên trang này gọi công ty là "Facebook" (trang công ty vẫn là [[meta]]).

## Vì sao cần một trang riêng

Đợt 70–74 đưa vào wiki khoảng mười lăm bài Facebook 2012–2016 về hiệu năng client: start time, scroll, memory, OOM, network chậm, web load time. Đọc lẻ thì mỗi bài là một tool (CT-Scan, BrowserLab, ATC, FBRetainCycleDetector). Đọc liền thì thấy chúng trả lời cùng một bài toán: **codebase nhận hàng nghìn thay đổi mỗi tuần, mỗi thay đổi có thể làm chậm vài ms, và không ai biết cho tới khi user than**. Trang này gom các nguồn theo bài toán đó, để một team mobile hay frontend cỡ vài chục người vẫn lấy được cách làm: đo cái gì, đo ở đâu, khử nhiễu thế nào, và chỉ ra commit nào.

Trang không lặp lại phần kiến trúc client (đã có ở [[kien-truc-frontend]]) và không bàn observability phía server ([[observability-va-monitoring]]). Trọng tâm là **vòng phát hiện regression**.

## 1. Vì sao regression ở client khó bắt hơn ở server

*Tổng hợp của wiki từ các nguồn.* Bốn tính chất làm client khác server:

1. **Regression nhỏ cộng dồn.** Mỗi platform mobile của Facebook nhận hàng nghìn thay đổi mỗi tuần (2015), một thay đổi vô hại cũng có thể làm chậm một tương tác hay tốn thêm data, memory, pin ([[meta-2015-ct-scan-mobile-performance]]). facebook.com có hàng nghìn commit mỗi ngày (2016), nên regression nhỏ dồn lại rất nhanh ([[meta-2016-browserlab]]). News Feed trên iOS chậm dần qua mỗi bản sau khi chuyển sang native ([[meta-2014-news-feed-ios-faster]]).
2. **Không rollback nhanh được.** App phải qua store, nên không rollout dần rồi sửa như web; Facebook chuyển sang release theo lịch 4–8 tuần và chỉ nhận fix có mục tiêu sau khi cắt branch ([[meta-2012-timed-mobile-releases]]). Regression đã lên store thì nằm trên máy user ít nhất tới bản sau.
3. **Release thưa làm số liệu production khó dùng để tìm commit.** Với release hằng tháng, một crash Core Data chỉ khoanh được vào vài nghìn commit, và A/B test làm không rõ lỗi do code hay do cấu hình ([[meta-2014-ios-file-corruption]]).
4. **Thiết bị và network đa dạng tới mức trung bình không còn nghĩa.** Hơn 10.000 model Android; cùng HSPA mà tốc độ chênh tới 5 lần giữa các nước ([[meta-2015-android-device-network-classes]]). Tính năng được build trên Wi-Fi văn phòng Bắc Mỹ, còn phần lớn user vào qua network chậm ([[meta-2015-augmented-traffic-control]]).

Thêm một điểm mù: có kiểu lỗi **không phát tín hiệu nào**. iOS không bảo đảm gửi memory warning trước khi kill app, nên OOM không hiện trong crash report; crash rate giảm mà review trên App Store vẫn kêu app tự tắt ([[meta-2015-ios-fooms]]).

*Nhận định của wiki.* Gộp lại: ở server, một regression thường được bắt sau deploy bằng metric production rồi rollback. Ở client, vòng đó dài cả tháng và nhiễu, nên Facebook dời phần lớn việc phát hiện **về trước khi release**, vào lab. CT-Scan nói thẳng lựa chọn này: đặt cược vào lab, production chỉ lấy mẫu bổ sung ([[meta-2015-ct-scan-mobile-performance]]).

## 2. Bốn câu hỏi của một hệ bắt regression

*Khung của wiki.* Mỗi tool trong các nguồn là một cách trả lời bốn câu hỏi. Thiếu một câu thì hệ không dùng được: đo sai thứ, nhiễu che mất tín hiệu, hoặc biết có regression mà không biết sửa ở đâu.

### 2.1. Đo cái gì: metric gắn với một đường thực thi

"App chậm" không đo được. Các nguồn đều đổi nó thành một đường thực thi cụ thể có điểm đầu, điểm cuối:

| Metric | Điểm đầu → điểm cuối | Ngưỡng hay cách tính | Nguồn |
|---|---|---|---|
| Cold start iOS | chạm icon trên home screen → feed tải xong | chia ba đoạn: tới lúc feed request rời máy, network + server, xử lý response | [[meta-2015-ios-start-time]] |
| Startup Messenger | mở app → sẵn sàng | 40 lần, lấy trung bình | [[meta-2013-faster-messenger]] |
| Startup màn hình React Native | chạm → event hiện | mở/đóng 50 lần, marker cho sáu bước | [[meta-2016-react-native-performance]] |
| Frame drop khi scroll | từng frame | quá 16,6 ms là drop; main thread thực tế chỉ có 8–10 ms mỗi frame | [[meta-2015-ios-scroll-performance]] |
| FOOM | lần khởi động không thuộc lý do đã biết nào | đếm bằng loại trừ | [[meta-2015-ios-fooms]] |
| Memory | resident memory (CT-Scan, mỗi *N* diff); số instance còn sống theo class (so giữa hai release) | log resident memory; đếm instance còn sống | [[meta-2015-ios-fooms]] |
| Web load time | tải News Feed trên Chrome | 50 trial xen kẽ control/treatment | [[meta-2016-browserlab]] |

Hai bài học đi kèm:

- **Đo từng đoạn trước khi tối ưu.** Ở cold start, trực giác là network chiếm phần lớn; đo ra thì đoạn trước khi gửi request mất cỡ một giây, còn xử lý response rất ngắn ([[meta-2015-ios-start-time]]). Ở React Native, trực giác là batch call qua bridge cho rẻ; đo ra thì chi phí cố định mỗi call không phải bottleneck, hoãn để gom chỉ làm native thread ngồi chờ ([[meta-2016-react-native-performance]]).
- **Metric dễ đo có thể không phải metric user cảm nhận.** Crash rate giảm không có nghĩa app ổn định hơn nếu OOM không được tính ([[meta-2015-ios-fooms]]). Pinterest rút ra cùng điều sau một incident: OOM nên nằm trong điểm ổn định của app ([[pinterest-2021-su-co-oom-ios]]).

### 2.2. Đo ở đâu: lab, internal build, production

Các nguồn dùng ba nơi đo, mỗi nơi trả lời một câu khác nhau:

| Nơi đo | Bắt được gì | Giới hạn theo bài | Ví dụ |
|---|---|---|---|
| **Lab trên máy thật** | regression nhỏ của từng commit, lặp lại được | lab khó giống thế giới thật; simulator không bắt được regression 1% | CT-Scan, device lab Prineville ([[meta-2015-ct-scan-mobile-performance]], [[meta-2016-mobile-device-lab]]) |
| **Lab cho web** | chênh lệch load time do code client | không đo server, chỉ lần tải đầu, không đại diện mobile web | BrowserLab ([[meta-2016-browserlab]]) |
| **Internal build của nhân viên** | lỗi cần tương tác thật: frame drop, retain cycle | chỉ trên build nội bộ vì chính việc đo tốn CPU | sampler `SIGPROF` khi scroll ([[meta-2015-ios-scroll-performance]]), leak detector chạy theo timer ([[meta-2016-ios-memory-leak-detection]]) |
| **Production, lấy mẫu thưa** | phân phối thật theo máy và network | dữ liệu nhiễu, phải thu từ máy user | perf counter khoảng 1/1.000 lần tương tác trên một phần nhỏ user ([[meta-2015-ct-scan-mobile-performance]]); trace tự động trên Android ([[meta-2015-android-performance-instrumentation]]) |

*Nhận định của wiki.* Internal build là tầng ít được nói tới nhất nhưng có ích nhất cho team nhỏ: user là đồng nghiệp, tương tác là thật, và tool đo được phép nặng hơn production nhiều lần. Hai bài iOS (scroll 2015, leak 2016) đều chọn đúng tầng này.

Production cần một lớp phân loại để số liệu đọc được. Facebook gom chi tiết phần cứng thành **Year Class** và bandwidth thành bốn **Connection Class** (ngưỡng 150, 550, 2.000 kbps), dùng chung cho analytics lẫn code ([[meta-2015-android-device-network-classes]]). Không có lớp này thì một con số trung bình trộn máy 2011 với máy 2015 và không chỉ ra được ai bị chậm.

### 2.3. Khử nhiễu: loại tại nguồn, không chỉ chạy nhiều lần

Tín hiệu cần bắt rất nhỏ (100 ms, 20 ms, 1%), còn nhiễu thì lớn hơn. Bản đầu của BrowserLab chỉ chính xác tới 500 ms ([[meta-2016-browserlab]]). Bảng dưới gom các nguồn nhiễu mà các bài gặp và cách mỗi bài khử:

| Nguồn nhiễu | Cách khử | Nguồn |
|---|---|---|
| Server, network, khác biệt giữa hai máy client | HTTP proxy record/replay; proxy và Chrome chung một máy có core riêng; xen kẽ control và treatment | [[meta-2016-browserlab]] |
| Dữ liệu đổi giữa hai lần tải (feed, notification) | proxy layer giữa web server và backend cache request/response để hai bên thấy cùng dữ liệu | [[meta-2016-browserlab]] |
| Code non-deterministic (ranking ngẫu nhiên, sampling log) | `Math.random`, `Date` có seed; ở HHVM sinh số theo backtrace của call site vì async làm thứ tự chạy không cố định | [[meta-2016-browserlab]] |
| Ghi disk dao động | thư mục browser trên RAM disk; mỗi trial mở browser mới | [[meta-2016-browserlab]] |
| Wi-Fi rò giữa các rack điện thoại | rack làm EMI chamber, nối đất, băng đồng, bộ lọc, đạt 122 dB giữa hai rack | [[meta-2016-mobile-device-lab]] |
| Host cấu hình lệch nhau | package management và Chef cho mọi host và cả trạng thái điện thoại | [[meta-2016-mobile-device-lab]] |
| Network văn phòng quá tốt | Wi-Fi có shaping theo profile 2G, Edge, 3G, LTE của từng thị trường | [[meta-2015-augmented-traffic-control]] |
| Chính tool đo làm lệch thứ đang đo | event ghi vào lock-free ring buffer native, khoảng 50 byte; sampler chỉ chạy khi scroll | [[meta-2015-android-performance-instrumentation]], [[meta-2015-ios-scroll-performance]] |

Kết quả của BrowserLab sau khi khử từng lớp: đo được thay đổi 20 ms với 95% confidence trên 50 test user (2016), so với 500 ms ở bản đầu ([[meta-2016-browserlab]]). Phần 4 giải thích vì sao chỉ chạy thêm trial thì không tới được mức đó.

### 2.4. Chỉ ra commit nào, giao cho ai

Báo "memory tăng" thì engineer chưa biết làm gì; báo "tăng do cấp phát object Y ở call stack Z" thì sửa được ngay ([[meta-2015-ct-scan-mobile-performance]]). Các nguồn đi qua ba mức tự động hoá:

1. **Chạy mỗi diff** (Messenger, 2013): máy Gingerbread và ICS gắn Mac mini, đo startup 40 lần cho mỗi diff, bắt thay đổi tới 100 ms. Hai ngày sau khi chạy đã thấy một diff logging không liên quan làm app nhanh hơn 400 ms ([[meta-2013-faster-messenger]]).
2. **Chạy mỗi N diff rồi chạy lại trong khoảng** (CT-Scan, 2015): thí nghiệm hiệu năng tốn tài nguyên nên staging chạy mỗi *N* diff, *N* co giãn theo độ dài queue; thấy pattern đổi thì chạy lại từng revision trong khoảng, rồi chạy thêm một vòng có profiling (object allocation trên Android, instrument trên iOS) ([[meta-2015-ct-scan-mobile-performance]]).
3. **Chạy định kỳ, bisect và chặn push** (BrowserLab, 2016): mỗi hai giờ so production branch với trunk; change point analysis tìm bước nhảy, automated bisect tìm commit, báo tác giả qua task tracker và chặn các lần push sau tới khi sửa xong ([[meta-2016-browserlab]]).

Với leak, "ai sửa" được đoán bằng blame: backend gom retain cycle trong ngày, nhóm theo cycle tối thiểu, chạy blame trên code của cycle và giao task cho người sửa cuối. Bài thừa nhận đây chỉ là phỏng đoán ([[meta-2016-ios-memory-leak-detection]]).

Song song là quy tắc cho developer: test startup React Native "không bao giờ được regress", và developer chạy được nó trên một commit trước khi push ([[meta-2016-react-native-performance]]); CT-Scan cho chọn cả revision chưa commit, trả kết quả trong 30–60 phút ([[meta-2015-ct-scan-mobile-performance]]).

## 3. Facebook 2012–2016: từ đo tay tới hệ thống

| Năm | Mốc | Đổi gì trong vòng phát hiện | Nguồn |
|---|---|---|---|
| 2012 | Release mobile theo lịch 4–8 tuần | vì không rollback được, chất lượng phải chốt trước ngày cắt | [[meta-2012-timed-mobile-releases]] |
| 2013 | Messenger đo startup mỗi diff trên máy thật | theo đọc của wiki, lần đầu trong các nguồn này có kiểm tra tự động theo diff, nhưng chỉ một metric, một app | [[meta-2013-faster-messenger]] |
| 2013 | ATC: Wi-Fi có shaping cho mọi engineer (từ 5/2013) | network chậm thành điều kiện test, không còn là bất ngờ trên production | [[meta-2015-augmented-traffic-control]] |
| cuối 2013 | CT-Scan bắt đầu | một hệ dùng chung qua các giai đoạn development, staging, production; nửa sau 2014 chạy hàng trăm nghìn continuous experiment, chặn hàng trăm regression | [[meta-2015-ct-scan-mobile-performance]] |
| 2014 | Bỏ Core Data cho News Feed iOS | instrument từng bước tải feed để tìm bottleneck, rollout bản mới dần bằng Airlock để A/B test | [[meta-2014-news-feed-ios-faster]] |
| 2015 | Year Class, Connection Class | metric production đọc được theo nhóm máy và network | [[meta-2015-android-device-network-classes]] |
| 2015 | Sampler khi scroll; đo FOOM bằng loại trừ; CT-Scan log resident memory | thêm frame drop và memory vào danh sách metric | [[meta-2015-ios-scroll-performance]], [[meta-2015-ios-fooms]] |
| 2015 | Instrumentation tự động trên Android | trace sinh lúc build theo rule thay cho marker tay | [[meta-2015-android-performance-instrumentation]] |
| 2016 | Leak detector trên internal build; device lab ở Prineville; BrowserLab | leak thành task tự động; lab đủ máy thật và cách ly; web có hệ riêng với độ nhạy 20 ms | [[meta-2016-ios-memory-leak-detection]], [[meta-2016-mobile-device-lab]], [[meta-2016-browserlab]] |

*Nhận định của wiki.* Hai hướng chạy song song qua bảng:

- **Từ một metric cho một app sang một hệ dùng chung.** Test startup của Messenger 2013 là script của một team. Tới 2016, team React Native viết test của mình lên CT-Scan ([[meta-2016-react-native-performance]]), FOOM dùng lại hạ tầng của CT-Scan ([[meta-2015-ios-fooms]]), và device lab do một team nhỏ trong Production Engineering vận hành cho CT-Scan, nhắm thêm WebDriver cho các team không hợp mô hình CT-Scan ([[meta-2016-mobile-device-lab]]).
- **Từ marker tay sang đo tự động.** Marker cắm tay chỉ đo được thứ người viết đoán trước và hỏng khi code đổi ([[meta-2015-android-performance-instrumentation]]); Instruments và Xcode phải làm tay mỗi lần ([[meta-2016-ios-memory-leak-detection]]). Cả hai được thay bằng tool chạy liên tục không cần ai nhớ.

## 4. Phép tính minh hoạ

*Minh hoạ của wiki; các con số giả định không lấy từ bài nào, trừ khi có dẫn nguồn.*

**Vì sao không chỉ chạy nhiều trial.** Giả sử mỗi lần tải trang dao động độc lập với standard deviation σ. Trung bình của *n* lần có standard error σ/√n. Muốn độ nhạy đi từ 500 ms xuống 20 ms (gấp 25 lần, theo số của BrowserLab) chỉ bằng cách tăng *n*, cần nhiều hơn khoảng 25² = 625 lần số trial ban đầu. Với 50 trial như BrowserLab, standard error chỉ nhỏ hơn một trial đơn khoảng √50 ≈ 7 lần, còn xa mới tới 25 lần. Phần còn lại phải đến từ việc **giảm σ** tại nguồn: record/replay, dữ liệu cố định, random deterministic, RAM disk. Bài không nêu σ trước và sau, nên đây chỉ là lập luận về bậc độ lớn. Nó giải thích vì sao bảng 2.3 dài hơn phần "chạy thêm trial".

**Vì sao chạy mỗi N diff vẫn tìm đúng commit.** Giả sử một platform nhận 2.000 diff mỗi tuần, mỗi lần đo tốn một slot thiết bị:

1. Đo mọi diff: 2.000 lần đo mỗi tuần cho mỗi tương tác.
2. Đo mỗi 20 diff: 100 lần đo. Giả sử tuần đó có 5 khoảng có thay đổi.
3. Chạy lại từng revision trong 5 khoảng đó, như CT-Scan: 5 × 20 = 100 lần nữa, tổng 200, tức một phần mười cách 1.
4. Bisect thay vì chạy từng revision, như BrowserLab: mỗi khoảng cần khoảng log₂20 ≈ 5 lần, tổng khoảng 125.

Đánh đổi: regression lộ ra trễ hơn tối đa *N* diff, và kết quả khoảng phụ thuộc giả định chỉ một commit gây thay đổi trong khoảng. CT-Scan xử lý phần chi phí bằng cách cho *N* co giãn theo độ dài queue ([[meta-2015-ct-scan-mobile-performance]]).

**Ngân sách một frame.** Ở 60 fps, mỗi frame có 16,6 ms; theo Facebook, main thread thực tế chỉ có khoảng 8–10 ms ([[meta-2015-ios-scroll-performance]]). Một diff thêm 2 ms việc trên main thread trong mỗi cell không có gì đáng kể ở benchmark trung bình, nhưng đã chiếm 20–25% ngân sách đó. Đây là lý do metric scroll là "số frame quá 16,6 ms", không phải thời gian trung bình.

## 5. Bảng triệu chứng: các nguồn đã vấp ở đâu

| Triệu chứng | Nguyên nhân hoặc cách bắt theo nguồn | Nguồn |
|---|---|---|
| Crash rate giảm, user vẫn kêu app tự tắt | OOM không được tính; đếm bằng loại trừ mọi lý do khởi động lại đã biết | [[meta-2015-ios-fooms]] |
| Crash-free users tụt từ 99% xuống 96% sau một thay đổi **phía server** | bật HTTP/2 làm lộ lỗi `HTTPBodyStream` thiếu delegate, request gửi lại và rò hàng GB trong một phút; mất vài tháng mới nối được hai việc | [[pinterest-2021-su-co-oom-ios]] |
| Tối ưu từng thành phần khởi tạo, rồi bị feature mới ăn mòn lại | feature mới đè lên critical path; dời feed request sát lúc launch và hoãn việc không gấp vào queue | [[meta-2015-ios-start-time]] |
| Benchmark A/B dao động lớn hơn thay đổi cần bắt | nhiễu từ server, dữ liệu, disk, random; khử từng lớp | [[meta-2016-browserlab]] |
| Kết quả lab lúc được lúc không giữa các host | host cấu hình tay lệch nhau, Wi-Fi rò giữa rack | [[meta-2016-mobile-device-lab]] |
| Profile trong lab không thấy chỗ chậm mà user gặp | lấy mẫu stack ngay trên máy, đúng lúc drop xảy ra | [[meta-2015-ios-scroll-performance]] |
| Lỗi chỉ xuất hiện trên network rất chậm | tái hiện bằng ATC thay vì chờ A/B test nhiều tuần | [[meta-2015-augmented-traffic-control]] |
| Crash lớn, khoanh được vào vài nghìn commit | release thưa; dùng honeypot file và hook `write` để lấy stack trace ngay lúc ghi sai | [[meta-2014-ios-file-corruption]] |
| Tối ưu "hiển nhiên" làm chậm hơn | batch call qua bridge khi chi phí mỗi call không phải bottleneck | [[meta-2016-react-native-performance]] |

*Nhận định của wiki.* Dòng Pinterest đáng đọc kỹ nhất vì nó đi ngược giả định của phần lớn hệ bắt regression: thứ thay đổi là server, còn thứ hỏng là client đã phát hành từ trước. Pinterest sửa bằng cách rollout thay đổi giao thức như một thay đổi client: qua thí nghiệm, trên một endpoint tách riêng để quay lại được, và chỉ bật lại HTTP/2 trên endpoint gốc gần một năm sau ([[pinterest-2021-su-co-oom-ios]]). Lab của Facebook đo commit và code client; BrowserLab nêu thẳng là không đo server. Các bài không bàn kịch bản thay đổi phía server làm hỏng client đã phát hành, đúng trường hợp Pinterest.

## 6. Checklist cho team của bạn

*Của wiki, rút từ các nguồn trên; thứ tự là thứ tự nên làm.*

1. **Chọn hai hoặc ba đường thực thi, không chọn "hiệu năng".** Viết rõ điểm đầu và điểm cuối (chạm icon → feed tải xong), chia đường đó thành đoạn trước khi tối ưu ([[meta-2015-ios-start-time]]).
2. **Đưa memory và OOM vào điểm ổn định.** Đếm OOM bằng loại trừ nếu platform không báo ([[meta-2015-ios-fooms]], [[pinterest-2021-su-co-oom-ios]]).
3. **Có một test tự động trên máy thật, chạy lặp nhiều lần.** Bắt đầu như Messenger 2013: vài máy thật, một metric, 40 lần mỗi diff ([[meta-2013-faster-messenger]]). Simulator chỉ kiểm hành vi ([[meta-2016-mobile-device-lab]]).
4. **Khử nhiễu trước khi tăng số trial.** Cố định dữ liệu bằng record/replay, seed random, chạy control và treatment xen kẽ trên cùng máy ([[meta-2016-browserlab]]).
5. **Cho developer chạy test trên commit của mình trước khi push**, và coi "không regress" là quy tắc ([[meta-2016-react-native-performance]]).
6. **Khi đo mỗi commit quá đắt, đo mỗi *N* commit rồi chạy lại từng revision trong khoảng (CT-Scan) hoặc bisect (BrowserLab)** ([[meta-2015-ct-scan-mobile-performance]], [[meta-2016-browserlab]]).
7. **Báo regression kèm dữ liệu chẩn đoán và tên người nhận** (profile, call stack, commit nghi vấn), gom nhiều báo cáo của cùng một nguyên nhân thành một ([[meta-2016-ios-memory-leak-detection]]).
8. **Bật tool nặng trên internal build** (sampler, leak detector), giữ production ở mức lấy mẫu thưa ([[meta-2015-ios-scroll-performance]], [[meta-2015-ct-scan-mobile-performance]]).
9. **Test trên network chậm như điều kiện mặc định** ([[meta-2015-augmented-traffic-control]]) và chia metric production theo nhóm máy và network ([[meta-2015-android-device-network-classes]]).
10. **Rollout thay đổi giao thức hay config phía server như một thay đổi client**, qua thí nghiệm và có đường quay lại ([[pinterest-2021-su-co-oom-ios]]).

Cái giá cần tính trước (theo các bài): device lab là cả một dự án hạ tầng, rack dừng ở 32 máy và iOS vẫn cần quy trình tay 20 bước ([[meta-2016-mobile-device-lab]]); instrumentation tự động làm app nặng thêm, phải theo dõi app size liên tục ([[meta-2015-android-performance-instrumentation]]); BrowserLab chưa phủ server, lần tải sau và mobile web ([[meta-2016-browserlab]]); CT-Scan thừa nhận chưa giải được việc làm lab đủ đại diện cho thế giới thật ([[meta-2015-ct-scan-mobile-performance]]).

## 7. Lộ trình đọc

Đọc theo thứ tự, mỗi bước trả lời một câu hỏi:

1. [[meta-2012-timed-mobile-releases]]: vì sao mobile không sửa sau như web được.
2. [[meta-2013-faster-messenger]]: hệ đo nhỏ nhất dùng được (một metric, máy thật, mỗi diff).
3. [[meta-2015-ios-start-time]]: chọn metric và đo từng đoạn; trực giác sai ở đâu.
4. [[meta-2015-ct-scan-mobile-performance]]: bản đầy đủ qua development, staging, production; đọc kỹ phần mỗi *N* diff.
5. [[meta-2016-mobile-device-lab]]: phần hạ tầng vật lý phía sau CT-Scan và nhiễu ở tầng radio.
6. [[meta-2016-browserlab]]: khử nhiễu từng lớp, bisect, chặn push; trang đáng đọc nhất nếu chỉ chọn một.
7. [[meta-2015-ios-scroll-performance]] → [[meta-2015-android-performance-instrumentation]]: đo trên máy user mà không làm lệch thứ đang đo.
8. [[meta-2015-ios-fooms]] → [[meta-2016-ios-memory-leak-detection]]: lỗi không có tín hiệu, rồi tự động giao task cho người sửa.
9. [[pinterest-2021-su-co-oom-ios]]: khi thay đổi phía server làm hỏng client, và vì sao mất vài tháng mới thấy.
10. Đọc thêm nếu làm network hoặc React Native: [[meta-2015-augmented-traffic-control]], [[meta-2015-android-device-network-classes]], [[meta-2016-react-native-performance]], [[meta-2014-news-feed-ios-faster]], [[meta-2014-ios-file-corruption]].

## Câu hỏi mở

- Các bài 2015–2016 không nêu tỉ lệ false positive của CT-Scan hay BrowserLab, cũng không nói bao nhiêu regression lọt lên production. "Hàng trăm regression" (CT-Scan, 2014) và "bắt regression hằng tuần" (BrowserLab) là số tự báo.
- Lab đại diện cho thế giới thật tới mức nào: CT-Scan để ngỏ câu này, BrowserLab nói Chrome trên phần cứng server không đại diện cho máy mobile. Chưa nguồn nào trong wiki so kết quả lab với số production cho cùng một regression.
- Device lab hướng tới 64 máy mỗi rack và giảm thủ tục iOS còn một bước (2016); wiki chưa có bài Facebook hay Meta sau 2016 kể kết quả, hay kể hệ đo client hiện nay ra sao.
- Các bài đều là Facebook tự kể, trừ Pinterest. Wiki chưa có nguồn của team nhỏ hơn về hệ bắt regression hiệu năng client để biết bước nào trong checklist là tối thiểu.

## Liên hệ

- Concept: [[observability-va-monitoring]] · [[kien-truc-frontend]] · [[ci-va-build-quy-mo-lon]] · [[kiem-thu-do-tin-cay]] · [[deploy-va-release-an-toan]] · [[su-co-va-postmortem]]
- Công ty: [[meta]] · [[pinterest]] · Lộ trình tổng: [[overview]] (thứ tự đọc 124)

## Nguồn và ghi công

Mười lăm nguồn là bài trên Engineering at Meta (engineering.fb.com, khi đó là blog engineering của Facebook), một nguồn trên blog Pinterest Engineering (Medium). Wiki chỉ dẫn lại ý chính bằng lời của mình. Đọc bài gốc để có đầy đủ ngữ cảnh.

| Năm | Công ty | Trang wiki | Bài gốc |
|---|---|---|---|
| 2012 | Facebook | [[meta-2012-timed-mobile-releases]] | [Timed releases for mobile apps](https://engineering.fb.com/2012/09/20/android/timed-releases-for-mobile-apps/) |
| 2013 | Facebook | [[meta-2013-faster-messenger]] | [Building a faster Messenger](https://engineering.fb.com/2013/11/13/android/building-a-faster-messenger/) |
| 2014 | Facebook | [[meta-2014-ios-file-corruption]] | [Debugging file corruption on iOS](https://engineering.fb.com/2014/08/12/ios/debugging-file-corruption-on-ios/) |
| 2014 | Facebook | [[meta-2014-news-feed-ios-faster]] | [Making News Feed nearly 50% faster on iOS](https://engineering.fb.com/2014/10/31/ios/making-news-feed-nearly-50-faster-on-ios/) |
| 2015 | Facebook | [[meta-2015-augmented-traffic-control]] | [Augmented Traffic Control: A tool to simulate network conditions](https://engineering.fb.com/2015/03/23/production-engineering/augmented-traffic-control-a-tool-to-simulate-network-conditions/) |
| 2015 | Facebook | [[meta-2015-android-device-network-classes]] | [Classes: Performance and network segmentation on Android](https://engineering.fb.com/2015/03/26/android/classes-performance-and-network-segmentation-on-android/) |
| 2015 | Facebook | [[meta-2015-ct-scan-mobile-performance]] | [Mobile performance: Tooling infrastructure at Facebook](https://engineering.fb.com/2015/04/10/developer-tools/mobile-performance-tooling-infrastructure-at-facebook/) |
| 2015 | Facebook | [[meta-2015-ios-scroll-performance]] | [Delivering high scroll performance](https://engineering.fb.com/2015/06/25/ios/delivering-high-scroll-performance/) |
| 2015 | Facebook | [[meta-2015-ios-fooms]] | [Reducing FOOMs in the Facebook iOS app](https://engineering.fb.com/2015/08/24/ios/reducing-fooms-in-the-facebook-ios-app/) |
| 2015 | Facebook | [[meta-2015-android-performance-instrumentation]] | [Performance instrumentation for Android apps](https://engineering.fb.com/2015/10/26/android/performance-instrumentation-for-android-apps/) |
| 2015 | Facebook | [[meta-2015-ios-start-time]] | [Optimizing Facebook for iOS start time](https://engineering.fb.com/2015/11/20/ios/optimizing-facebook-for-ios-start-time/) |
| 2016 | Facebook | [[meta-2016-react-native-performance]] | [Dive into React Native performance](https://engineering.fb.com/2016/03/28/android/dive-into-react-native-performance/) |
| 2016 | Facebook | [[meta-2016-ios-memory-leak-detection]] | [Automatic memory leak detection on iOS](https://engineering.fb.com/2016/04/13/ios/automatic-memory-leak-detection-on-ios/) |
| 2016 | Facebook | [[meta-2016-mobile-device-lab]] | [The mobile device lab at the Prineville data center](https://engineering.fb.com/2016/07/13/android/the-mobile-device-lab-at-the-prineville-data-center/) |
| 2016 | Facebook | [[meta-2016-browserlab]] | [BrowserLab: Automated regression detection for the web](https://engineering.fb.com/2016/08/31/web/browserlab-automated-regression-detection-for-the-web/) |
| 2021 | Pinterest | [[pinterest-2021-su-co-oom-ios]] | [What we learned from an iOS app OOMs incident](https://medium.com/pinterest-engineering/what-we-learned-from-an-ios-app-ooms-incident-eb31eada251) |
