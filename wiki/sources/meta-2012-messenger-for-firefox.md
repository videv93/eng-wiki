---
type: "source"
company: "Meta"
year: 2012
year_note: "Ngày đăng 2012-12-03 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 71, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2012/12/03/web/under-the-hood-facebook-messenger-for-firefox/"
tags: "Firefox SocialAPI, WebSocket, Shared Worker, MQTT, Polling, DOM-less library"
concepts: ["kien-truc-frontend", "realtime-va-fan-out"]
fulltext: true
---
# Under the hood: Facebook Messenger for Firefox (2012)

**[[meta]] · 2012 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2012/12/03/web/under-the-hood-facebook-messenger-for-firefox/)

> Bản desktop trước đó: [[meta-2012-messenger-for-windows]].

## Bối cảnh
- SocialAPI của Mozilla cho phép gắn nội dung mạng xã hội vào Firefox 17 (jewel, ticker, chat tab).
- Web app thường polling server, mỗi lần poll tốn handshake.

## Thay đổi chính
- **WebSocket:** lần đầu Facebook dùng WebSocket ở quy mô lớn; chat server nhận thêm kết nối WebSocket, bên trên chạy MQTT như app mobile.
- **Shared Worker** thay cho cửa sổ ẩn của bản desktop: một nơi fetch dữ liệu và sync state cho notification, friend request, message, ticker và chat tab, không fetch trùng.
- Sửa thư viện JavaScript nội bộ để bỏ giả định có DOM, dùng lại được trong worker.

## Vì sao
- WebSocket giữ kết nối sống, chỉ handshake lúc mở; MQTT tốn ít bandwidth hơn. Bài không nêu số đo hay cái giá của thay đổi.

## Bài học cho SWE
- Khi nhiều phần UI cùng cần một dòng dữ liệu realtime, gom fetch vào một worker dùng chung rồi phát state xuống, vì mỗi phần tự fetch sẽ trùng request.

## Liên quan
- [[kien-truc-frontend]] · [[realtime-va-fan-out]]
- [[meta-2012-messenger-for-windows]] · [[meta-2012-mercury-messages-reliability]]
