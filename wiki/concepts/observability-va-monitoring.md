---
type: concept
name: Observability và monitoring
sources: [salesforce-2017-log-pipeline, trivago-2018-tach-monitoring-monolith, miro-2020-prometheus-ha, railway-2022-logs-v2, meta-2025-drp-root-cause, airbnb-2026-monitoring-reliably, upstash-2026-uptime-monitoring, linkedin-2019-data-pipeline-monitoring, meta-2021-pcie-faults, achievers-2022-observability-phan-2, anthropic-2025-postmortem-ba-su-co, clickhouse-2025-observability-100pb, ebay-2026-minerva-observability, dream11-2019-realtime-analytics-alerting, salesforce-2019-monitoring-microservices, prometheus-2019-remote-read-streaming, warpstream-2025-grafana-labs-kien-truc, prometheus-2026-uncached-io, prometheus-2026-composite-samples, scylladb-2026-integrated-gauges-io, scylladb-2026-bigger-instances-khong-scale]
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
- **2019 · LinkedIn:** giám sát ingest vào Hadoop từ **trạng thái pass/fail của job** sang sự kiện theo từng bước (Gobblin) và chỉ số theo dataset: **ingestion lag**, **data loss** theo mapper, **data availability** (cách nhanh đếm từ Kafka audit, cách chậm mà chính xác bằng consumption test). Mở đầu bằng một lỗi bootstrap job vẫn báo thành công, 1,5 ngày sau mới lộ, gần hai tuần mới đuổi kịp. [[linkedin-2019-data-pipeline-monitoring]]
- **2019 · Dream11:** alert theo chỉ số kinh doanh gần thời gian thực (contest đầy trên 90%, cổng thanh toán sập, traffic lạ) bằng ElastAlert trên Elasticsearch, với luật tần suất, spike, **flatline** (quá ít sự kiện), giá trị mới; chính pipeline được giám sát độ trễ đầu-cuối (dưới 2 phút trong IPL). [[dream11-2019-realtime-analytics-alerting]]
- **2019 · Salesforce:** sản phẩm ghép từ nhiều microservice: định nghĩa khả dụng **từ trên xuống** (khách kết nối được, chức năng chính chạy), đo luồng đồng bộ bằng percentile latency + tín hiệu concurrency tăng mà rate không tăng, luồng ETL bằng **synthetic job** chạy định kỳ; mỗi instance tự đo outbound/inbound (service mesh cho sẵn); số liệu theo job (cardinality cao) để trong log, không vào kho metric; trace theo request và theo bản ghi qua các pha ETL. [[salesforce-2019-monitoring-microservices]]
- **2019 · Prometheus:** remote read (Thanos đọc từ Prometheus) từng gom cả kết quả chưa nén vào bộ nhớ: 8 giờ × 10.000 series tốn tới 2,5 GB mỗi bên. Bản 2.13 stream frame khoảng 1 MB chứa chính chunk nén của TSDB: bộ nhớ khoảng 50 MB/request không đổi, latency giảm khoảng 2,5 lần. [[prometheus-2019-remote-read-streaming]]
- **2020 · Miro:** HA cho Prometheus bằng **hai bản giống hệt** cùng scrape, Alertmanager cluster khử trùng alert, PushGateway active/passive sau DNS; chia nhiều nhóm Prometheus nhỏ theo phần hạ tầng. Lưu dài hạn tách sang VictoriaMetrics (insert/select stateless, storage trên đĩa cloud rẻ, khử trùng metric từ hai bản). [[miro-2020-prometheus-ha]]
- **2021 · Meta:** với phần cứng, lỗi "đã tự sửa" vẫn là tín hiệu: dịch vụ parse dmesg/SEL ghi **tốc độ lỗi corrected** theo cửa sổ 10 phút tới 1 ngày; ngưỡng xác định bằng tương quan với stall hệ thống trong Scuba; dữ liệu sửa chữa gom lại chỉ ra một bản firmware lỗi của một nhà cung cấp. [[meta-2021-pcie-faults]]
- **2022 · Railway:** log của hơn 500.000 deployment trước đọc thẳng từ Docker bằng polling mỗi 2 giây, đè lên daemon giữ deployment chạy. Chuyển sang Vector trên mỗi node → Vector trung tâm, hai tầng lưu (filesystem vài giờ cho stream, GCS cho lâu dài), đọc bằng stream. [[railway-2022-logs-v2]]
- **2022 · Achievers:** khi engineer bắt đầu tự sở hữu service, SRE sinh sẵn **dashboard và alert mặc định** theo golden signals cho mọi service từ metric Istio; chỉ gửi metric được chọn lên New Relic, phần còn lại giữ ở Prometheus trong cluster để tiết kiệm. Metric tầng mesh bắt được lỗi 503 do tắt không êm mà APM bỏ sót. [[achievers-2022-observability-phan-2]]
- **2025 · Meta:** DrP, nền tảng viết **playbook điều tra thành code** (analyzer), tự chạy khi alert bắn, có backtest trong code review; theo Meta hơn 300 team, khoảng 2.000 analyzer, 50.000 lần phân tích/ngày, MTTR giảm 20–80%. [[meta-2025-drp-root-cause]]
- **2025 · Anthropic:** với lỗi biểu hiện bằng **chất lượng đầu ra giảm** (không phải 5xx), metric hạ tầng không đủ; thêm eval chất lượng chạy liên tục trên hệ production thật và coi phản hồi người dùng (`/bug`, thumbs down) là tín hiệu giám sát chính thức. [[anthropic-2025-postmortem-ba-su-co]]
- **2025 · ClickHouse:** LogHouse (log nội bộ) từ 19 PiB lên hơn 100 PB chưa nén. OpenTelemetry collector tốn hơn 800 core cho 2 triệu log/giây và **rơi log ở edge** khi spike; thay nguồn lớn nhất bằng **SysEx**, scraper pull system tables theo cửa sổ trễ 5 phút, chép byte nguyên bản: 70 core cho 37 triệu log/giây (theo ClickHouse). OTel vẫn giữ cho lúc service crash-loop, chỉ thu info trở lên. Chuyển sang wide event, tổng hợp lúc truy vấn. [[clickhouse-2025-observability-100pb]]
- **2025 · Grafana Labs (qua WarpStream):** ingester của Mimir (TSDB tương thích Prometheus, đã tới 1 tỷ active series) vừa ghi vừa phục vụ query, giữ WAL cục bộ, nên query nặng làm nhiễu ghi. Thiết kế lại đặt Kafka giữa đường ghi và đường đọc; Grafana Cloud dùng WarpStream để chạy đa AZ không tốn phí mạng giữa AZ. [[warpstream-2025-grafana-labs-kien-truc]]
- **2026 · Airbnb:** gỡ **phụ thuộc vòng** của metrics platform: cluster Kubernetes riêng (vẫn do team Cloud vận hành), tầng ingress Envoy riêng thay vì đi qua service mesh Istio, meta-monitoring bằng Prometheus khác AZ, và **dead man's switch** qua SNS + CloudWatch cho tầng cuối. [[airbnb-2026-monitoring-reliably]]
- **2026 · Upstash:** giám sát **từ bên ngoài**, mỗi replica một check mỗi phút từ 18 điểm, định nghĩa bằng Terraform; benchmark latency ở cụm riêng làm đường page thứ hai; QStash kiểm bằng message thật tới heartbeat. [[upstash-2026-uptime-monitoring]]
- **2026 · eBay:** Minerva giám sát hệ tính phí theo chỉ số kinh doanh: service tính phí chỉ đặt định danh vào **hàng đợi cục bộ có giới hạn** (quá hạn thì bỏ kiểu ring buffer), enrich bất đồng bộ từ read database, lưu ClickHouse, rồi module chạy query theo lịch, xử lý use case (độ lệch phí theo site/giờ, kết hợp khuyến mãi) và định tuyến alert tới PagerDuty, email hay Slack theo mức độ. [[ebay-2026-minerva-observability]]
- **2026 · Prometheus:** ghi chunk lúc compaction bằng direct I/O (feature flag `use-uncached-io`) để dữ liệu ít đọc lại không chiếm page cache; page cache giảm 20–50%, bộ nhớ của container dễ hiểu hơn (tránh nhầm giữa các metric bộ nhớ dẫn tới OOMKill). Khó ở yêu cầu căn lề; ràng buộc: không thoái lui CPU hay disk I/O. [[prometheus-2026-uncached-io]]
- **2026 · Prometheus:** TSDB từ đầu chỉ lưu mẫu float, histogram là một nhóm series `_bucket`/`_count`/`_sum`: tốn index, mất tính nguyên tử qua remote write (một bucket trễ gây cảnh báo sai), bên đọc phải đoán kiểu. Hướng đi: mẫu phức hợp cho mọi kiểu (NHCB từ 2024 hiệu quả hơn ít nhất 30%), OpenMetrics 2.0 và Remote Write 2.0 chở dạng native, kèm chế độ tương thích để query cũ vẫn chạy. Theo một maintainer, chưa chính thức. [[prometheus-2026-composite-samples]]
- **2026 · ScyllaDB:** gauge scrape vài phút một lần chỉ là ảnh chụp ngẫu nhiên của giá trị đổi hàng nghìn lần mỗi giây. Latency: xuất tổng latency + số request làm counter rồi `rate()`. Độ dài hàng đợi: **integrated gauge** cộng dồn giá trị × thời gian, `rate()` ra trung bình theo thời gian; trên dashboard nó lộ ra gai và xu hướng mà gauge che mất. Histogram đầy đủ nhất nhưng tốn gấp N lần. Cùng mảng, cuộc điều tra I/O dựa vào tracer nhị phân và số đo hàng đợi trong đĩa có từ một hackathon. [[scylladb-2026-integrated-gauges-io]] [[scylladb-2026-bigger-instances-khong-scale]]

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
| | Pull theo cửa sổ thời gian, trễ cố định | ClickHouse SysEx 2025 | Tự điều tốc, backfill khi đích sập; cần nguồn còn sống, dữ liệu trễ vài phút |
| Thu thập log | Collector đa dụng (OpenTelemetry) cho mọi nguồn | ClickHouse trước 2025 | Chuẩn chung, tách producer khỏi consumer, đọc được log khi service crash; tốn CPU cho chuyển định dạng, rơi log khi agent bị giới hạn tài nguyên |
| | Đường riêng cho nguồn lớn nhất + collector chung cho phần còn lại | ClickHouse 2025 | Rẻ hơn hàng chục lần cho nguồn chính; hai hệ phải duy trì, đường riêng gắn chặt với nội bộ nguồn |
| Metric hay sự kiện | Metric tiền tổng hợp (histogram) | Prometheus | Rẻ, alert tốt; mất chi tiết, giới hạn cardinality |
| | Wide event, tổng hợp lúc truy vấn | ClickHouse 2025, eBay Minerva 2026 | Trả lời được câu hỏi không biết trước, drill-down tới từng sự kiện; cần kho cột đủ rẻ |
| Telemetry từ đường nóng | Gửi đồng bộ tới stream từ xa | (tránh) | Đơn giản; broker chậm làm chậm request |
| | Hàng đợi cục bộ có giới hạn, bỏ khi đầy | eBay Minerva 2026 | Đường nóng không phụ thuộc giám sát; có khoảng trống dữ liệu khi downstream sập lâu |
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
9. **Đo chi phí của chính pipeline quan sát** như mọi hệ khác: collector đa dụng có thể tốn hàng trăm core và vẫn rơi dữ liệu khi spike; nguồn lớn nhất, có cấu trúc thì đáng một đường riêng, còn chuẩn chung (OTel) giữ cho phần còn lại và cho lúc service hỏng. [[clickhouse-2025-observability-100pb]]
10. Telemetry trên đường nóng đi qua **hàng đợi cục bộ có giới hạn** và chính sách bỏ rõ ràng: giám sát được phép mất dữ liệu, giao dịch thì không. [[ebay-2026-minerva-observability]]
11. Với pipeline batch, "job thành công" không có nghĩa dữ liệu đúng và kịp; giám sát **lag, độ đầy đủ, độ sẵn sàng theo dataset**. [[linkedin-2019-data-pipeline-monitoring]] [[salesforce-2017-log-pipeline]]
12. Lỗi thể hiện bằng **chất lượng đầu ra giảm** hay bằng lỗi "đã tự sửa" (corrected) không hiện trên metric lỗi thông thường; cần kiểm tra chất lượng chạy liên tục trên production, hoặc theo dõi tốc độ lỗi với ngưỡng xác định từ tác động thật. [[anthropic-2025-postmortem-ba-su-co]] [[meta-2021-pcie-faults]]
13. Khi team bắt đầu tự sở hữu service, **dashboard và alert mặc định** do nền tảng sinh là cách nhanh nhất để mọi service có observability; chỉ gửi lên hệ trung tâm (tính tiền theo lượng) phần metric được chọn. [[achievers-2022-observability-phan-2]]
14. Alert trên **chỉ số kinh doanh theo từng phân đoạn** (site, loại phí, khuyến mãi) bắt được lỗi mà tổng toàn cục che mất. [[ebay-2026-minerva-observability]]
15. Định nghĩa khả dụng ở mức sản phẩm trước rồi mới suy ra metric từng service; luồng bất đồng bộ hay traffic thưa cần synthetic transaction để luôn có tín hiệu. [[salesforce-2019-monitoring-microservices]]
16. Dữ liệu cardinality cao (theo job, theo request) để trong log hoặc trace, không đưa vào kho metric. [[salesforce-2019-monitoring-microservices]]
17. Hạ tầng metric lớn gặp đúng bài toán của hệ dữ liệu sản phẩm: **tách đường ghi khỏi đường đọc** để query nặng không làm mất dữ liệu đang ghi (Grafana Mimir 2025); dữ liệu ghi một lần ít đọc lại không nên chiếm page cache (Prometheus 2026). [[warpstream-2025-grafana-labs-kien-truc]] [[prometheus-2026-uncached-io]]
18. **Gauge của giá trị dao động nhanh là ảnh chụp ngẫu nhiên:** giá trị cộng được thì xuất counter tổng + số lần rồi `rate()`; giá trị không cộng được (độ dài hàng đợi) thì tích phân theo thời gian (integrated gauge); histogram khi cần đuôi. [[scylladb-2026-integrated-gauges-io]]

