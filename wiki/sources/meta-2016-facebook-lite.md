---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-03-09 (trong URL); Facebook Lite ra mắt 6/2015. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 73, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2016/03/09/android/how-we-built-facebook-lite-for-every-android-phone-and-network/"
tags: "Facebook Lite, Thin client, Proxy server, Server-driven UI, 2G, TLS, LZMA2, Shared dictionary compression, Screen diff, Exact-size image, APK size"
concepts: ["kien-truc-frontend", "batching-va-round-trip"]
fulltext: true
---
# How we built Facebook Lite for every Android phone and network (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2016/03/09/android/how-we-built-facebook-lite-for-every-android-phone-and-network/)

> Theo Facebook, 2016. Số liệu là theo Facebook. Công cụ giả lập 2G dùng khi test: [[meta-2015-augmented-traffic-control]].

## Bối cảnh
- Facebook Lite (6/2015) cho Android ở thị trường mới nổi; 100 triệu MAU sau chưa tới chín tháng, 56 ngôn ngữ. Ít nhất 1,6 tỉ người sống nơi chưa có 3G/4G; chi phí và lượng data là mối lo chính của người dùng.
- Ba mục tiêu: APK dưới 1 MB; tương tác client–server tốn ít data và chạy tốt trên 2G; chạy trên Gingerbread và máy year class 2009 (Galaxy Y: 290 MB RAM, CPU 600 MHz).

## Thay đổi chính
- **Proxy server + thin client** (xuất phát từ kiến trúc Facebook For Every Phone):
  1. Client là một VM đơn giản cung cấp capability của OS (đọc file, mở camera, tạo SQLite) và một rendering engine cho Android UI.
  2. Product code viết trên server, diễn đạt bằng capability của client; chuỗi dịch và ảnh tải về khi cần rồi cache, icon dùng ký tự Unicode thay PNG.
  3. Server gọi backend, gửi màn hình dạng UI tree nén giống DOM; layout cũng làm ở server.
- **Network:** giao thức message riêng trên TLS thẳng trên TCP thay vì HTTPS, một connection bền suốt session; nén với shared dictionary động trong session (LZMA2 chiều server → client, DEFLATE chiều ngược lại).
- **Ảnh:** server biết kích thước và mật độ màn hình, nên image server của Lite trả ảnh đúng cỡ, chỉnh chất lượng JPEG, chia chunk ảnh lớn, qua cùng connection thay vì client gọi CDN.
- **Diff và push:** màn hình đã có chỉ nhận phần thay đổi (pull-to-refresh mà chỉ đổi số like); server chủ động push comment mới.

## Vì sao
- APK 20 MB tải trên 2G mất hơn 30 phút và dễ đứt giữa chừng; product code ở server thì thêm tính năng không làm phình APK. Trên 2G dựng connection mất nhiều giây, gom phần lớn traffic vào một connection tránh trả giá đó nhiều lần; client luôn nói với cùng một server nên nén theo session và diff được.
- Cái giá: client tránh animation và tương tác UI nặng; layout dồn về server.

## Bài học cho SWE
- Khi client yếu và network đắt thì chuyển layout và product logic lên server và để client chỉ là runtime render (vì product code ở server nên thêm tính năng không làm phình APK).
- Khi client nói với cùng một server suốt phiên thì tận dụng điều đó để nén theo session, gửi diff và push (vì mỗi byte và mỗi lần dựng connection trên 2G đều đắt).

## Liên quan
- [[kien-truc-frontend]] · [[batching-va-round-trip]]
- [[meta-2015-place-tips-server-rendering]] · [[meta-2015-android-device-network-classes]] · [[meta-2015-augmented-traffic-control]]
