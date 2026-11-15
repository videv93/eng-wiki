---
type: "source"
company: "Meta"
year: 2011
year_note: "Ngày đăng 2011-07-06 (trong URL), ngày ra mắt video calling. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 70, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2011/07/06/web/building-video-calling/"
tags: "Video calling, Skype, Browser plugin, Inline install, Client-side state, Multi-tab"
concepts: ["kien-truc-frontend"]
fulltext: true
---
# Building Video Calling (2011)

**[[meta]] · 2011 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://engineering.fb.com/2011/07/06/web/building-video-calling/)

> Theo Facebook, 2011. Một engineer full-time, ba người hỗ trợ UI và installer.

## Bối cảnh
- Video calling trong chat dựa trên Skype, chạy bằng plugin browser. Mục tiêu: cài dưới ba click và 30 giây, chỉ cần tài khoản Facebook.

## Thay đổi chính
- **Installer theo từng cặp OS/browser:** Mac có Java thì cài hoàn toàn trong browser; Windows dùng một bootstrap EXE nhỏ để tải ban đầu nhanh và xử lý quyền cài. Luồng cài nằm ngay trong tính năng, cài xong thì cuộc gọi tự đi tiếp.
- **Danh tính:** Facebook gọi REST API của Skype bằng user ID đã mã hoá để tạo credential, user không cần tài khoản Skype và ẩn danh với Skype.
- **State phía client:** plugin là client application nên JavaScript không còn nhận đủ state từ server mà phải phân xử xung đột giữa server và plugin.

## Vì sao
- Nhiều tab, nhiều máy, UAC, FileVault, cuộc gọi đến khi đang gọi đi: mỗi thứ nhân số trường hợp lên.
- Phần khó nhất là cài inline rồi gọi ngay: browser có cái reload trang sau khi cài plugin, có cái không (Chrome trên Windows chỉ reload khi có tab bất kỳ đang dùng plugin), nên thiết kế phải giảm reload và sống sót qua reload.
- Cái giá theo bài: bỏ HTML5 `sessionStorage` (gắn state vào từng tab) để chạy được trên nhiều browser nhất, nên logic khó hơn.

## Bài học cho SWE
- Khi tính năng có phần chạy ngoài browser, coi JavaScript là bên phân xử state giữa server và client, vì không còn một nguồn state duy nhất.

## Liên quan
- [[kien-truc-frontend]]
- [[meta-2009-photo-uploader-plugin]]
