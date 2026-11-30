---
type: "source"
company: "Meta"
year: 2017
year_note: "Ngày đăng 2017-01-26 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 75, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2017/01/26/web/this-browser-tweak-saved-60-of-requests-to-facebook/"
tags: "Browser cache, Revalidation, Conditional request, 304 Not Modified, Cache-Control, max-age, immutable, ETag, Last-Modified, Content addressed URL, Chrome, Firefox, Reload, Scuba"
concepts: ["cache-va-invalidation", "kien-truc-frontend"]
fulltext: true
---
# This browser tweak saved 60% of requests to Facebook (2017)

**[[meta]] · 2017 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://engineering.fb.com/2017/01/26/web/this-browser-tweak-saved-60-of-requests-to-facebook/)

> Theo Facebook, 2017. Bài trước về browser cache: [[meta-2015-web-cache-efficiency]].

## Bối cảnh
- Server gửi expiration time (`Cache-Control: max-age`) và validator (`Last-Modified`/`ETag`). Hết hạn thì browser gửi conditional request; `304 Not Modified` tiết kiệm data nhưng vẫn tốn một round-trip, mà lúc đó browser vốn đã có đúng resource.
- Facebook dùng content addressed URL: mỗi lần release, static resource được hash và URL chứa hash (kiểu `rsrc.php/abc123.png`), một database map hash sang nội dung. Nội dung của URL không bao giờ đổi, nên Facebook để expiration một năm và luôn trả 304 cho conditional request tới static resource.
- Khi user bấm reload, browser revalidate cả trang lẫn mọi sub-resource dù chưa hết hạn. Với content addressed URL, các request này chắc chắn ra 304, tức là thừa.
- Năm 2014 Facebook thấy 60% request tới static resource ra 304. Dữ liệu trong Scuba, chia theo browser, cho thấy Chrome có nhiều 304 nhất.

## Thay đổi chính
1. **Chrome bỏ revalidate sau POST:** Chrome revalidate mọi resource trên trang load từ POST, mà login Facebook dùng POST, nên mỗi lần login là browser bỏ qua cache. Hai bên xác định hành vi này chỉ Chrome có và không cần; sau khi sửa, tỉ lệ conditional request của Chrome giảm từ 63% xuống 24%. Chrome cũng thôi coi same URL navigation là reload, nhưng metric không đổi nhiều.
2. **Chrome đổi nút reload:** Facebook đề xuất thỏa hiệp: resource có max-age dài thì không revalidate, max-age ngắn giữ hành vi cũ. Chrome chọn áp dụng cho mọi resource đã cache, nên site nào cũng hưởng mà không phải sửa gì.
3. **Firefox thêm `cache-control: immutable`:** Firefox không đổi nút reload mà hiện thực đề xuất của một kỹ sư Facebook: header này là lời hứa của developer rằng resource không đổi trong suốt max-age, nên browser không revalidate. Facebook sửa server để gửi thêm header.

## Vì sao
- Lý lẽ để đổi một hành vi lâu đời của web: end-user không biết expiration time hay conditional request, và theo số liệu Facebook đa số user không dùng nút reload. Developer muốn đổi một resource có expiration X thì vốn đã phải chấp nhận user thấy bản cũ tới lúc hết hạn, hoặc đổi URL; vậy revalidate sub-resource lúc reload không còn lý do.
- Kết quả: với bản mới của hai browser, revalidation request tới Facebook gần như hết, traffic giảm và page load nhanh hơn. Facebook không đo được chính xác vì bản browser mới chứa quá nhiều thay đổi; A/B test của Chrome trên mọi website cho p90 reload của user mobile 3G nhanh hơn 1,6 giây.
- Cái giá: cách của Firefox thêm chút overhead cho developer, vì server phải tự gắn header `immutable`.

## Bài học cho SWE
- Khi static resource có URL theo hash nội dung thì cho expiration dài và đánh dấu `immutable` (vì nội dung của URL đó không bao giờ đổi, mọi revalidation đều ra 304).
- Khi đo traffic thì chia số liệu theo browser (vì browser lệch hẳn so với số còn lại là dấu hiệu có chỗ trong browser cần sửa, như lỗi POST của Chrome).

## Liên quan
- [[cache-va-invalidation]] · [[kien-truc-frontend]]
- [[meta-2015-web-cache-efficiency]]
