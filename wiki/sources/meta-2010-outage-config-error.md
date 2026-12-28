---
type: "source"
company: "Meta"
year: 2010
year_note: "Ngày đăng 2010-09-23 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian incident của Meta."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2010/09/23/uncategorized/more-details-on-today-s-outage/"
tags: "Outage 2010, Config validation, Feedback loop, Cache invalidation, Thundering herd, Database overload"
concepts: ["su-co-va-postmortem", "hot-partition-va-thundering-herd", "feature-flag-va-dynamic-config"]
fulltext: true
---
# More Details on Today's Outage (2010)

**[[meta]] · 2010 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://engineering.fb.com/2010/09/23/uncategorized/more-details-on-today-s-outage/)

## Bối cảnh
- 23/9/2010: site sập khoảng **2,5 giờ**, theo Facebook là outage tệ nhất trong hơn bốn năm.

## Thay đổi chính
- Hệ thống tự kiểm config thay giá trị invalid trong cache bằng giá trị từ persistent store. Lần này chính giá trị trong store bị coi là invalid, nên mọi client cùng "sửa", dồn hàng trăm nghìn query/giây vào một database cluster.
- Client gặp lỗi lại coi là invalid và xoá key cache, nên tải tiếp diễn dù gốc đã sửa: feedback loop.
- Phải cắt hết traffic vào cluster (tắt site) rồi mở dần; hệ tự sửa bị tắt.

## Bài học cho SWE
- "Lỗi thì xoá cache rồi hỏi lại database" biến lỗi nhỏ thành thundering herd (cách gọi của wiki, bài gốc không dùng từ này); cơ chế tự sửa cần giới hạn tải.

## Liên quan
- [[feature-flag-va-dynamic-config]]
- [[su-co-va-postmortem]] · [[hot-partition-va-thundering-herd]]
- [[meta-2022-cache-made-consistent]] (cache bất nhất do nhánh xử lý lỗi, 2022)
