---
type: "source"
company: "Meta"
year: 2009
year_note: "Ngày đăng 2009-11-18 (trong URL), lúc uploader mới ra dạng Facebook Prototype. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 69, priority 3)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2009/11/18/web/building-a-better-photo-uploader/"
tags: "Browser plug-in, ActiveX, Java applet, Local web server, JSONP, Background upload, Kill switch, Code signing"
concepts: ["kien-truc-frontend"]
fulltext: true
---
# Building a Better Photo Uploader (2009)

**[[meta]] · 2009 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2009/11/18/web/building-a-better-photo-uploader/)

> Theo Facebook, 2009, lúc bản mới còn là prototype.

## Bối cảnh
- Từ 2005 upload ảnh dựa vào ActiveX control của bên thứ ba và Java applet; một phần đáng kể user không upload được. Mục tiêu: bỏ Java, upload asynchronous, sửa UI không cần compile, cập nhật binary an toàn.

## Thay đổi chính
- Flash, Google Gears, Yahoo! Browser Plus đều thiếu chức năng, nên Facebook viết một **plug-in không UI** chỉ cấp JavaScript API (duyệt file, upload nền, thumbnail); UI viết bằng HTML/CSS.
  1. Installer chạy nền qua applet nếu có Java, không thì tải trực tiếp; không cần khởi động lại browser.
  2. Local web server trong plug-in phục vụ thumbnail.
  3. Thread nền upload; endpoint JSONP cho tiến độ và huỷ, nên rời Facebook upload vẫn chạy.
- **Bảo mật:** server chỉ bind 127.0.0.1, URI có hash; không chạy ngoài domain Facebook; mọi bản tải đều ký; mỗi lần khởi động so minimum version với server, thành "kill switch".

## Vì sao
- Phần native nhỏ, UI ở HTML/CSS thì đổi UI rẻ. Bài không nêu tỉ lệ upload thành công sau khi đổi.

## Bài học cho SWE
- Khi client cần quyền native, giữ phần native nhỏ, chỉ là API, kèm kill switch theo version.

## Liên quan
- [[kien-truc-frontend]]
- [[meta-2009-haystack-luu-tru-anh]]
