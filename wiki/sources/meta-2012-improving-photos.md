---
type: "source"
company: "Meta"
year: 2012
year_note: "Ngày đăng 2012-03-22 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 70, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2012/03/22/web/under-the-hood-improving-facebook-photos/"
tags: "Color profile, sRGB, ICC, Tone response curve, Thumbnail, Image size, DeltaE"
concepts: ["kien-truc-frontend"]
fulltext: true
---
# Under the Hood: Improving Facebook Photos (2012)

**[[meta]] · 2012 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2012/03/22/web/under-the-hood-improving-facebook-photos/)

> Số liệu là theo Facebook, 2012.

## Bối cảnh
- Ảnh trên Facebook hiển thị lệch màu (ghế đỏ quá) vì không mang color profile. Ảnh dùng sRGB, nhưng đa số browser không mặc định coi ảnh là sRGB, nên phải nhúng định nghĩa sRGB vào từng ảnh.
- Phần mềm ảnh đã nhúng được, nhưng profile chuẩn nặng 3 KB; với thumbnail nhỏ trong News Feed và Timeline, thêm 3 KB làm thời gian tải tăng tới 30%, nên thumbnail không được gắn profile.

## Thay đổi chính
- Bỏ các phần profile không cần để hiển thị (image scientist của team đọc spec để xác định).
- Dùng chung 2.060 byte tone response curve cho cả ba kênh đỏ, lục, lam bằng một chương trình C nhỏ, vì công cụ tạo profile mặc định lặp lại cho từng kênh.
- Rút curve từ 1.024 điểm xuống 26 điểm: JPEG chỉ có 256 giá trị mỗi màu; điểm chuyển từ đoạn thẳng sang đường gamma nằm gần đúng 1/25 trục, nên với 26 điểm điểm thứ hai rơi đúng chỗ chuyển. 23 điểm giữa được tối ưu số học, và đặt hơi lệch khỏi curve cho kết quả tốt hơn.
- Kết quả: profile "TINYsRGB" 524 byte, gắn vào mọi ảnh kể cả thumbnail.

## Vì sao
- Sai số lớn nhất đo theo DeltaE CIE94 bằng khoảng một nửa ngưỡng mắt người nhận ra, nên giảm kích thước không làm mất độ chính xác thấy được. Bài không nêu cái giá vận hành của thay đổi.

## Bài học cho SWE
- Khi một metadata chuẩn quá nặng cho object nhỏ, đọc spec để xem phần nào thật sự cần và lấy mẫu vừa đủ độ phân giải dữ liệu, vì chi phí cố định vài KB chiếm phần lớn kích thước của thumbnail.

## Liên quan
- [[kien-truc-frontend]]
- [[meta-2009-photo-uploader-plugin]] · [[meta-2012-mobile-timeline]]
