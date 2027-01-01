---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-07-10 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 67)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2024/07/10/production-engineering/tail-utilization-ads-inference-meta/"
tags: "Tail utilization, Ads inference, Load balancing, Power of two choices, ServiceRouter, Shard Manager, Per-model load counter, Memory bandwidth, Predictive scaling"
concepts: ["load-shedding-va-backpressure", "chi-phi-ha-tang", "multi-tenancy-va-co-lap-tenant", "timeout-va-tail-latency"]
fulltext: true
---
# Taming the tail utilization of ads inference at Meta scale (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2024/07/10/production-engineering/tail-utilization-ads-inference-meta/)

> Số liệu là theo Meta, năm 2024.

## Bối cảnh
- Inference service của ads là service sharded qua Shard Manager: mỗi model là một shard, một host chứa replica của nhiều model; ServiceRouter lo service discovery và routing giữa các replica. Model được refresh liên tục bằng snapshot mới và chạy trên nhiều tier phần cứng (pool guaranteed và elastic).
- Tail utilization là mức dùng của 5% server bận nhất. Khi traffic tăng, các server này quá tải và fail trước, nên headroom của cả cluster bị quyết định bởi tail. Capacity lại được thêm đều cho mọi server, và utilization ở tail tăng nhanh hơn tuyến tính theo traffic, nên phải cấp dư dù trung bình vẫn thấp.

## Thay đổi chính
**Tinh chỉnh load balancing:**
1. **ServiceRouter chọn server bằng power of two choices với load lấy bằng polling** trước mỗi request thay vì đọc load header đính trên response (thường đã cũ). Request inference tốn hàng chục millisecond trở lên nên hop thêm gần như không đáng kể.
2. **Shard Manager chỉnh placement** (load band, threshold, tần suất cân bằng); việc này còn làm lộ ra spike ở tail trước đó bị che.

**Thay đổi ở system:**
3. **Memory bandwidth thành resource khi đặt replica.** Spike CPU khi replica mới nhận traffic hoá ra là CPU stall: memory latency tăng theo hàm mũ từ khoảng 65–70% utilization.
4. **Load counter theo từng model** thay cho counter cả host. Counter "outstanding examples CPU" ước tính tổng CPU time của request đang chạy, chia theo số core. Counter mới được rollout dần ở client để tránh spike lúc phân phối load đổi đột ngột.
5. **Snapshot transition budget**: chỉ chuyển snapshot khi utilization dưới ngưỡng, và scale down snapshot cũ nhanh.
6. **Cân bằng giữa các tier**: tính theo compute capacity của host thay vì số host, thêm feedback controller nhỏ chỉnh tỉ lệ traffic giữa tier; thêm predictive replica estimation dự báo usage trước tới hai giờ.

## Vì sao
- Load header cũ làm load balancing thực chất là ngẫu nhiên với service có nhiều client; polling cho load mới nên né được host đang nặng. CPU utilization không dùng được làm counter vì là số gộp theo thời gian và không tính task đang chờ I/O.
- ReplicaEstimator và Shard Manager đều giả định các replica của một model làm lượng việc như nhau. Counter theo host trộn request của nhiều model trên host multi-tenant, nên hai host chạy cùng model có thể báo load rất khác, phá giả định đó; counter theo model làm cả ba component nhìn cùng một thứ.
- Shard Manager scale theo kiểu phản ứng: lỗi tăng trong lúc replica mới chưa sẵn sàng, rồi lại cấp dư vì phản ứng với nhu cầu CPU đã phình. Dự báo trước giảm lỗi lúc cao điểm.
- Kết quả: hấp thụ thêm tới 35% load không cần thêm capacity, timeout error giảm hai phần ba, latency p99 giảm một nửa.
- Cái giá theo bài: transition budget đổi failure rate lấy snapshot staleness; model ít load có counter bằng 0 nên routing gần như ngẫu nhiên.

## Bài học cho SWE
- Khi một host chạy nhiều tenant, báo load theo từng tenant cho load balancer và scheduler, vì load gộp theo host làm các replica của cùng một tenant trông khác nhau.
- Khi request đủ đắt, poll load ngay trước khi dispatch thay vì dùng load đính trên response, vì load cũ biến power of two choices thành chọn ngẫu nhiên.
- Khi CPU tăng mà không rõ lý do, đo stall cycle và memory latency trước khi thêm core, vì memory bandwidth có thể là resource thật đang cạn.

## Liên quan
- [[timeout-va-tail-latency]]
- [[load-shedding-va-backpressure]] · [[chi-phi-ha-tang]] · [[multi-tenancy-va-co-lap-tenant]]
- [[meta-2020-shard-manager]] · [[meta-2020-throughput-autoscaling]] · [[meta-2024-ml-prediction-robustness]]
