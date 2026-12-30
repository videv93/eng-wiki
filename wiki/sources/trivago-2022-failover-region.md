---
type: "source"
company: "trivago"
year: 2022
year_note: "Bài đăng 10/6/2022 theo URL."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://tech.trivago.com/post/2022-06-10-how-to-survive-a-regional-outage"
tags: "Regional failover, Global load balancer, Istio, Load test"
concepts: ["do-tin-cay-va-multi-region", "load-test-va-capacity", "load-shedding-va-backpressure"]
fulltext: true
---
# Tắt thử một region: tắt thì ổn, bật lại mới nguy hiểm (trivago, 2022)

**[[trivago]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://tech.trivago.com/post/2022-06-10-how-to-survive-a-regional-outage)

> Số liệu là theo trivago, 2022.

## Bối cảnh
trivago từng gắn mỗi locale với một data center: vào trivago.de là về Đức dù đang ở đâu. Năm 2015 họ thử bỏ ràng buộc này và thất bại, vì quá nhiều hệ dựa vào nó. Cuối 2020, backend đã thành microservices trên GKE và dữ liệu đi qua Kafka thay cho MySQL replication, nên họ làm lại.

## Chuyển sang định tuyến toàn cầu
1. Bỏ phần logic còn dựa vào shard theo locale.
2. Nâng trần dung lượng để region nào cũng gánh được như nhau.
3. Dựng một global load balancer **song song** với các load balancer cũ.
4. Akamai chia traffic theo tỉ lệ. Một header đi cùng request xuống tới từng service, để cả nội bộ mesh cũng đi đúng kiểu định tuyến.

Phần lớn locale gần như không đổi. Ở vài locale nằm giữa hai region, tới 47% người dùng được chia sang region khác.

## Diễn tập mất region
Mùa hè 2021, họ scale ingress của một region về 0. Trong vài giây, traffic sang region gần nhất. Hai điều bất ngờ đến sau:
- **Bật lại** thì toàn bộ traffic dồn về cùng lúc, thành một load test ngoài ý muốn.
- Region nhận thay đang là ban đêm, tải tăng đột ngột lan sang **đối tác** mà trivago gọi để hỏi giá. Server của một đối tác không chịu nổi.

## Sửa
Những lần sau họ chọn region ít traffic hơn. Họ cũng bắt đầu làm rate limiting theo **tốc độ tăng**: ngưỡng nới dần theo cửa sổ thời gian, để hạ tầng kịp scale.

Bài không nêu chi phí của phần dung lượng dư.

## Bài học cho SWE
- Khi diễn tập failover thì lên kế hoạch cho cả lúc chuyển về (vì traffic quay lại cùng lúc và rất nhanh).
- Khi tải của mình kéo theo tải của bên khác thì cho tải tăng từ từ (vì họ không biết có diễn tập).

## Liên quan
- [[do-tin-cay-va-multi-region]] · [[load-test-va-capacity]] · [[load-shedding-va-backpressure]]
- [[netflix-2013-active-active-multi-region]] · [[trivago-2024-image-migration-gcp]]
