---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-04-13 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 72, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2015/04/13/web/web-performance-cache-efficiency-exercise/"
tags: "Browser cache, Cache hit rate, Conditional GET, ETag, Last-Modified, 304 Not Modified, Release cadence"
concepts: ["cache-va-invalidation", "kien-truc-frontend"]
fulltext: true
---
# Web performance: Cache efficiency exercise (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://engineering.fb.com/2015/04/13/web/web-performance-cache-efficiency-exercise/)

> Số liệu là theo Facebook, 2015, đo trên một tuần request tới facebook.com; mốc so sánh là nghiên cứu năm 2007 của Yahoo.

## Bối cảnh
- facebook.com phát hành code hai lần mỗi ngày. Team muốn biết release dày như vậy có làm browser cache mất tác dụng không. Nghiên cứu của Yahoo năm 2007 cho thấy 20% page view đến với cache rỗng.

## Thay đổi chính
- **Lặp lại thí nghiệm:**
  1. Một endpoint PHP trả về một ảnh rất nhỏ và log mọi header của request.
  2. Response đặt header buộc browser gửi conditional GET (`Cache-Control: no-cache`, `ETag`, `Last-Modified`; header riêng cho IE7/IE8 để né bug).
  3. Request không kèm `if-none-match`/`if-modified-since` là cache miss, trả 200 kèm ảnh; có kèm là hit, trả 304 với `Last-Modified` giữ nguyên.
  4. Thẻ `img` đặt cạnh thanh search, chỗ được render mỗi lần tải lại cả trang.
- **Kết quả:** 25,5% request miss (desktop 24,8%, mobile 26,9%); trung bình 44,6% user gặp cache rỗng, gần mức của Yahoo năm 2007. Firefox từ v32 bị loại khỏi phép tính vì cache backend mới dùng lại response header nên endpoint không thấy hit; bỏ Firefox v32 trở lên thì hit rate là 84,1%, so với khoảng 80% năm 2007.
- **Tuổi của cache** (lấy `if-modified-since` trừ thời điểm hiện tại): trên desktop, 50% request có cache không quá 47 giờ tuổi, 25% có cache ít nhất 260 giờ; trên mobile, 50% không quá 12 giờ.

## Vì sao
- Hit rate đã tăng so với 2007, và theo team, release hai lần một ngày không làm hại cache. Cache lại sống ngắn; bài giải thích bằng việc trang nặng lên (trang chủ Yahoo 168,1 KB năm 2007, 768 KB năm 2015), tạo thêm áp lực lên browser. Bài không nêu thay đổi cụ thể nào được làm sau thí nghiệm.

## Bài học cho SWE
- Khi lo một quy trình (release dày) làm hỏng cache, đo hit rate và tuổi cache thật bằng một resource thăm dò trước khi đổi quy trình, vì giả định cũ có thể sai cả hai chiều.
- Khi đọc số đo cache phía server, kiểm hành vi riêng của từng browser, vì browser tự dùng lại response mà không gửi request sẽ làm hit biến mất khỏi log.

## Liên quan
- [[cache-va-invalidation]] · [[kien-truc-frontend]]
- [[meta-2010-bigpipe]] · [[meta-2015-android-device-network-classes]]
