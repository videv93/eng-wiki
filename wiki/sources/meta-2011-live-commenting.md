---
type: "source"
company: "Meta"
year: 2011
year_note: "Ngày đăng 2011-02-07 (trong URL); live commenting ra mắt cho mọi user vài tuần trước đó. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 62)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2011/02/07/core-infra/live-commenting-behind-the-scenes/"
tags: "Live commenting, Push vs polling, Write locally read globally, Viewer-content association, Cross-datacenter read, Fan-out"
concepts: ["realtime-va-fan-out", "do-tin-cay-va-multi-region"]
fulltext: true
---
# Live Commenting: Behind the Scenes (2011)

**[[meta]] · 2011 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2011/02/07/core-infra/live-commenting-behind-the-scenes/)

> Số liệu là "theo Facebook", năm 2011.

## Bối cảnh
- Mỗi phút Facebook phục vụ hơn 100 triệu nội dung có thể được comment, và nhận khoảng 650.000 comment cần đẩy tới đúng người đang xem.

## Thay đổi chính
- **Push thay polling:** polling phải dưới 5 giây mới có cảm giác real-time và sẽ làm quá tải server, nên chọn push. Muốn push thì phải biết ai đang xem nội dung nào: khoảng 16 triệu association mới mỗi giây.
- **Write locally, read globally:** thường thì Facebook ghi vào một database rồi replicate async ra mọi region. Ở đây ngược lại: mỗi lần load trang ghi association vào storage tier ngay trong data center đó; khi có comment mới thì đọc association từ mọi data center, gộp lại rồi push.

## Vì sao
- Hệ này ghi nhiều hơn đọc, ngược với hạ tầng vốn tối ưu cho đọc. Comment hiếm hơn lượt xem nhiều, nên vài lần đọc xuyên nước Mỹ cho mỗi comment rẻ hơn replicate khối ghi khổng lồ, tiết kiệm bandwidth đường dài.

## Bài học cho SWE
- Đặt phía tốn kém (replicate) vào thao tác hiếm hơn.

## Liên quan
- [[realtime-va-fan-out]] · [[do-tin-cay-va-multi-region]]
- [[meta-2008-scaling-out-virginia]] · [[meta-2009-chat-stability]]
