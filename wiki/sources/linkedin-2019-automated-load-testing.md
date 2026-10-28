---
type: "source"
company: "LinkedIn"
year: 2019
year_note: "Năm theo URL (/blog/2019/); Wayback sớm nhất 2020-09-22; bài nhắc kế hoạch lên Azure (công bố 7/2019). Mốc 2013 (multi-DC, TrafficShift) theo bài. Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.linkedin.com/blog/2019/eliminating-toil-with-fully-automated-load-testing"
tags: "Load test in production, TrafficShift, Stickyrouting, PoP, GeoDNS, ATS, bucket offline, target QPS, high/low watermark, staged ramp, metric delay, pause/terminate, toil"
concepts: ["load-test-va-capacity", "do-tin-cay-va-multi-region", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# Eliminating toil with fully automated load testing

**[[linkedin]] · 2019 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.linkedin.com/blog/2019/eliminating-toil-with-fully-automated-load-testing)

## Bối cảnh
- Năm 2013 LinkedIn chạy nhiều data center và dựng **TrafficShift** để chuyển traffic thật giữa các DC khi có incident.
- **Định tuyến:** member vào PoP qua GeoDNS (PoP là IPVS + Apache Traffic Server). **Stickyrouting** gán mỗi member một DC chính và một DC phụ bằng job Hadoop định kỳ (theo khoảng cách và capacity từng DC); cookie do ATS đặt chỉ ra *bucket* trong DC.
- **Load test hằng ngày bằng traffic thật:** đánh dấu bucket ở các DC khác là offline để dồn traffic vào DC cần test, tìm QPS tối đa DC đó chịu được. Làm tay: kỹ sư chọn số bucket mỗi bước, khoảng chờ, thời lượng, vừa xem dashboard vừa canh kênh chat, mất **2–3 giờ mỗi ngày** và căng thẳng.

## Thay đổi chính
- **Ba giai đoạn tự động:** ramp nhanh tới 75% QPS mục tiêu, rồi 90% (có nghỉ để monitoring kịp báo), sau đó tiến từ từ trong cửa sổ giữa **low watermark và high watermark** quanh mục tiêu bằng hai hàm bước tăng/giảm số bucket.
- **Trễ của pipeline metric** làm quyết định dựa trên số cũ; không sửa được ở nguồn nên họ query pipeline dày hơn để có số sát nhất.
- Nút **pause** (để xem một alert hay lời phàn nàn của chủ service) và **terminate** bất cứ lúc nào.

## Vì sao
- Load test hằng ngày là cách biết DC có chịu được nếu phải gánh traffic của DC khác; làm tay tốn công và dễ sai trên traffic thật.

## Bài học cho SWE
- Cơ chế failover giữa DC cũng là công cụ load test: dồn traffic thật vào một DC để đo trần.
- Tự động hoá việc điều khiển theo metric phải tính cả latency của chính metric.
- Luôn có nút dừng tay trong quy trình tự động chạy trên production.

## Liên quan
- [[linkedin-2021-capacity-analyzer]] (khi load test bắt đầu trượt) · [[linkedin-2015-brief-history-scaling]] (multi-DC, ghim member vào DC)
- [[load-test-va-capacity]] · [[do-tin-cay-va-multi-region]] · [[tu-dong-hoa-van-hanh]]
