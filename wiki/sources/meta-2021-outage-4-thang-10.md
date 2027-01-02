---
type: "source"
company: "Meta"
year: 2021
year_note: "Ngày đăng 2021-10-05 (trong URL), sau outage ngày 4/10/2021. Bài ngoài sheet; bản tin ngắn cùng ngày 4/10 đã bỏ (xem mapping `skipped`)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/"
tags: "Outage 4/10/2021, Backbone, BGP, DNS, Audit tool bug, Out-of-band access, Storm drill, Power surge"
concepts: ["su-co-va-postmortem", "do-tin-cay-va-multi-region", "kiem-thu-do-tin-cay", "dns-va-network"]
fulltext: true
---
# More details about the October 4 outage (2021)

**[[meta]] · 2021 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/)

> Bài tường thuật của Facebook, ít chi tiết kỹ thuật về lệnh cụ thể; nhận định ghi "theo Facebook".

## Bối cảnh
- Backbone network nối mọi data center của Facebook; kỹ sư thường gỡ một phần backbone để bảo trì.

## Thay đổi chính
- Một lệnh bảo trì chạy để đánh giá capacity backbone toàn cầu đã **cắt mọi kết nối backbone**, tách các data center khỏi nhau và khỏi internet. Tool audit lệnh có bug nên không chặn được.
- DNS server của Facebook tự rút BGP advertisement khi không nói chuyện được với data center (dấu hiệu network hỏng). Backbone mất hết nên mọi nơi cùng rút: DNS còn chạy nhưng cả internet không tìm thấy server.
- Khắc phục chậm: công cụ nội bộ chết theo DNS, out-of-band access hỏng, phải cử người tới data center vốn được thiết kế khó vào và khó sửa router.
- Bật lại không được ồ ạt: data center tụt hàng chục megawatt, bật dồn có thể làm hỏng điện và cache. Các "storm drill" (tắt hẳn một service, data center hay region) giúp họ bật lại từ từ mà không gây incident mới.

## Vì sao
- Theo Facebook, bảo mật chặt làm khôi phục chậm là đánh đổi chấp nhận được; họ sẽ tăng drill, kể cả kịch bản mất cả backbone vốn chưa từng mô phỏng.

## Bài học cho SWE
- Công cụ chẩn đoán và đường vào khẩn cấp không được phụ thuộc vào chính hệ thống đang hỏng (DNS, network chính).
- Cơ chế "tự rút khỏi network khi tự thấy không khoẻ" có thể biến một lỗi cục bộ thành mất toàn cục khi mọi nút cùng kết luận như nhau.
- Kiểm tra lệnh phá huỷ (audit) cũng là code cần test; và bật lại sau incident cần ramp-up có kiểm soát.

## Liên quan
- [[dns-va-network]]
- [[su-co-va-postmortem]] · [[do-tin-cay-va-multi-region]] · [[kiem-thu-do-tin-cay]]
- [[meta-2010-outage-config-error]] (outage 2010) · [[meta-2014-link-imbalance-metastable]] (network metastable, 2014)
