---
type: "source"
company: "Meta"
year: 2012
year_note: "Ngày đăng 2012-01-19 (trong URL); bản demo chạy ở f8 tháng 9/2011. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 70, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2012/01/19/core-infra/under-the-hood-mobile-timeline/"
tags: "Mobile web, HTML5, Webview, Hardware acceleration, Lazy loading, Responsive images, CDN resize"
concepts: ["kien-truc-frontend"]
fulltext: true
---
# Under the Hood: Mobile Timeline (2012)

**[[meta]] · 2012 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2012/01/19/core-infra/under-the-hood-mobile-timeline/)

> Theo Facebook, 2012. Back end của Timeline ở [[meta-2012-timeline]]; bài này là phần client.

## Bối cảnh
- Viết lại Timeline cho mobile: mọi story cần thiết kế cho viewport nhỏ và cho touch. Back end dùng chung với desktop không cần đổi.
- Một codebase cho m.facebook.com (thiết bị touch) và app Android, iPhone: HTML5, device detection, JavaScript native bridge và webview nhúng trong app native.

## Thay đổi chính
- **Nội dung dài:** tải story gần nhất trước, user cuộn lùi rồi chạm để mở tháng hoặc năm. Chèn nội dung vào DOM chỉ khi user sẽ thấy, dùng timer kết hợp vị trí viewport.
- **Adaptive hardware acceleration:** mỗi unit có hai cách render bằng CSS, bản phức tạp chạy GPU và bản đơn giản không tăng tốc; đổi qua lại theo viewport khi cuộn, tạm làm trống phần ở xa viewport và vẽ lại khi dừng cuộn.
- **Swipe ngang** cho tab, album, nhiều post: lazy load ảnh, nhưng tải sẵn một cột ngoài viewport để ảnh thò ra gợi ý là swipe được; component swipe được đặt sẵn lên GPU để lần chạm đầu mượt.
- **Ảnh đúng kích thước:** server đọc User-Agent để biết độ rộng pixel vật lý, rồi nhúng kích thước vào URL ảnh để CDN crop/scale đúng cỡ (1,5x hoặc 2x cho màn hình mật độ cao, căn giữa theo tag). Xoay ngang thì kéo giãn ảnh thay vì tải bản mới.

## Vì sao
- Tăng tốc GPU cho cả Timeline làm browser crash vì quá nhiều nội dung; chỉ tăng tốc phần gần viewport cho cả trang trên một page, cuộn mượt mà không crash vì memory.
- Ảnh đúng cỡ không gửi thừa byte và không bắt thiết bị scale/crop, tiết kiệm CPU/GPU.
- Cái giá theo bài: kéo giãn ảnh khi xoay màn hình mất độ nét, đổi lấy hiển thị ngay; thiết kế theo section như desktop thì story hẹp lại.

## Bài học cho SWE
- Khi trang dài làm thiết bị hết memory, chỉ giữ bản render đắt cho phần gần viewport và hạ cấp phần còn lại, vì tăng tốc toàn bộ là cách làm crash browser.
- Khi phục vụ ảnh cho nhiều loại máy, để server tính kích thước và CDN resize theo URL, vì client không phải tải thừa rồi tự thu nhỏ.

## Liên quan
- [[kien-truc-frontend]]
- [[meta-2012-timeline]] · [[meta-2011-one-mobile-site]]
