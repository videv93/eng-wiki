---
type: "source"
company: "Meta"
year: 2014
year_note: "Ngày đăng 2014-08-08 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 63)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2014/08/08/production-engineering/making-facebook-s-software-infrastructure-more-energy-efficient-with-autoscale/"
tags: "Autoscale, Load balancing, Energy efficiency, Active pool, Feedback loop, PI controller, Web cluster, Power saving"
concepts: ["chi-phi-ha-tang", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# Making Facebook's software infrastructure more energy efficient with Autoscale (2014)

**[[meta]] · 2014 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2014/08/08/production-engineering/making-facebook-s-software-infrastructure-more-energy-efficient-with-autoscale/)

> Số liệu là "theo Facebook", năm 2014. Phía phần cứng: [[meta-2011-data-center-prineville]].

## Bối cảnh
- Load balancer của web cluster dùng round-robin đã sửa, nên mọi server nhận gần bằng nhau số request. Lúc tải thấp (quanh nửa đêm) mọi server cùng chạy ở mức CPU thấp.
- Điện năng không tỉ lệ với tải: một loại web server tiêu khoảng 60 W khi rảnh, 130 W ở CPU thấp, chỉ 150 W ở CPU trung bình. Chạy nhiều server ở tải thấp vì thế tốn điện hơn dồn tải vào ít server.

## Thay đổi chính
- **Load balancer chỉ gửi traffic vào một active pool nhỏ hơn pool vật lý**, cỡ sao cho mỗi server active đạt ít nhất CPU trung bình:
1. Controller thu utilization (CPU, request queue) từ mọi server active.
2. Controller tính cỡ active pool tối ưu, gửi cho load balancer.
3. Load balancer chia đều tải trong active pool; lặp lại ở chu kỳ sau.
- **PI controller dựa trên model đo thực nghiệm:** quan hệ CPU–RPS của từng loại server được đo rồi xấp xỉ tuyến tính từng đoạn, tham số chọn bằng phân tích ổn định, để phản ứng nhanh, ít overshoot khi tải tăng hay giảm đột ngột.
- Server ngoài active pool để rảnh hoặc chạy batch.

## Vì sao
- Dồn tải đưa server lên vùng tiêu điện gần phẳng, phần server còn lại được rảnh hẳn. Ở một cluster production, điện giảm 27% quanh nửa đêm và 0% giờ cao điểm; trung bình 24 giờ giảm khoảng 10–15% tùy cluster.
- Trade-off do bài nêu: dồn traffic quá mức có thể ảnh hưởng hiệu năng site, nên controller phải cân giữa tiết kiệm và an toàn.

## Bài học cho SWE
- Khi điện năng hay chi phí của server không tỉ lệ với tải thì dồn tải vào ít máy lúc thấp điểm bằng một feedback loop có model, vì chia đều làm mọi máy chạy ở vùng kém hiệu quả nhất.

## Liên quan
- [[chi-phi-ha-tang]] · [[tu-dong-hoa-van-hanh]]
- [[meta-2020-throughput-autoscaling]] · [[meta-2026-zgateway]]
