---
type: "source"
company: "Meta"
year: 2012
year_note: "Ngày đăng 2012-09-19 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 63)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2012/09/19/core-infra/monitoring-cache-with-claspin/"
tags: "Claspin, Heatmap, Memcache, TAO, ODS, Monitoring, Threshold, Production engineering"
concepts: ["observability-va-monitoring", "cache-va-invalidation"]
fulltext: true
---
# Monitoring cache with Claspin (2012)

**[[meta]] · 2012 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://engineering.fb.com/2012/09/19/core-infra/monitoring-cache-with-claspin/)

> Số liệu là "theo Facebook", năm 2012. Hai hệ cache được giám sát: memcache ([[meta-2008-scaling-memcached]]) và [[meta-2013-tao]].

## Bối cảnh
- Team cache performance cần trả lời nhanh "lỗi có phải do cache không". Memcache và TAO có hàng nghìn chart latency, request rate, error rate trên ODS; hệ càng lớn càng khó biết mảnh nào hỏng, và kinh nghiệm đọc chart nằm trong đầu vài người.

## Thay đổi chính
- **Bỏ ý tưởng đèn xanh/đỏ:** tác giả thấy không thể có một công cụ nhị phân nói chắc có lỗi hay không.
- **Bản đầu là CLI xếp host theo "độ tệ":** xếp hạng host theo từng metric rồi sort theo tuple hạng (hạng 1 timeout, 1 TCP retransmit, 10 request rate thành (1,1,10)), kèm rack. Output nhiều chữ, chỉ người hiểu sâu đọc được.
- **Claspin: mỗi pixel heatmap là một host, màu theo metric "nóng" nhất:** độ nóng tính từ threshold định sẵn, nên kinh nghiệm "giá trị nào là xấu" được mã hoá vào hình. Host thiếu metric tô đen (có thể đã down). Mỗi cluster một heatmap, rack vẽ dọc kiểu rắn lượn; tên rack sort theo data center, cluster, dãy nên lỗi chung hiện thành mảng.
- Server gom stat, browser tô màu bằng JavaScript và vẽ SVG. Một màn hình 30 inch chứa khoảng 10.000 host, hơn 30 stat mỗi host, cập nhật sau vài giây tới vài phút.
- Config chuyển sang file text có revision control; số team dùng tăng hơn gấp đôi.

## Vì sao
- Heatmap chung có sẵn chỉ hiện dải giá trị của một stat và không biết thế nào là tốt hay xấu. Claspin gộp nhiều stat thành một màu theo threshold, nên người không chuyên cũng thấy host hay rack có vấn đề và thấy khi pattern đổi.
- Bài không nêu cách chọn threshold hay tỉ lệ báo nhầm.

## Bài học cho SWE
- Khi kinh nghiệm troubleshooting chỉ nằm trong đầu vài người thì mã hoá nó thành threshold trong công cụ, vì hàng nghìn chart thô không cho người khác biết chỗ nào đáng lo.
- Khi lỗi thường gom theo rack hay cluster thì sắp layout theo topology vật lý, vì lỗi chung một tầng sẽ hiện thành một mảng màu.

## Liên quan
- [[observability-va-monitoring]] · [[cache-va-invalidation]]
- [[meta-2016-netnorad]] · [[meta-2011-fbar-tu-sua-loi]]
