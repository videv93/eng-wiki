---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-11-20 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 73, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2015/11/20/ios/optimizing-facebook-for-ios-start-time/"
tags: "iOS, App start, Cold start, Warm start, Metric, UDP priming, TCP handshake, Streaming, Critical path, Deferred work"
concepts: ["kien-truc-frontend", "batching-va-round-trip"]
fulltext: true
---
# Optimizing Facebook for iOS start time (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2015/11/20/ios/optimizing-facebook-for-ios-start-time/)

> Theo Facebook, 2015. Bài trước về cùng app: [[meta-2014-news-feed-ios-faster]], [[meta-2015-ios-scroll-performance]].

## Bối cảnh
- App start có nhiều dạng (background/foreground, mở từ notification, URL, đăng nhập từ app khác). Facebook chọn đo một đường: chạm icon trên home screen → "feed tải xong", tinh chỉnh tới khi khớp cảm nhận của người dùng. Tập trung vào cold start vì nó bao trọn warm start (warm start chỉ fetch feed) và chậm hơn.

## Thay đổi chính
- Chia cold start làm ba đoạn: tới lúc feed request rời máy, thời gian network + server, xử lý response. Trực giác là network chiếm phần lớn; đo ra thì đoạn trước khi gửi request mất cỡ một giây, xử lý response lại rất ngắn.
1. **Rút dependency của feed request:** tối ưu từng thành phần khởi tạo cho vài lần thắng nhưng bị feature mới ăn mòn dần. Yêu cầu tối thiểu chỉ là auth token hợp lệ và feed cursor, nên feed request được dời sát lúc launch, phần còn lại của app khởi tạo song song với lúc chờ response.
2. **UDP priming:** cold start chưa có TCP connection bảo mật, dựng mất 3 round-trip, trung bình vài trăm ms. App gửi trước một UDP packet mã hoá chứa feed request để server bắt đầu fetch và cache; khi request TCP tới, server dựng response từ cache. Lợi thêm vài trăm ms.
3. **Fetch story 3+7 → 1+1+X**, gần với streaming: server xử lý và client tải story đầu nhanh hơn, thêm vài trăm ms.
4. **Hoãn việc không gấp:** khi response về sớm hơn, thời gian lại nằm ở các app service tranh tài nguyên, không phải render story. Việc không quan trọng được xếp vào queue tới khi app start xong rồi chạy FIFO.
- Tổng cộng cải thiện nhiều giây khi so cạnh nhau (theo Facebook).

## Vì sao
- Mỗi lần tối ưu một đoạn làm lộ bottleneck kế tiếp (request ra sớm thì tranh tài nguyên lúc xử lý response); hỏi lại mục tiêu thật của mỗi đoạn ("đưa thông tin request tới server", không phải "gửi TCP request") mở ra cách làm khác hẳn tối ưu từng phần.
- Bài không nêu cái giá của UDP priming (chi phí server, xử lý khi packet mất).

## Bài học cho SWE
- Khi tối ưu một luồng dài thì chọn một metric gắn với một đường thực thi cụ thể và đo từng đoạn trước (vì trực giác "network là chậm nhất" ở đây sai).
- Khi critical path bị feature mới đè lên dần thì xác định yêu cầu tối thiểu của request quan trọng nhất và dời mọi thứ khác ra sau hoặc chạy song song (vì tối ưu từng thành phần sẽ bị ăn mòn lại).

## Liên quan
- [[kien-truc-frontend]] · [[batching-va-round-trip]]
- [[meta-2014-news-feed-ios-faster]] · [[meta-2015-ios-scroll-performance]] · [[meta-2015-ios-fooms]]
