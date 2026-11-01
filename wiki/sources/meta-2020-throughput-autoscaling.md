---
type: "source"
company: "Meta"
year: 2020
year_note: "Ngày đăng 2020-09-14 (trong URL); bài nói đã autoscale web tier khoảng một đến hai năm. Lấy cho dòng thời gian của Meta (đợt 61)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2020/09/14/networking-traffic/throughput-autoscaling/"
tags: "Autoscaling, Throughput, Web tier, Capacity planning, Disaster demand, Load test, Taiji, Watchdog, Elastic compute"
concepts: ["load-test-va-capacity", "chi-phi-ha-tang", "do-tin-cay-va-multi-region"]
fulltext: true
---
# Throughput autoscaling: Dynamic sizing for Facebook.com (2020)

**[[meta]] · 2020 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2020/09/14/networking-traffic/throughput-autoscaling/)

> Số liệu và nhận định là "theo Facebook", năm 2020.

## Bối cảnh
- Web tier xử lý HTTP request của Facebook trên nhiều region. Load balancer toàn cầu Taiji giữ tải các region gần nhau nên mọi region cùng có giờ cao điểm và thấp điểm.
- Trước đây web tier được định cỡ tĩnh và bằng tay: đủ cho đỉnh cuối chu kỳ capacity planning, cộng DR buffer để chịu mất region lớn nhất, cộng buffer an toàn dày vì thêm máy chậm. Phần lớn thời gian số máy đó thừa.

## Thay đổi chính
- **Định cỡ theo throughput, không theo utilization:** throughput (QPS, hay số phần tử được xếp hạng mỗi giây với service ML) là lượng việc tuyệt đối, không đổi khi thêm bớt server, nên tính được số máy cho cả tải chưa từng gặp.
- **Disaster demand:** ML model học tính mùa vụ của demand từng region để dự đoán, đối chiếu với số đo thực, cộng thay đổi đã biết trước (ra tính năng, lễ, chuyển traffic, thêm/bớt phần cứng). Sau đó mô phỏng mất region lớn nhất: Taiji chia traffic của nó cho các region còn lại theo kích thước.
- **Supply đo bằng load test thật:** hằng ngày dồn dần traffic production vào vài host đích, lùi lại khi host xuống cấp, ghi throughput tối đa an toàn theo từng region và loại phần cứng, rồi cộng lên thành supply cả region. Số máy = demand chia throughput mỗi máy.
- **Lớp an toàn:**
  - luôn chạy song song thuật toán reactive (demand hiện tại cộng một ít buffer) và lấy kích thước lớn hơn;
  - một watchdog đơn giản, ít dependency, không dùng chung code với autoscaler: mất heartbeat quá lâu thì đưa capacity về mức an toàn (thường là max của bảy ngày gần nhất);
  - input kém tin cậy thì autoscale dừng;
  - health check của service và traffic giữa region trong lúc resize, có gì lạ thì trả về kích thước cũ;
  - giảm theo bước nhỏ, ví dụ tối đa 5% trong 15 phút, để alert kịp phát hiện.
- Máy rảnh ngoài giờ cao điểm vào pool elastic compute, dùng cho job async và training ML.

## Vì sao
- Web tier lớn và chênh lệch cao điểm/thấp điểm lớn, nên trả lại máy ngoài giờ cao điểm giải phóng nhiều server. Mô hình được kiểm bằng từng bước (so dự đoán demand với thực tế, chú ý khi dự đoán thấp) và bằng disaster drill cắt hẳn một region.
- QPS không phải lúc nào cũng là metric tốt: request News Feed và request mở một post tốn công khác nhau.

## Bài học cho SWE
- Chọn metric đo đúng lượng việc trước khi tự động hoá việc định cỡ; utilization tự thay đổi khi số máy đổi.
- Mỗi cơ chế tự động cần một lối lùi đơn giản và độc lập với chính nó.

## Liên quan
- [[load-test-va-capacity]] · [[chi-phi-ha-tang]] · [[do-tin-cay-va-multi-region]]
- [[meta-2019-twine]] · [[meta-2020-turbine]]
