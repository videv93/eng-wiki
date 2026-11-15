---
type: "source"
company: "Meta"
year: 2012
year_note: "Ngày đăng 2012-08-23 (trong URL), ngày phát hành Facebook for iOS viết lại. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 70, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2012/08/23/ios/under-the-hood-rebuilding-facebook-for-ios/"
tags: "iOS, Native vs HTML5, Three20, Main thread, Core Text, Core Data, Module system, Dependency injection, Fallback renderer, MQTT"
concepts: ["kien-truc-frontend"]
fulltext: true
---
# Under the hood: Rebuilding Facebook for iOS (2012)

**[[meta]] · 2012 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2012/08/23/ios/under-the-hood-rebuilding-facebook-for-ios/)

> Số liệu là theo Facebook, 2012. Kiến trúc iOS sau này: [[meta-2023-facebook-ios-architecture]].

## Bối cảnh
- App iPhone đầu tiên sinh ra Three20, framework open source phổ biến, nhưng nó phình tính năng, khó học, nhiều phần thừa khi iOS đã tự có.
- Sau đó app dựa vào HTML5: viết một lần cho iOS, Android, mobile web, ra tính năng mà không phát hành app mới; phục vụ hơn 500 triệu người trên hơn 7.000 thiết bị. Nhưng trên iOS app chậm và kém tin cậy.

## Thay đổi chính
- **Viết lại từ đầu bằng native**, bỏ Three20.
- **Main thread chỉ lo UI:** networking, parse JSON, tạo `NSManagedObject`, ghi đĩa đều chạy nền; kích thước chuỗi Core Text tính bất đồng bộ khi tải nội dung và cache `CTFramesetter`.
- **Khởi động:** hiện ngay feed đã cache. `UITableView` hỏi chiều cao từng story, trước đây buộc tải hết dữ liệu và layout; nay lưu chiều cao vào Core Data và tách model story để lúc khởi động chỉ đọc chiều cao.
- **Module:** mỗi mục menu (News Feed, Messages, Friends) là module khai báo dependency; khởi động duyệt dependency graph để MQTT chạy trước khi nghe notification. Messages trong app là đúng code của app Messenger; dependency injection cung cấp object xác thực khác nhau khi chạy standalone hay làm module.
- **Fallback renderer:** story kiểu mới mà app chưa hiểu thì hiển thị phần chính bằng định dạng đã biết, renderer riêng ra ở bản sau. Phần hay đổi vẫn dùng HTML5.

## Vì sao
- Theo Facebook, người dùng iOS chờ app nhanh và tin cậy; HTML5 đã cho độ phủ, giờ cần chiều sâu trên từng nền tảng.
- Làm ít việc trên main thread nên frame rate cao khi cuộn; chỉ đọc chiều cao lúc khởi động để thời gian khởi động không tăng theo số story.
- Cái giá theo bài: tính năng native viết bằng Objective-C không cập nhật được từ server, nên phải có fallback renderer và giữ HTML5 cho phần hay đổi.

## Bài học cho SWE
- Khi startup chậm dần theo lượng dữ liệu cache, lưu sẵn đúng giá trị UI cần lúc khởi động (chiều cao dòng) và tải phần còn lại sau, vì list view hỏi mọi dòng trước khi vẽ.
- Khi client không thể cập nhật theo server, thiết kế đường fallback cho kiểu dữ liệu chưa biết, vì server sẽ ra định dạng mới trước khi user cập nhật app.

## Liên quan
- [[kien-truc-frontend]]
- [[meta-2012-mobile-timeline]] · [[meta-2023-facebook-ios-architecture]] · [[meta-2012-messenger-for-windows]]
