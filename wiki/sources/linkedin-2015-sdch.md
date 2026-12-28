---
type: "source"
company: "LinkedIn"
year: 2015
year_note: "Ngày đăng 2015-03-04 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.linkedin.com/blog/engineering/archive/shared-dictionary-compression-http-linkedin"
tags: "SDCH, Shared dictionary, HTTP compression, CDN, Vary"
concepts: ["compression"]
fulltext: true
---
# LinkedIn thử nén HTTP bằng từ điển chung: tỉ lệ tốt, vận hành khó (LinkedIn, 2015)

**[[linkedin]] · 2015 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.linkedin.com/blog/engineering/archive/shared-dictionary-compression-http-linkedin)

> Theo LinkedIn, 2015. Kết quả là số sơ bộ, chỉ trên file CSS và JavaScript.

## Bối cảnh
gzip nén từng file riêng, nên phần giống nhau giữa các trang và các file vẫn được gửi lại mãi. **SDCH**, đề xuất của Google, cho browser và server giữ chung một từ điển chuỗi hay gặp, rồi chỉ gửi mã ngắn thay cho chuỗi dài. Lúc đó gần như chỉ Google dùng nó.

## Hai bên thống nhất từ điển
1. Browser báo mình hỗ trợ SDCH.
2. Server trả trang bình thường kèm địa chỉ từ điển.
3. Browser tải từ điển, lần sau gửi kèm hash của nó.
4. Server thấy hash khớp thì trả nội dung đã nén theo từ điển.

Hai bên lệch từ điển thì trang hỏng, nên hash là bắt buộc.

## Kết quả
Dùng cùng gzip, file tĩnh nhỏ hơn trung bình **24%** so với chỉ gzip, có file tới 81%. Nén một file mất khoảng 400 micro giây.

## Vì sao ít ai dùng
- **Sinh từ điển rất lâu:** khoảng 7 giờ, trong khi LinkedIn deploy tới ba lần mỗi ngày. Họ sinh ở nền, hai tuần một lần, và chấp nhận từ điển hơi cũ.
- **Không có server hỗ trợ:** phải tự viết plugin cho Apache Traffic Server.
- **Lỗi im lặng:** browser đã báo có từ điển mà server trả nội dung không nén SDCH, thì server phải nói rõ bằng một header riêng. Thiếu nó, Chrome vẫn cố giải nén, hỏng, rồi **chặn cả domain** tới khi khởi động lại mà không nói lý do. LinkedIn tìm ra nhờ mã lỗi hiện trong browser của Yandex.
- **CDN:** phải đưa hash của từ điển vào `Vary`, nếu không CDN sẽ trả nhầm bản nén.

## Cái giá
Mỗi từ điển khoảng 700 KB, dưới 100 KB sau gzip, browser phải tải trước khi có lợi. Bài không nêu tác động lên thời gian tải trang.

## Bài học cho SWE
- Khi nén dựa trên state chung thì gắn phiên bản vào cả request lẫn cache key (vì lệch phiên bản là nội dung hỏng, không phải chỉ chậm).
- Khi tính lợi ích của từ điển thì tính cả chi phí sinh lại nó (vì nội dung đổi theo mỗi lần deploy).

## Liên quan
- [[compression]]
- [[discord-2024-giam-websocket-40]] (thử dictionary rồi bỏ)
