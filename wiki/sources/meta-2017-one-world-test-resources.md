---
type: "source"
company: "Meta"
year: 2017
year_note: "Ngày đăng 2017-05-24 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 75, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2017/05/24/android/managing-resources-for-large-scale-testing/"
tags: "One World, Mobile device lab, Resource management, adb, TCP tunnel, FBSimulatorControl, WebDriverAgent, Emulator, Simulator, Jupiter, State machine, Health check, cgroup, CT-Scan, Sapienz"
concepts: ["ci-va-build-quy-mo-lon", "kiem-thu-do-tin-cay"]
fulltext: true
---
# Managing resources for large-scale testing (2017)

**[[meta]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2017/05/24/android/managing-resources-for-large-scale-testing/)

> Theo Facebook, 2017. Bài trước về lab thiết bị: [[meta-2016-mobile-device-lab]]; scheduler mà One World dùng: [[meta-2017-jupiter-job-matching]].

## Bối cảnh
- Năm 2016 Facebook giới thiệu mobile device lab với hàng nghìn thiết bị trong data center. Sau đó họ xây One World, hệ quản lý resource thống nhất cho thiết bị, browser, emulator, simulator, dùng chung một API. Tới bài này One World quản lý hàng chục nghìn resource, chạy hơn 1 triệu job mỗi ngày.
- Yêu cầu: ứng dụng nào cũng dùng được runtime ở xa mà gần như không sửa code hay môi trường. Với Android nghĩa là lệnh adb bình thường phải chạy được; nếu không, mọi tool ở Facebook phải sửa để biết One World.

## Thay đổi chính
- **Bốn thành phần:** runtime worker service (mỗi loại resource một service, chạy trên máy giữ resource) lo vòng đời resource; One World daemon trên máy client lo thương lượng và dựng môi trường; Jupiter match client với worker; satellite là bản worker tối giản để nối resource cục bộ vào One World.
- **Worker là state machine, mỗi state có monitoring và log** để thấy bottleneck và tỉ lệ lỗi từng bước:
  - Setup (mở khoá thiết bị, tắt lock screen; với browser là khởi động selenium server) và health check chạy trước khi client nối. Thiết bị lab bị dùng nhiều hơn máy cá nhân nên hay hỏng; có lỗi cần kỹ thuật viên, có lỗi tự xử lý (sạc khi pin yếu).
  - Restore state sau mỗi lần dùng: emulator, browser reboot từ image; điện thoại thì reboot, gỡ app, xoá data partition thay vì reimage.
  - Sau khi client ngắt, worker gắn metadata (logcat, video phiên) bất đồng bộ.
- **Mỗi resource một instance worker** viết bằng Python 3 (chạy trên Linux, Mac OS, Windows); trên Linux mỗi instance nằm trong cgroup chỉ truy cập được resource của nó.
- **Thiết bị ở xa trông như cục bộ:** adb server chạy trên device host, One World mở TCP tunnel từ port 5037 của client; wrapper mỏng quanh adb lo forward/reverse bằng tunnel hai chặng. Với iOS, FBSimulatorControl được mở rộng sang thiết bị thật, kèm WebDriverAgent điều khiển UI từ máy khác.
- **Luồng một session:**
  1. Client tạo session với daemon, ghi loại runtime và số runtime song song.
  2. Daemon giữ chỗ worker, dựng tunnel; worker được giữ chỗ qua scheduler tự nối tới daemon.
  3. Client xin lease từng resource, nhận thông tin kết nối hoặc báo chưa sẵn sàng; release xong thì daemon trả resource hoặc giữ lại cho session.
  4. Daemon và worker kiểm tra liveness lẫn nhau; hết session, daemon báo worker sang restore state.
- **Satellite mode:** một lệnh đưa điện thoại trên bàn kỹ sư vào One World qua SSH tunnel, không cần sửa code.

## Vì sao
- Setup và health check mất vài phút; chạy trước khi client nối nên thời gian kết nối thường chỉ vài giây. Metadata gắn bất đồng bộ nên client không chờ upload.
- Giữ giao diện adb nên tool có sẵn không phải sửa. One World chạy test end-to-end và integration cho mỗi code change (hàng nghìn change mỗi ngày, hàng trăm nghìn lần chạy test); CT-Scan và Sapienz dùng thiết bị, emulator của nó để khỏi tự quản lý.
- Bài không nêu cái giá của One World; phương án bị loại cho điện thoại là reimage toàn bộ, vì tốn thời gian và làm mòn flash.

## Bài học cho SWE
- Khi chia sẻ thiết bị thật cho nhiều client thì chạy setup và health check trước khi client nối, sau mỗi lần dùng chỉ restore phần state cần thiết (vì setup mất vài phút, còn reimage điện thoại tốn thời gian và làm mòn flash).
- Khi đưa resource ra xa thì giữ nguyên giao thức client đang dùng, như adb qua TCP tunnel (vì nếu không mọi tool phải sửa để biết hệ mới).

## Liên quan
- [[ci-va-build-quy-mo-lon]] · [[kiem-thu-do-tin-cay]]
- [[meta-2016-mobile-device-lab]] · [[meta-2015-ct-scan-mobile-performance]] · [[meta-2017-jupiter-job-matching]]
