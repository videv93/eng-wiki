---
type: "source"
company: "Meta"
year: 2011
year_note: "Ngày đăng 2011-05-16 (trong URL); Prineville nhận traffic production vài tháng sau khi có máy đầu 2011. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 62)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2011/05/16/core-infra/how-project-triforce-prepared-our-software-stack-for-prineville/"
tags: "Project Triforce, Third region, Prineville, Simulated region, Kobold, Cluster turn-up, Flashcache, Hidden assumptions"
concepts: ["do-tin-cay-va-multi-region", "kiem-thu-do-tin-cay", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# How Project Triforce Prepared our Software Stack for Prineville (2011)

**[[meta]] · 2011 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2011/05/16/core-infra/how-project-triforce-prepared-our-software-stack-for-prineville/)

> Số liệu là "theo Facebook", năm 2011.

## Bối cảnh
- Facebook chạy ở California, thêm Virginia năm 2007; năm 2011 mở region thứ ba ở Prineville. Hàng trăm service backend đã được thiết kế cho nhiều region nhưng chưa từng chạy với hơn hai. Giả định "chỉ có hai region" đã len vào hệ thống theo cách khó thấy.
- Cấu hình mới chưa thử: hai instance MySQL trên một máy (nhờ Flashcache, throughput gấp đôi, chi phí storage tier giảm một nửa).

## Thay đổi chính
- **Giả lập region thứ ba trước:** cấu hình lại một cluster production hàng nghìn máy ở Virginia thành "Triforce", chạy traffic thật; latency tới California còn lớn hơn của Prineville nên thử nặng hơn thực tế. Chỉ database là giả lập: replica gần đó được làm cho trông như replica local, để khỏi copy toàn bộ database.
- **Kobold:** bộ công cụ tự động cấu hình và bootstrap cluster, chạy load test và power test không ảnh hưởng user. Hàng chục nghìn server online trong dưới 30 ngày, nhận traffic production trong 60 ngày; bật traffic chỉ cần một người, dưới 10 phút.
- Sau đó Triforce vẫn nhận traffic production để chặn các thay đổi không chạy được với nhiều data center hơn.

## Vì sao
- Thử từng thành phần riêng không bắt được tương tác bất ngờ giữa chúng; phải thử cả hạ tầng trong môi trường giống thật.

## Bài học cho SWE
- Muốn đổi số lượng (region, shard, replica) thì chạy thử với số mới trên traffic thật trước; giả định ngầm về số lượng chỉ lộ ra khi đó.
- Giữ môi trường thử ở lại sau launch để làm cửa chặn regression.

## Liên quan
- [[do-tin-cay-va-multi-region]] · [[kiem-thu-do-tin-cay]] · [[tu-dong-hoa-van-hanh]]
- [[meta-2008-scaling-out-virginia]] · [[meta-2011-data-center-prineville]]
