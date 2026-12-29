---
type: "source"
company: "Netflix"
year: 2012
year_note: "Incident ngày 22/10/2012; bài đăng lần đầu 29/10/2012."
stage: "2. Tăng trưởng"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://medium.com/netflix-techblog/post-mortem-of-october-22-2012-aws-degradation-efcee3ab40d5"
tags: "AWS, Availability Zone, Zone evacuation, Cassandra, Simian Army"
concepts: ["su-co-va-postmortem", "do-tin-cay-va-multi-region"]
fulltext: true
---
# Rút cả một zone trong 20 phút vì đã diễn tập (Netflix, 2012)

**[[netflix]] · 2012 · 2. Tăng trưởng · Độ khó: Dễ** — [bài gốc](https://medium.com/netflix-techblog/post-mortem-of-october-22-2012-aws-degradation-efcee3ab40d5)

> Mô tả là theo Netflix, 2012.

## Bối cảnh
Dịch vụ EBS của AWS suy giảm trong một Availability Zone và kéo nhiều website lớn xuống hàng giờ. Netflix không dùng EBS để giữ dữ liệu bền, nên ban đầu chưa bị gì.

## Điều gì xảy ra
1. Khoảng 11:00, một số khách gặp lỗi chập chờn; client tự chịu được nên ít người để ý.
2. 11:15, Netflix mở alert nội bộ. Triệu chứng trông như lỗi network nên lúc đầu bị rối.
3. Khi khoanh được về một zone, họ rút hết traffic khỏi zone đó. Việc này mất **20 phút** và mọi khách trở lại bình thường.

## Vì sao rút được nhanh
- Mọi app chạy ở ba zone và chịu được mất instance.
- Cassandra giữ ba bản, mỗi zone một bản, nên tự đi vòng qua zone hỏng.
- Asgard cho chủ service rút zone bằng vài cú bấm.
- Rút zone là bài **đã diễn tập**, nên quyết định rất dễ.

## Chỗ chưa tốt
Netflix thấy mình mở alert muộn, và muốn gộp việc rút zone thành một nút bấm.

Bài không nêu số khách bị ảnh hưởng hay chi phí của dung lượng dự phòng.

## Bài học cho SWE
- Khi lỗi mơ hồ nhưng gói trong một zone thì rút zone trước, tìm nguyên nhân sau (vì cách này không cần hiểu lỗi).
- Khi muốn dám dùng một thao tác khôi phục thì diễn tập nó thường xuyên (vì trong incident người ta chỉ dám làm việc đã quen).

## Liên quan
- [[su-co-va-postmortem]] · [[do-tin-cay-va-multi-region]]
- [[netflix-2011-bai-hoc-aws-outage]] (lần trước rút zone còn chậm) · [[netflix-2012-su-co-dem-giang-sinh]] (hai tháng sau)
