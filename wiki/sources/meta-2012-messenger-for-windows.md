---
type: "source"
company: "Meta"
year: 2012
year_note: "Ngày đăng 2012-03-08 (trong URL); bắt đầu code cuối 2011. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 70, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2012/03/08/web/under-the-hood-building-facebook-messenger-for-windows/"
tags: "Desktop client, Thin client, HTML UI, MQTT, Persistent connection, Omaha auto-update, Meta installer"
concepts: ["kien-truc-frontend", "realtime-va-fan-out"]
fulltext: true
---
# Under the Hood: Building Facebook Messenger for Windows (2012)

**[[meta]] · 2012 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://engineering.fb.com/2012/03/08/web/under-the-hood-building-facebook-messenger-for-windows/)

> Theo Facebook, 2012. Team hai engineer và một designer.

## Bối cảnh
- App desktop giao notification và chat ngay cả khi user không mở Facebook trên browser. Yêu cầu: UI giống web, bật cùng máy và luôn kết nối, giao tin tức thì và tin cậy.
- Alpha sau chưa đầy hai tháng, gom Ticker, Notifications, Friend Requests, Chat; thử nội bộ, rồi mở cho một phần nhỏ user Mỹ để kiểm khả năng scale của server endpoint.

## Thay đổi chính
- **Thin client:** app theo từng OS chỉ host một browser control, lúc khởi động tải UI (HTML) và logic (JavaScript) từ server; vài web component được sửa để dùng lại được trên client.
- **Kênh realtime:** một kết nối MQTT luôn mở, giống app Messenger trên iPhone và Android, dùng cho notification, friend request, Ticker, presence và cả gửi/nhận chat.
- **Cài đặt và cập nhật:** meta installer nhỏ tải đúng bản installer và cài không cần click thêm, dùng lại công nghệ của [[meta-2011-video-calling]]; cập nhật nền bằng Omaha, auto updater open source của Google Chrome.

## Vì sao
- UI tải từ server nên sửa UI và logic chỉ cần push server, không bắt user cập nhật client; dùng được kinh nghiệm HTML/JavaScript sẵn có trong công ty.
- MQTT được chọn vì overhead thấp và đã chứng minh bền, tin cậy trên app điện thoại.
- Cái giá theo bài: khó nhất là làm app trông và chạy như native trên mỗi nền tảng mà vẫn giống Facebook, phải xử lý khác biệt giữa các phiên bản rendering engine.

## Bài học cho SWE
- Khi team nhỏ cần ship client desktop nhanh, để client mỏng và tải UI từ server, vì sửa lỗi chỉ cần deploy server thay vì chờ user cập nhật.

## Liên quan
- [[kien-truc-frontend]] · [[realtime-va-fan-out]]
- [[meta-2011-video-calling]] · [[meta-2011-messages-back-end]]
