---
type: concept
name: Observability và monitoring
sources: [salesforce-2017-log-pipeline, trivago-2018-tach-monitoring-monolith, miro-2020-prometheus-ha, railway-2022-logs-v2, meta-2025-drp-root-cause, airbnb-2026-monitoring-reliably, upstash-2026-uptime-monitoring]
---
# Observability và monitoring

## Bài toán
Lúc đầu, monitoring là vài dashboard và một công cụ cài sẵn; log đọc thẳng từ máy. Khi hệ lớn lên, chính hệ quan sát thành một hệ phân tán có bài toán riêng:
- **Dữ liệu quan sát lớn và tăng nhanh** (log gấp đôi mỗi năm, traffic telemetry lớn hơn traffic nghiệp vụ nhiều bậc): phải có pipeline, phân tầng lưu trữ, và đo xem pipeline có làm mất dữ liệu không.
- **Hệ quan sát phải sống khi hệ được quan sát chết**: nếu chạy chung hạ tầng, nó tắt đúng lúc cần nhất.
- **Ai giám sát người giám sát**, mà không thành hồi quy vô hạn?
- Có dữ liệu rồi thì **biến nó thành chẩn đoán** nhanh thế nào khi alert bắn?

Trang này nói về **hạ tầng quan sát** (metric, log, alert, giám sát từ bên ngoài, chẩn đoán tự động). Quy trình trực và vai trò khi có sự cố nằm ở [[xu-ly-su-co-va-on-call]]; bài học từ từng sự cố nằm ở [[su-co-va-postmortem]].

## Diễn tiến theo thời gian
- **2015→2017 · Salesforce:** pipeline log mới (Logstash → Kafka mỗi data center → MirrorMaker → Kafka tổng → Camus → HDFS) cho lượng log tăng khoảng 100%/năm. Đo độ đầy đủ đầu-cuối: 12/2016 chỉ khoảng 25%, rồi 99,999% (7/2017) và 99,99999% (9/2017) sau khi **đo toàn fleet thay vì lấy mẫu**, at-least-once, id duy nhất trên từng bản ghi để khử trùng, sửa giới hạn batch không nhất quán. [[salesforce-2017-log-pipeline]]
- **2018 · trivago:** công cụ PHP nguyên khối kéo metric từ API của CDN được tách thành các exporter Go cho Prometheus; API hay timeout thì đẩy qua Pushgateway thay vì chờ scrape. [[trivago-2018-tach-monitoring-monolith]]
- **2020 · Miro:** HA cho Prometheus bằng **hai bản giống hệt** cùng scrape, Alertmanager cluster khử trùng alert, PushGateway active/passive sau DNS; chia nhiều nhóm Prometheus nhỏ theo phần hạ tầng. Lưu dài hạn tách sang VictoriaMetrics (insert/select stateless, storage trên đĩa cloud rẻ, khử trùng metric từ hai bản). [[miro-2020-prometheus-ha]]
- **2022 · Railway:** log của hơn 500.000 deployment trước đọc thẳng từ Docker bằng polling mỗi 2 giây, đè lên daemon giữ deployment chạy. Chuyển sang Vector trên mỗi node → Vector trung tâm, hai tầng lưu (filesystem vài giờ cho stream, GCS cho lâu dài), đọc bằng stream. [[railway-2022-logs-v2]]
- **2025 · Meta:** DrP, nền tảng viết **playbook điều tra thành code** (analyzer), tự chạy khi alert bắn, có backtest trong code review; theo Meta hơn 300 team, khoảng 2.000 analyzer, 50.000 lần phân tích/ngày, MTTR giảm 20–80%. [[meta-2025-drp-root-cause]]
- **2026 · Airbnb:** gỡ **phụ thuộc vòng** của metrics platform: cluster Kubernetes riêng (vẫn do team Cloud vận hành), tầng ingress Envoy riêng thay vì đi qua service mesh Istio, meta-monitoring bằng Prometheus khác AZ, và **dead man's switch** qua SNS + CloudWatch cho tầng cuối. [[airbnb-2026-monitoring-reliably]]
- **2026 · Upstash:** giám sát **từ bên ngoài**, mỗi replica một check mỗi phút từ 18 điểm, định nghĩa bằng Terraform; benchmark latency ở cụm riêng làm đường page thứ hai; QStash kiểm bằng message thật tới heartbeat. [[upstash-2026-uptime-monitoring]]