## Câu hỏi mở
- **Chi phí** của observability ở quy mô lớn: ClickHouse 2025 trả lời một phần (thay hoá đơn Datadog bằng hệ tự dựng, cắt CPU của collector, chỉ thu log info trở lên, Achievers 2022 chỉ gửi metric được chọn lên SaaS) ([[clickhouse-2025-observability-100pb]], [[achievers-2022-observability-phan-2]]). Vẫn chưa có tỉ lệ chi phí observability so với hạ tầng sản phẩm, và hai nguồn đi hai hướng ngược nhau về cardinality: ClickHouse lưu mọi sự kiện với đủ chiều, Achievers giảm lượng gửi đi; ClickHouse là nhà cung cấp kho dữ liệu nên lời khuyên "lưu hết" cần đọc với ngữ cảnh đó.
- Tracing phân tán (ngoài log và metric) chưa có nguồn riêng về hạ tầng; Grammarly 2023 chỉ nhắc có dùng ([[grammarly-2023-billing-platform]]); Salesforce 2019 nói vai trò của trace (theo request và theo bản ghi qua ETL) và chi phí phối hợp chuyển tiếp trace ID, nhưng không kể cách dựng hay chi phí ([[salesforce-2019-monitoring-microservices]]).
- Các nguồn đều là tự kể; chưa có số liệu MTTR trước-sau khi tách hệ quan sát (Airbnb) hay số liệu độc lập cho mức giảm MTTR của DrP (Meta).
- Liên hệ: [[xu-ly-su-co-va-on-call]] (alert định tuyến tới ai, quy trình sau khi alert bắn), [[mo-hinh-to-chuc-sre]] (ai dựng mặc định observability cho team), [[load-shedding-va-backpressure]] (telemetry không được đè lên đường nóng), [[do-tin-cay-va-multi-region]] (phụ thuộc vòng và miền lỗi chung), [[tu-dong-hoa-van-hanh]] (chẩn đoán và khắc phục tự động), [[pipeline-du-lieu-va-analytics]] (giám sát độ tươi và đầy đủ của dữ liệu), [[tach-compute-va-storage]] (Mimir tách đường đọc/ghi qua Kafka).
