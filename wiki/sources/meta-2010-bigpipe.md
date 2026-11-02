---
type: "source"
company: "Meta"
year: 2010
year_note: "Ngày đăng 2010-06-04 (trong URL); BigPipe là một phần của đợt làm site nhanh gấp đôi năm 2009. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 62)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2010/06/04/web/bigpipe-pipelining-web-pages-for-high-performance/"
tags: "BigPipe, Pagelet, Pipelining, Progressive rendering, Chunked flush, PHP, JavaScript, Perceived latency"
concepts: ["kien-truc-frontend", "batching-va-round-trip"]
fulltext: true
---
# BigPipe: Pipelining web pages for high performance (2010)

**[[meta]] · 2010 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2010/06/04/web/bigpipe-pipelining-web-pages-for-high-performance/)

> Số liệu là "theo Facebook", năm 2010.

## Bối cảnh
- Năm 2009 Facebook làm site nhanh gấp đôi; BigPipe là một trong các thay đổi chính.
- Mô hình phục vụ trang truyền thống chạy tuần tự: server lấy dữ liệu và dựng xong cả HTML thì browser mới bắt đầu parse, tải CSS, JS. Lúc server bận thì browser rảnh và ngược lại. Trang chủ Facebook lấy dữ liệu từ nhiều nguồn (bạn bè, news feed, ads...), một query chậm giữ cả trang.

## Thay đổi chính
- **Chia trang thành pagelet** độc lập (composer, navigation, news feed, ads, gợi ý bạn bè...) và chạy chúng như pipeline của CPU qua các stage: parse request, lấy dữ liệu, sinh markup, truyền network, tải CSS, dựng DOM, tải JS, chạy JS. Mỗi pagelet đi qua đủ stage, nhưng các pagelet khác nhau có thể ở các stage khác nhau cùng lúc.
- **Luồng request:** server gửi ngay một tài liệu HTML chưa đóng gồm thư viện JS của BigPipe và template có placeholder cho từng pagelet. Sau đó mỗi pagelet xong là flush ngay một object JSON (HTML, danh sách CSS/JS, metadata).
- **Ở browser:** tải CSS của pagelet rồi chèn HTML vào placeholder; nhiều pagelet tải CSS song song và hiện không theo thứ tự. JS có ưu tiên thấp hơn: chỉ tải khi mọi pagelet đã hiện (một "barrier"), rồi chạy không theo thứ tự.
- Chỉ viết bằng PHP và JavaScript, không đòi đổi browser hay web server.

## Vì sao
- Chồng thời gian sinh trang ở server lên thời gian render ở browser giảm latency end-to-end, và quan trọng hơn là phần đầu trang hiện sớm. Theo Facebook, với cache browser lạnh, latency mà user cảm nhận (p75, tới lúc thấy nội dung quan trọng nhất) giảm khoảng một nửa trên hầu hết browser.

## Bài học cho SWE
- Một trang ghép từ nhiều nguồn không nên chờ nguồn chậm nhất; flush từng phần khi xong.
- Ưu tiên thứ người dùng nhìn thấy (nội dung, CSS) trước thứ chỉ cần cho tương tác (JS).

## Liên quan
- [[kien-truc-frontend]] · [[batching-va-round-trip]]
- [[meta-2010-typeahead]] · [[meta-2012-timeline]]
