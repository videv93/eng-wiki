---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-06-25 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 72, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2015/06/25/ios/delivering-high-scroll-performance/"
tags: "iOS, Scroll performance, Frame drop, CADisplayLink, Main thread, On-device profiling, Signal, Backtrace, Symbolication"
concepts: ["kien-truc-frontend", "observability-va-monitoring"]
fulltext: true
---
# Delivering high scroll performance (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2015/06/25/ios/delivering-high-scroll-performance/)

> Theo Facebook, 2015. Cùng mạch: [[meta-2014-news-feed-ios-faster]].

## Bối cảnh
- News Feed là scroll view nội dung rất khác nhau; Instruments đo được frame rate nhưng khó tái hiện tương tác thật. Frame drop chủ yếu do CPU; trong 16,6 ms mỗi frame, main thread thực tế chỉ có khoảng 8–10 ms.

## Thay đổi chính
1. `CADisplayLink` đo thời gian từng frame trên máy; quá 16,6 ms là drop.
2. Một `NSThread` gửi `SIGPROF` tới main thread khoảng mỗi 10 ms (dispatch source của GCD không đủ độ phân giải); signal handler chỉ lấy backtrace vì cấp phát memory không signal-safe.
3. Thread gửi signal có priority cao hơn main thread để vẫn lấy mẫu đúng lúc main thread bận nhất.
4. Lấy backtrace tốn khoảng 1 µs trên iPhone 4S và gây thêm context switch, nên chỉ lấy mẫu khi đang scroll và chỉ trên build nội bộ.
5. Gom backtrace, gửi theo batch, symbolicate (atos, Breakpad, atosl) rồi so CPU giữa hai phiên bản app.

## Vì sao
- Profile ngay trong điều kiện drop xảy ra cho dữ liệu mà Instruments hay DTrace không lấy được trong sandbox; nhiễu nhưng đủ chỉ chỗ cần sửa. Bài nói bắt được rất nhiều regression trước production, không nêu số.

## Bài học cho SWE
- Khi lỗi hiệu năng khó tái hiện trong lab, cho app tự lấy mẫu stack trên build nội bộ, vì profiler trong lab không thấy đúng trạng thái lúc lỗi.
- Khi lấy mẫu một thread quá tải, cho thread lấy mẫu priority cao hơn và chỉ đo trong cửa sổ cần thiết, vì nếu không sẽ lỡ lúc bận nhất và chính việc đo làm chậm app.

## Liên quan
- [[kien-truc-frontend]] · [[observability-va-monitoring]]
- [[meta-2014-news-feed-ios-faster]] · [[meta-2015-ct-scan-mobile-performance]] · [[meta-2025-strobelight]]