## Các lựa chọn và đánh đổi
| Câu hỏi | Lựa chọn | Ví dụ | Đánh đổi |
|---|---|---|---|
| Chạy hệ quan sát ở đâu | Chung hạ tầng với hệ được quan sát | Airbnb trước khi sửa | Rẻ, ít việc; tắt đúng lúc hạ tầng chung hỏng |
| | Cluster riêng nhưng vẫn do team nền tảng vận hành | Airbnb 2026 | Bớt miền lỗi chung, ít việc vận hành; vẫn chung team và quy trình thay đổi |
| | Ngoài hẳn hạ tầng của mình (SaaS, cloud khác) | Upstash (Checkly), Airbnb (SNS/CloudWatch cho dead man's switch) | Độc lập thật; thêm nhà cung cấp, cấu hình phải giữ đồng bộ (monitoring as code) |
| HA cho metric | Hai bản giống hệt + khử trùng phía sau | Miro 2020 | Đơn giản, không cần đồng thuận; gấp đôi lượng metric |
| Lưu metric/log lâu | Một tầng | Prometheus mặc định | Đơn giản; đĩa nhanh đắt khi giữ lâu |
| | Nóng ngắn hạn + lạnh dài hạn | Miro (VictoriaMetrics), Railway (filesystem + GCS) | Rẻ hơn nhiều; thêm một hệ, truy vấn hai nơi |
| Kéo hay đẩy | Pull (scrape) | Prometheus | Biết ngay mục tiêu nào chết; nguồn chậm hay timeout thì mất mẫu |
| | Push | trivago (Pushgateway), Salesforce (Logstash → Kafka) | Hợp nguồn ngắn hạn hoặc không ổn định; cần điểm nhận HA |
| Đo pipeline có mất dữ liệu không | Lấy mẫu | Salesforce 12/2016 | Rẻ; dao động lớn, không kết luận được |
| | Đếm toàn bộ ở từng chặng | Salesforce từ 3/2017 | Khoanh được chặng mất; phải định danh từng bản ghi |
| Từ alert tới chẩn đoán | Playbook bằng chữ, người chạy tay | Đa số | Linh hoạt; cũ dần, chậm |
| | Playbook thành code, tự chạy khi alert bắn | Meta DrP | Nhanh, nhất quán, test được; phải đầu tư nền tảng và SDK |

## Quy tắc rút ra
1. Hệ quan sát phải **tin cậy hơn hệ nó quan sát**; vẽ đồ thị phụ thuộc của chính nó và gỡ mọi phần chung với hệ được quan sát ở những tầng quan trọng (compute, mạng). [[airbnb-2026-monitoring-reliably]]
2. Tầng giám sát cuối cùng nên dựa vào **tín hiệu phải luôn có** (dead man's switch, heartbeat): im lặng là cảnh báo, nên không cần thêm một tầng giám sát nữa. [[airbnb-2026-monitoring-reliably]] [[upstash-2026-uptime-monitoring]]
3. Với pipeline log/metric, **độ đầy đủ đầu-cuối là tiêu chí nghiệm thu**, đo trên toàn bộ chứ không lấy mẫu, đếm ở từng chặng để khoanh vùng. [[salesforce-2017-log-pipeline]]
4. Tách dữ liệu nóng ngắn hạn khỏi dữ liệu lạnh dài hạn: phần lớn điều tra chỉ cần vài ngày gần nhất. [[miro-2020-prometheus-ha]] [[railway-2022-logs-v2]]
5. Đường đọc của observability (xem log) không được đè lên thành phần giữ hệ chạy. [[railway-2022-logs-v2]]
6. HA cho metric có thể rất đơn giản (hai bản giống hệt, khử trùng ở sau); đồng thuận là thừa với dữ liệu chịu được trùng. [[miro-2020-prometheus-ha]]
7. Giám sát từ góc nhìn khách hàng và từng bản sao, vì failover tự động che mất việc mất bản sao. [[upstash-2026-uptime-monitoring]]
8. Lưu lại câu hỏi chẩn đoán đúng dưới dạng code chạy tự động khi alert bắn; đó là cách biến dữ liệu quan sát thành MTTR thấp hơn. [[meta-2025-drp-root-cause]]

## Câu hỏi mở
- Chưa có nguồn nào kể **chi phí** của observability ở quy mô lớn (tỉ lệ so với hạ tầng sản phẩm) và cách cắt giảm (sampling, giảm cardinality). Airbnb 2026 chỉ nói telemetry lớn hơn traffic nghiệp vụ nhiều bậc.
- Tracing phân tán (ngoài log và metric) chưa có nguồn riêng; Grammarly 2023 chỉ nhắc có dùng ([[grammarly-2023-billing-platform]]).
- Các nguồn đều là tự kể; chưa có số liệu MTTR trước-sau khi tách hệ quan sát (Airbnb) hay số liệu độc lập cho mức giảm MTTR của DrP (Meta).
- Liên hệ: [[xu-ly-su-co-va-on-call]] (alert định tuyến tới ai, quy trình sau khi alert bắn), [[do-tin-cay-va-multi-region]] (phụ thuộc vòng và miền lỗi chung), [[tu-dong-hoa-van-hanh]] (chẩn đoán và khắc phục tự động).
