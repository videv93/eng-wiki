---
type: "source"
company: "Meta"
year: 2013
year_note: "Ngày đăng 2013-02-26 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 71, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2013/02/26/web/like-box-plugin-now-2-4x-faster/"
tags: "Social plugin, Inline CSS, First paint, JavaScript packaging, Async loading, WebPagetest"
concepts: ["kien-truc-frontend"]
fulltext: true
---
# Like Box plugin: Now 2-4x faster (2013)

**[[meta]] · 2013 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://engineering.fb.com/2013/02/26/web/like-box-plugin-now-2-4x-faster/)

> Số liệu là theo Facebook, 2013, đo bằng WebPagetest.

## Bối cảnh
- Team viết lại Like Box (plugin nhúng trên site khác) từ đầu vì hiệu năng; bản cũ (Fanbox) còn trong codebase để so sánh.

## Thay đổi chính
- Component nhỏ hơn, ít byte HTML và CSS.
- **CSS inline trong thẻ `style`**, vì đã đủ nhỏ.
- Một file JavaScript, một HTTP request, tải async không chặn.
- Stream bài viết lấy bằng XHR "lazy" sau khi JavaScript tới, CSS của stream cũng inline.

## Vì sao
- Theo bài, thử nghiệm cho thấy CSS nhỏ đặt inline tốt hơn dù không cache được, vì stylesheet ngoài chặn render chờ thêm một request. Inline CSS và JavaScript không chặn làm first paint sớm hơn; phần còn lại chờ được.
- Kết quả bản đơn giản nhất: 4 resource thay vì 15, tải 0,5 giây thay vì 2,3, first paint 0,3 giây thay vì 2,1, payload 46 KB thay vì 245 KB.

## Bài học cho SWE
- Khi CSS của widget nhúng chỉ vài KB, đặt inline và để phần tương tác tải sau, vì một request chặn render tốn hơn việc mất cache.

## Liên quan
- [[kien-truc-frontend]]
- [[meta-2012-js-sdk-async-loading]] · [[meta-2010-bigpipe]]
