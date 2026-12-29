---
type: concept
name: Tracing phân tán và log theo request
sources: [linkedin-2015-real-time-distributed-tracing, pinterest-2017-distributed-tracing, salesforce-2019-monitoring-microservices, stripe-2019-canonical-log-lines, clickhouse-2025-observability-100pb, discord-2026-tracing-elixir, clickhouse-2026-linkedin-tracing-sang-metric, netflix-2018-bai-hoc-cong-cu-observability, anthropic-2025-multi-agent-research, uber-2026-phan-tich-phu-thuoc-service-mesh, tokio-2019-diagnostics-tracing, linkedin-2018-samza-aeon, meta-2015-android-performance-instrumentation, uber-2017-jaeger, netflix-2020-edgar-tracing, slack-2020-causal-graph-tracing, grab-2021-archivist, slack-2023-trace-thong-bao, honeycomb-2026-adaptive-tail-sampling, linkedin-2026-tracing-member-journey]
---
# Tracing phân tán và log theo request

## Bài toán
Khi một request đi qua hàng chục service, metric của từng service cho biết *có* chậm, log của từng service cho biết từng mảnh; không cái nào trả lời "request này chậm vì đâu" hay "trang này tốn bao nhiêu". Tracing phân tán ghép các mảnh của cùng một request thành một cây span nhờ **trace context** truyền theo mọi lời gọi. Theo Salesforce 2019, metric là thông tin về mọi sự kiện qua một điểm, còn trace là về một sự kiện qua nhiều điểm ([[salesforce-2019-monitoring-microservices]]).

Ba bài toán con xuất hiện ở mọi nguồn:
- **Truyền context:** mọi tầng phải chuyển tiếp trace ID, nên tracing chỉ phủ được nhanh ở chỗ có framework dùng chung ([[pinterest-2017-distributed-tracing]]), và khó ở chỗ giao tiếp không có metadata layer (message passing của Elixir, [[discord-2026-tracing-elixir]]).
- **Lấy mẫu:** ghi span tốn CPU và lưu trace tốn tiền, nên chỉ trace 0,3–1% request; nhưng lấy mẫu theo request không hợp với fan-out lớn.
- **Kho lưu và truy vấn:** ngay cả ở 1% mẫu, hệ lớn sinh hàng trăm TB span mỗi ngày ([[clickhouse-2026-linkedin-tracing-sang-metric]]).

Một hướng rẻ hơn, bổ sung cho tracing: gom thông tin chính của request vào **một dòng log có cấu trúc mỗi request mỗi service** ([[stripe-2019-canonical-log-lines]]) hoặc lưu sự kiện rộng đủ chiều ([[clickhouse-2025-observability-100pb]]). Hạ tầng metric/log chung, giám sát hệ giám sát nằm ở [[observability-va-monitoring]].

