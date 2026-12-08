---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-08-31 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 74, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2016/08/31/web/browserlab-automated-regression-detection-for-the-web/"
tags: "BrowserLab, Performance regression, Page load time, HTTP proxy, Record/replay, RAM disk, Determinism, HHVM, Change point analysis, Bisect, WebDriver"
concepts: ["ci-va-build-quy-mo-lon", "kien-truc-frontend"]
fulltext: true
---
# BrowserLab: Automated regression detection for the web (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2016/08/31/web/browserlab-automated-regression-detection-for-the-web/)

> Theo Facebook, 2016. Số liệu là theo Facebook. Bản tương ứng cho app native: [[meta-2015-ct-scan-mobile-performance]].

## Bối cảnh
- facebook.com chuyển từ render ở server sang client rendering với React; đầu 2016, phần lớn load time nằm ở client. Với hàng nghìn commit mỗi ngày, regression nhỏ cộng dồn rất nhanh.
- Bản đầu deploy hai bản Facebook nội bộ (có và không có commit) rồi dùng WebDriver mở Chrome tải News Feed; trung bình chỉ chính xác tới 500 ms. Ba nguồn nhiễu: môi trường (disk, CPU contention, network), dữ liệu đổi giữa các lần tải, và code non-deterministic (ranking ngẫu nhiên, sampling log).

## Thay đổi chính
1. **HTTP proxy cô lập client:** proxy cache cặp request/response; sau warm-up nó có mọi resource của trang. Proxy và Chrome chạy chung một máy có core dành riêng, xen kẽ control và treatment, nên bỏ được nhiễu server, network và khác biệt giữa hai máy client.
2. **Client chạy sạch mỗi lần:** thư mục browser đặt trên RAM disk vì ghi disk dao động hơn CPU nhiều mà tải trang chủ yếu CPU-bound; mỗi trial mở browser mới với cache, cấu hình, cookie giống hệt.
3. **Backend proxy giữ dữ liệu giống nhau:** một proxy layer giữa web server và backend/storage cache request/response, để control và treatment thấy cùng News Feed, notification, sidebar (một bên có video auto-play sẽ cho kết quả sai).
4. **Thay hàm random bằng bản deterministic:** client dùng `Math.random` và `Date` có seed (JavaScript single-threaded nên đủ). Ở HHVM, async fetching làm thứ tự chạy không cố định, nên hàm random sinh dãy số theo backtrace của từng call site.
5. **Quy trình:** record vào HTTP proxy, replay 50 trial xen kẽ control/treatment, rồi tổng hợp qua trial và test user.
6. **Chạy liên tục:** mỗi hai giờ so production branch với trunk; change point analysis tìm bước nhảy, automated bisect tìm commit gây ra, báo tác giả qua task tracker và chặn các lần push sau tới khi sửa xong.

## Vì sao
- Mỗi lớp nhiễu được loại tại nguồn (server, dữ liệu, disk, state của browser, random), nên phần còn đo được là chênh lệch do code client. Kết quả: đo được thay đổi 20 ms với 95% confidence trên 50 test user đại diện, so với 500 ms ở bản đầu. BrowserLab bắt regression hằng tuần và giúp bỏ hơn 350 ms khỏi mỗi lần tải trang.
- Cái giá: BrowserLab không đo server (đã có tool khác), mới chỉ đo lần tải trang đầu, và Chrome trên phần cứng server không đại diện cho máy mobile thật, nên mobile web chưa được phủ.

## Bài học cho SWE
- Khi benchmark A/B dao động lớn hơn thay đổi cần bắt thì khử từng nguồn nhiễu: record/replay, chung một máy, dữ liệu cố định, random deterministic (vì bản đầu chỉ chính xác tới 500 ms, chỉ bắt được regression lớn nhất).
- Khi seed random không đủ vì thứ tự chạy async không cố định thì sinh số theo call site (vì seed theo backtrace ổn định qua thứ tự chạy và qua máy).

## Liên quan
- [[ci-va-build-quy-mo-lon]] · [[kien-truc-frontend]]
- [[meta-2015-ct-scan-mobile-performance]] · [[meta-2016-react-native-performance]]