## Diễn tiến theo thời gian
- **2015 · LinkedIn:** trace của các service trong cùng request gốc được Samza gom và phát lên Kafka; inCapacity dựng call graph realtime, gắn **pagekey** (trang khởi phát) vào trace. **Self-latency** (latency trừ thời gian chờ phía sau) cho phép đi từ triệu chứng xuống tầng thủ phạm tự động; tính được chi phí mỗi trang và capacity theo dự báo lượt xem. [[linkedin-2015-real-time-distributed-tracing]]
- **2015 · Facebook:** Telemetry hiệu năng Android: bytecode rewriter theo rule chèn trace ở ranh giới app–framework và chuyển hướng API đẩy việc sang thread khác để mang context, nối luồng từ cú click qua mọi thread; event 50 byte trong lock-free ring buffer native. [[meta-2015-android-performance-instrumentation]]
- **2017 · Pinterest:** hàng trăm microservice, home feed network call hàng trăm lần. Instrumentation là phần lớn công sức: tracer riêng cho monolith Python (một lần deploy), cấu hình toàn cục trong service framework Java (hàng trăm app phải deploy lại). Lấy mẫu 0,3% vì ghi span tốn CPU hai chữ số phần trăm; collector Spark Streaming kiểm chất lượng span, lấy mẫu thêm lúc ingest, lưu Elasticsearch. [[pinterest-2017-distributed-tracing]]
- **2017 · Uber:** Merckx chỉ thấy một tầng, TChannel chỉ phủ service dùng nó; Jaeger thêm client cho bốn ngôn ngữ, agent trên mỗi host và sampling do backend quyết định. [[uber-2017-jaeger]]
- **2018 · Netflix:** interceptor HTTP/gRPC đẩy trace qua Kafka; theo Netflix call graph chỉ có ích cơ bản, nên cho ứng dụng gắn **định danh nghiệp vụ** (playback session) để gom nhiều trace thành một phiên, kèm analyzer trả lời câu hỏi hay gặp (vì sao không được 4K). [[netflix-2018-bai-hoc-cong-cu-observability]]
- **2018 · LinkedIn (Aeon):** với luồng một chiều không có request/response để trace, latency đầu-cuối tính bằng stream-stream join giữa tracking event bắt đầu và kết thúc có chung khoá, cache có TTL vài phút. [[linkedin-2018-samza-aeon]]
- **2019 · Salesforce:** trace theo request qua chuỗi service và theo bản ghi qua các pha ETL; cái giá là mọi team trong chuỗi phải chuyển tiếp trace ID, một chi phí phối hợp của microservice. [[salesforce-2019-monitoring-microservices]]
- **2019 · Stripe:** **canonical log line**: cuối mỗi request phát một dòng gom user, rate limit, thời gian DB, số query...; viết trong `ensure` để luôn có, lỗi của nó không làm hỏng request. Schema chốt bằng protobuf, gửi bất đồng bộ vào Kafka → S3 → Redshift/Presto, nuôi cả Developer Dashboard cho khách. [[stripe-2019-canonical-log-lines]]
- **2019 · Tokio (dự án open source):** trong runtime async một thread chạy xen nhiều task nên thứ tự log không còn chỉ ra ngữ cảnh; thư viện `tracing` mang ngữ cảnh bằng span (khoảng thời gian, lồng thành cây) và field có kiểu, tách API instrumentation khỏi Subscriber (bộ thu), đổi bộ lọc lúc chạy. Cùng ý tưởng distributed tracing nhưng bên trong một process [[tokio-2019-diagnostics-tracing]]
- **2020 · Netflix:** ghi 100% trace của đường streaming, phần còn lại lấy ngẫu nhiên; tail sampling bớt 20% dữ liệu, cluster Cassandra rẻ hơn 71%. [[netflix-2020-edgar-tracing]]
- **2020 · Slack:** mỗi span là một dòng phẳng, tạo được bằng `curl` và query bằng SQL; ghi đồng thời vào Honeycomb (dưới 5 giây) và warehouse (chậm 2 giờ). [[slack-2020-causal-graph-tracing]]
- **2021 · Grab:** Archivist lưu từng quyết định của rule và model ML theo schema chung để giải thích lại cho khách; 80 triệu log mỗi ngày. [[grab-2021-archivist]]
- **2023 · Slack:** mỗi thông báo một trace, nối với trace người gửi bằng span link, nên giữ được 100% dù tin nhắn gốc chỉ lấy mẫu 1%. [[slack-2023-trace-thong-bao]]
- **2025 · ClickHouse:** bỏ tiền tổng hợp thành metric, lưu wide event đủ chiều và tổng hợp lúc truy vấn để trả lời "spike này là insert nào"; theo ClickHouse (nhà cung cấp kho dữ liệu). [[clickhouse-2025-observability-100pb]]
- **2025 · Anthropic:** agent non-deterministic giữa các lần chạy nên lỗi kiểu "không tìm thấy thông tin hiển nhiên" không tái hiện được; thêm tracing production đầy đủ theo dõi mẫu quyết định và tương tác của agent (không xem nội dung hội thoại). [[anthropic-2025-multi-agent-research]]
- **2026 · Discord:** Elixir không có header cho message, nên bọc message trong **Envelope** mang trace context; phía nhận chấp nhận cả message cũ lẫn mới để triển khai không downtime. Fan-out tới 1 triệu session làm nổ số span: lấy mẫu lớp hai theo số người nhận (1 người 100%, từ 10.000 người 0,1%). Overhead lớn nhất là giải context của 99% request không lấy mẫu: chỉ gửi context khi có lấy mẫu, đọc byte cờ trước khi giải, cấm session tạo root span sau fan-out (CPU 55% → 45%). [[discord-2026-tracing-elixir]]
- **2026 · LinkedIn (qua ClickHouse):** tracing OpenTelemetry ở 1% mẫu vẫn khoảng 0,8 nghìn tỉ span, 200 TB/ngày; 3 DC × 22 shard ClickHouse, ghi hai cluster đọc một (red-black), ingest dưới 10 giây, lấy trace theo ID dưới 750 ms. Kinh nghiệm vận hành từ dự án tracing làm việc gom metadata của 13 tỉ metric vào cùng công nghệ rẻ hơn hẳn. [[clickhouse-2026-linkedin-tracing-sang-metric]]
- **2026 · Uber:** tìm phụ thuộc fail-close của mọi API mà không dùng trace: lấy mẫu 0,01% với availability 99,9% thì cần khoảng 2 ngày 8 giờ mới có 10 mẫu lỗi của một phụ thuộc; tail sampling quá tốn. Thay bằng middleware yarpc gắn ID request vào context, nối mỗi lời gọi ra với request vào và đếm mọi lỗi bằng metric; cạnh có xác suất caller lỗi khi callee lỗi ≥ 0,8 là fail-close, ≤ 0,2 là fail-open. [[uber-2026-phan-tich-phu-thuoc-service-mesh]]
- **2026 · Honeycomb (nhà cung cấp):** tail sampling thích ứng trong OpenTelemetry Collector, ghi xác suất vào TraceState để số đếm sau khi lấy mẫu vẫn đúng. [[honeycomb-2026-adaptive-tail-sampling]]
- **2026 · LinkedIn:** trace đi từ client tới database; thêm ID cho cả lượt xem trang, và sampling quyết định một lần theo người dùng. [[linkedin-2026-tracing-member-journey]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Head sampling (quyết định ở span gốc) | Rẻ, trace đầy đủ khi đã chọn | Bỏ lỡ request hiếm/chậm; với fan-out thì số span tỉ lệ số người nhận | [[pinterest-2017-distributed-tracing]], [[discord-2026-tracing-elixir]] |
| Lấy mẫu thêm lúc ingest | Chỉ giữ trace giá trị cao, sửa span lỗi | Thêm một tầng xử lý stream | [[pinterest-2017-distributed-tracing]] |
| Tail sampling (buffer cả trace rồi quyết định) | Giữ được lỗi và request hiếm | Tốn RAM; mọi span của một trace phải về cùng một instance | [[netflix-2020-edgar-tracing]], [[honeycomb-2026-adaptive-tail-sampling]] |
| Lấy mẫu theo kích thước fan-out | Giữ được hình dạng fan-out mà không nổ span | Phải truyền thêm metadata (số người nhận) | [[discord-2026-tracing-elixir]] |
| Mỗi nhánh fan-out một trace, nối bằng span link | Giữ 100% phía nhận, trace nhỏ | Muốn xem cả cây phải đi qua link | [[slack-2023-trace-thong-bao]] |
| Chỉ gửi context khi được lấy mẫu | Bỏ chi phí giải context của 99% request | Tầng giữa có thể tự mở trace mới, ra trace không đủ | [[discord-2026-tracing-elixir]] |
| Canonical log line / wide event | Không cần truyền context, query đơn giản, rẻ để lưu lâu | Không thấy quan hệ cha-con giữa service | [[stripe-2019-canonical-log-lines]], [[clickhouse-2025-observability-100pb]] |
| Gắn ngữ cảnh người khởi phát (pagekey) | Tính chi phí và capacity theo sản phẩm | Phải truyền thêm một trường qua mọi tầng | [[linkedin-2015-real-time-distributed-tracing]] |

## Quy tắc rút ra
1. **Tracing phủ nhanh ở nơi có framework chung:** đặt instrumentation và cấu hình bật/tắt trong framework của mỗi ngôn ngữ, không trong từng service ([[pinterest-2017-distributed-tracing]]).
2. **Đổi định dạng message để mang context thì phía nhận phải hiểu cả cũ lẫn mới trước** khi phía gửi đổi; khi deploy, node cũ và mới luôn cùng chạy ([[discord-2026-tracing-elixir]]).
3. **Lấy mẫu theo hình dạng tải:** request/response thì head sampling; fan-out thì giảm mẫu theo số người nhận ([[discord-2026-tracing-elixir]]).
4. **Đo overhead của tracing bằng công cụ khác** (stacktrace định kỳ, profiler): tracer không thấy chi phí của chính nó, và phần đắt thường là việc vô ích cho request không lấy mẫu ([[discord-2026-tracing-elixir]]).
5. **Trước khi có tracing, một dòng log tổng hợp mỗi request mỗi service** đã trả lời được phần lớn câu hỏi lúc incident; chốt schema của nó nếu dữ liệu dùng cho analytics ([[stripe-2019-canonical-log-lines]]).
6. **Gắn ID của điểm khởi phát** (trang, tính năng) vào trace để biến dữ liệu hiệu năng thành chi phí và capacity theo sản phẩm ([[linkedin-2015-real-time-distributed-tracing]]).
7. **Telemetry không được làm hỏng request**, nhưng lỗi của nó phải báo ngay ([[stripe-2019-canonical-log-lines]]).
8. **Với sự kiện hiếm (lỗi), trace lấy mẫu quá thưa;** đếm toàn bộ bằng metric có ngữ cảnh request ở middleware cho câu trả lời trong vài phút thay vì vài ngày. [[uber-2026-phan-tich-phu-thuoc-service-mesh]]
9. **Quyết định sampling một lần rồi truyền đi cả đường,** và để backend chỉnh tỉ lệ. Client và server tự quyết riêng thì ra trace cụt. [[linkedin-2026-tracing-member-journey]] [[uber-2017-jaeger]]
10. **Fan-out lớn thì tách trace và nối bằng span link,** nhờ vậy mỗi phía có tỉ lệ mẫu riêng. [[slack-2023-trace-thong-bao]]
11. **Lấy mẫu không đều thì lưu xác suất cùng span,** nếu không mọi con số đếm từ trace đều lệch. [[honeycomb-2026-adaptive-tail-sampling]]
12. **Trace để trả lời khiếu nại của từng khách thì phải ghi đủ ở đường quan trọng,** hoặc có công tắc bật đủ cho một khách. [[netflix-2020-edgar-tracing]] [[slack-2020-causal-graph-tracing]]

## Câu hỏi mở
- Tail sampling (quyết định sau khi request xong, giữ request chậm/lỗi): Netflix 2020 chạy production nhưng chỉ bớt 20% dữ liệu ([[netflix-2020-edgar-tracing]]); Honeycomb 2026 mô tả cơ chế và giới hạn, là nhà cung cấp ([[honeycomb-2026-adaptive-tail-sampling]]). Chưa có nguồn nêu chi phí của tầng buffer ở quy mô lớn. Uber 2026 nói rõ vì sao không làm: theo họ không dễ và hạ tầng quá tốn, nên đếm mọi lỗi bằng metric có ngữ cảnh ở middleware thay cho trace ([[uber-2026-phan-tich-phu-thuoc-service-mesh]]).
- Chưa có nguồn nào đưa tỉ lệ chi phí của tracing so với hạ tầng sản phẩm; Pinterest 2017 chỉ nói overhead CPU hai chữ số khi ghi span, LinkedIn 2026 nói khối lượng dữ liệu, Netflix 2020 nói mức giảm chi phí storage (71%) mà không nêu tổng.
- Canonical log line/wide event (Stripe, ClickHouse) và tracing (Pinterest, Discord, LinkedIn) là hai hướng; chưa có nguồn so sánh trực tiếp khả năng chẩn đoán của hai cách trên cùng hệ. Slack 2020 đứng giữa: span là dòng phẳng query bằng SQL nhưng vẫn giữ ID cha ([[slack-2020-causal-graph-tracing]]).
- Liên hệ: [[observability-va-monitoring]] (hạ tầng metric/log, gauge, chi phí quan sát), [[realtime-va-fan-out]] (fan-out làm nổ số span), [[monolith-va-microservices]] (chi phí phối hợp trace ID), [[xu-ly-su-co-va-on-call]] (trace dùng lúc điều tra), [[chi-phi-ha-tang]] (chi phí theo trang).
