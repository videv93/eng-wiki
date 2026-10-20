---
type: concept
name: Nền tảng ML (feature, training, serving, giám sát model)
sources: [lyft-2021-ml-feature-serving, lyft-2021-lyftlearn-training-kubernetes, doordash-2021-giam-sat-model-drift, reddit-2021-ml-model-serving, paypal-2021-ml-model-ci-cd-shadow, zillow-2022-ml-model-serving, nubank-2022-alert-ml-realtime, instacart-2023-item-availability-ml, instacart-2023-item-availability-kien-truc, dropbox-2025-feature-store-dash, yelp-2026-training-orchestrator, uber-2026-feature-consistency-ml]
---
# Nền tảng ML (feature, training, serving, giám sát model)

## Bài toán
Model ML đầu tiên của một công ty thường được nhúng thẳng vào một service có sẵn, với feature tính trong vài script và train bằng một job riêng. Khi số model và số người làm model tăng, bốn chỗ cùng hỏng:
- **Feature:** cùng một feature bị tính hai lần, một lần cho training (quét lịch sử trong warehouse) và một lần cho serving (tra cứu điểm trong vài ms), rồi hai bản lệch nhau.
- **Training:** mỗi team tự viết script gắn chặt với cluster, không chạy local được, không test được, không tái lập được một lần train cũ.
- **Serving:** model dùng chung process, chung dependency, chung lịch phát hành với code nền; một model lỗi kéo sập mọi model; deploy model mới phải chờ "chuyến tàu" của code.
- **Giám sát:** model có thể **sai mà không lỗi**: vẫn trả 200, vẫn trong SLA, nhưng dữ liệu đã trôi khỏi phân phối lúc train.

Trang này giữ phần **nền tảng** cho model cổ điển (ranking, gian lận, ETA, định giá): kho feature, điều phối training, phục vụ model, giám sát và phát hành model. Phục vụ LLM (cold start tính bằng phút, GPU) ở [[ha-tang-llm-inference]]; index vector ở [[vector-search-va-index-ann]]; pipeline cho analytics và warehouse ở [[pipeline-du-lieu-va-analytics]]. Thuật toán và chất lượng model nằm ngoài phạm vi.

## Diễn tiến theo thời gian
- **2017 · Lyft:** Feature Service (dựng Q4 2017, bài 3/2021): feature định nghĩa bằng SQL với một cột entity ID, version theo từng feature, metadata ghi cả team cần báo khi feature hỏng; nạp batch bằng Flyte, stream bằng Flink; ghi vào DynamoDB (conditional write làm optimistic locking, timestamp mới nhất thắng), Redis write-through cache, nhân bản sang Hive cho training. Định nghĩa chung giữa training và serving, giá trị chỉ nhất quán sau cùng. Số liệu 2021: vài nghìn feature, hàng triệu request/phút, latency một chữ số ms. [[lyft-2021-ml-feature-serving]]
- **2021 · DoorDash, 5/2021:** giám sát model drift như một hệ DevOps: template SQL trên prediction log của Sibyl phát ra metric Prometheus, Grafana, alert khai báo trong Terraform; log thêm trường `default_values_used` vì tỉ lệ dùng giá trị mặc định là chỉ báo sớm của độ phủ feature. Bản hai giám sát mọi model, mọi feature, không cần đăng ký, theo giờ chứ không theo ngày. Shadow model được chấm và ghi log trước khi nâng làm mặc định. [[doordash-2021-giam-sat-model-drift]]
- **2021 · Lyft, 5/2021:** LyftLearn trên Kubernetes: notebook lên trong vài giây và tự tắt khi bỏ không; code + dependency đóng thành container model có version; train song song theo tham số (mỗi vùng một model), batch prediction lên lịch; không giới hạn thư viện và phiên bản; chi phí mỗi lần train hiện cho người dùng. [[lyft-2021-lyftlearn-training-kubernetes]]
- **2021 · Reddit, 10/2021:** tách inference (Gazette) khỏi service Python Minsky, nơi model nặng CPU nằm chung event loop với endpoint đọc dữ liệu và một model lỗi làm sập cả process. Gazette Inference Service bằng Go trên Kubernetes, mỗi model một **model server pool** riêng, deploy bằng một file cấu hình; memcached DaemonSet và topology aware routing giữ cache cục bộ và bù bước mạng mới. [[reddit-2021-ml-model-serving]]
- **2021 · PayPal, 10/2021:** model chống gian lận trước đây đóng chung build image theo lịch cố định, model lỗi thì rollback cả pool live. Quokka: CI/CD cho model + **audit pool** nhận traffic production lấy mẫu, đọc cùng DB nhưng không tham gia quyết định; đạt SLA (P99) và phân phối điểm thì "tốt nghiệp" bằng cùng pipeline. Theo PayPal: thời gian deploy −80%, không còn rollback do model lỗi. [[paypal-2021-ml-model-ci-cd-shadow]]
- **2022 · Zillow:** "service là một online flow" cùng cú pháp Metaflow của batch, flow offline tự deploy lại model vừa train; backend Knative + KServe vì ML serving là CPU-bound, tải mỗi request chênh nhiều (autoscale theo CPU báo nhầm), request nặng làm probe timeout và giết replica oan. Autoscale theo concurrency, activator giữ request thừa, queue-proxy làm proxy cho probe. Theo Zillow: latency tốt hơn 20–40%, chi phí −20–80% so với vendor. [[zillow-2022-ml-model-serving]]
- **2022 · Nubank, 12/2022:** thực hành alert cho model real-time: tách alert (hành động nhanh) khỏi monitoring (điều tra); alert ghi giá trị kỳ vọng và khung thời gian, kèm link hành động, chỉnh/snooze/ack được ngay, viết theo người nhận (engineer, người làm ML, người làm sản phẩm); heartbeat cho sự vắng mặt của sự kiện; ngưỡng cỡ mẫu tối thiểu cho mùa vụ; tính alert trên mẫu để giảm chi phí. [[nubank-2022-alert-ml-realtime]]
- **2023 · Instacart:** chấm điểm availability chuyển từ batch đồng loạt mỗi 2–4 giờ sang lịch phân tầng theo mức có tín hiệu (khoảng 1% item "đầu" chấm hằng giờ), chi phí tính toán khoảng −80%; dùng nền MLOps Griffin có feature store. [[instacart-2023-item-availability-ml]] Phần phục vụ: điểm nạp vào DB cạnh dữ liệu retrieval, làm mới lười khi item hiện trong kết quả search (tải ingest −2/3); mỗi phiên bản model một cột, cấu hình ánh xạ model → cột kèm feature flag, số thí nghiệm gấp 6. [[instacart-2023-item-availability-kien-truc]]
- **2025 · Dropbox, 12/2025:** feature store cho ranking của Dash (một query thành hàng nghìn lượt tra feature, ngân sách < 100 ms): Feast làm lớp điều phối, Dynovault (kho tương thích DynamoDB tự làm) đặt cạnh inference, đường phục vụ viết lại từ Python sang Go vì GIL (p95 khoảng 25–35 ms); batch chỉ ghi bản ghi đã đổi vì chỉ 1–5% giá trị đổi mỗi 15 phút (ghi < 1 triệu thay vì hàng trăm triệu, < 5 phút thay vì > 1 giờ), cộng stream và ghi thẳng. [[dropbox-2025-feature-store-dash]]
- **2026 · Yelp, 7/2026:** Training Orchestrator: thay script Spark nguyên khối của từng team bằng cấu hình Pydantic khai báo các step và phụ thuộc; orchestrator dựng DAG, kiểm schema input/output giữa step lúc khởi tạo, tiêm ngữ cảnh Spark + MLflow để cùng step chạy local hay production, ghi toàn bộ cấu hình vào MLflow để chạy lại được. [[yelp-2026-training-orchestrator]]
- **2026 · Uber:** feature logging thay đường feature offline tách rời (lệch định dạng như `en`/`en-US`, ETL mong manh, trễ nhiều ngày): ghi feature đã dùng lúc inference rồi dựng bảng train từ đó. Ở 8 triệu QPS: allow list (payload −4–5 lần), tên feature thành enum, chỉ giữ ứng viên đã thành impression (Flink join vài phút); feature lệch từ trên 10% xuống 0%, độ tươi từ nhiều ngày xuống vài giờ. [[uber-2026-feature-consistency-ml]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Model nhúng trong service có sẵn | Ra sản phẩm nhanh, không thêm bước mạng | Chung CPU, RAM, dependency, process; model lỗi kéo sập tất cả; không scale riêng | [[reddit-2021-ml-model-serving]] |
| Mỗi model một deployment/pool | Cô lập lỗi, scale và dependency theo model | Thêm bước mạng; thêm nhiều thứ phải vận hành | [[reddit-2021-ml-model-serving]] |
| Model + feature đóng chung build image | Một artifact, đơn giản | Lịch phát hành của code quyết định tốc độ model; rollback cả pool khi model lỗi | [[paypal-2021-ml-model-ci-cd-shadow]] |
| Shadow pool trên traffic thật | Bắt lỗi SLA và lệch dữ liệu trước khi ra quyết định thật | Thêm cụm máy; phải lấy mẫu và định tuyến traffic | [[paypal-2021-ml-model-ci-cd-shadow]] [[doordash-2021-giam-sat-model-drift]] |
| Một định nghĩa feature, nhiều bản sao theo kiểu đọc | Training và serving dùng cùng logic | Giá trị chỉ nhất quán sau cùng do trễ nhân bản | [[lyft-2021-ml-feature-serving]] |
| Feature store mã nguồn mở + kho nội bộ | Chỉnh từng lớp theo ràng buộc (hybrid cloud, latency) | Phải tự viết lại phần không đạt (đường phục vụ Python → Go) | [[dropbox-2025-feature-store-dash]] |
| Ghi lại toàn bộ feature mỗi chu kỳ | Đơn giản | Ghi hàng trăm triệu bản ghi khi chỉ vài phần trăm đổi; chu kỳ dài nên feature cũ | [[dropbox-2025-feature-store-dash]] [[instacart-2023-item-availability-ml]] |
| Autoscale theo CPU | Có sẵn | Request chênh nhau nhiều nên báo nhầm cả hai chiều | [[zillow-2022-ml-model-serving]] |
| Autoscale theo concurrency + lớp đệm (activator) | Bám đúng traffic; scale về 0; replica bận không bị dồn | Thêm thành phần (Knative/Istio) phải vận hành | [[zillow-2022-ml-model-serving]] |
| Kiểm dữ liệu bằng kỳ vọng tự khai báo ("unit test") | Kỳ vọng rõ ràng, linh hoạt | Phải tự đăng ký; giả định train khớp production nên báo giả lúc launch | [[doordash-2021-giam-sat-model-drift]] |
| Giám sát phân phối mặc định cho mọi model | Không cần onboarding; thấy xu hướng | Ít linh hoạt; ngưỡng phải tự đặt | [[doordash-2021-giam-sat-model-drift]] [[nubank-2022-alert-ml-realtime]] |
| Điều phối training khai báo (DAG + schema) | Test local, kiểm lỗi trong vài giây, tái lập được | Phải ép mọi pipeline vào khuôn step | [[yelp-2026-training-orchestrator]] |

## Quy tắc rút ra
1. **Một định nghĩa feature cho cả training lẫn serving;** cho phép nhiều bản sao theo kiểu đọc (tra cứu điểm, quét lịch sử) và nói rõ độ trễ giữa chúng. [[lyft-2021-ml-feature-serving]] [[dropbox-2025-feature-store-dash]]
2. **Đơn vị cô lập của serving nên là một model:** process, tài nguyên, dependency, autoscaling và rollout riêng; model mới không thêm rủi ro cho model cũ. [[reddit-2021-ml-model-serving]]
3. **Tách lịch phát hành của model khỏi lịch phát hành của code,** và cho model qua cùng một pipeline từ chế độ thử (shadow) tới phát hành. [[paypal-2021-ml-model-ci-cd-shadow]] [[zillow-2022-ml-model-serving]]
4. **Model cần một bước shadow trên traffic thật:** đọc cùng dữ liệu, ghi điểm, không ra quyết định; đó là nơi lộ lỗi SLA và lệch phân phối. [[paypal-2021-ml-model-ci-cd-shadow]] [[doordash-2021-giam-sat-model-drift]] Xem [[deploy-va-release-an-toan]].
5. **Model có thể sai mà không lỗi,** nên metric trên input và output (phân phối feature, phân phối điểm, tỉ lệ dùng giá trị mặc định) là tín hiệu giám sát hạng nhất, phủ mặc định cho mọi model. [[doordash-2021-giam-sat-model-drift]] [[nubank-2022-alert-ml-realtime]]
6. **Ghi tín hiệu ở chỗ ra quyết định:** sau đó không còn biết được dự đoán nào đã dùng giá trị mặc định. [[doordash-2021-giam-sat-model-drift]]
7. **ML serving là CPU-bound và tải mỗi request chênh nhau:** scale theo việc đang chờ, đệm request ở lớp biết replica nào còn chỗ, tách probe khỏi đường request nặng. [[zillow-2022-ml-model-serving]] Cùng kết luận với LLM: [[ha-tang-llm-inference]] quy tắc 1.
8. **Tính lại theo mức thay đổi, không đồng loạt:** phần nóng tính thường, phần ít đổi tính thưa hoặc chỉ ghi phần đã đổi. [[instacart-2023-item-availability-ml]] [[dropbox-2025-feature-store-dash]]
9. **Tách logic training khỏi môi trường chạy** để chạy local và test được; kiểm hợp đồng giữa các bước trước khi trả tiền cho cluster; ghi cấu hình của mỗi lần chạy để tái lập. [[yelp-2026-training-orchestrator]] [[lyft-2021-lyftlearn-training-kubernetes]]
10. **Nền tảng ML thắng khi người làm model không phải học khái niệm hạ tầng:** mượn mô hình họ đã quen (SQL, flow batch, notebook), deploy bằng file cấu hình. [[lyft-2021-ml-feature-serving]] [[zillow-2022-ml-model-serving]] [[reddit-2021-ml-model-serving]] Xem [[nen-tang-noi-bo-cho-service]].
11. **Ghi lại feature thật đã dùng lúc inference làm dữ liệu train,** thay vì tính lại ở một đường offline riêng; ở quy mô lớn chỉ ghi feature model dùng, ánh xạ tên sang ID, và chỉ giữ ứng viên đã thành impression. [[uber-2026-feature-consistency-ml]]

## Câu hỏi mở
- Mọi số liệu đều do chính công ty tự đo; Zillow so với "vendor" không nêu tên, PayPal và Zillow nêu phần trăm cải thiện không kèm số tuyệt đối.
- Chi phí của shadow pool (PayPal) và của giám sát mọi feature (DoorDash) so với hạ tầng phục vụ: chưa nguồn nào nêu.
- Nhãn đến muộn hàng tuần (gian lận) thì giám sát chất lượng thật chạy thế nào; DoorDash và PayPal chỉ nêu là khó.
- Khi nào nên mua feature store hay nền tảng serving thay vì tự dựng: Dropbox chọn đường giữa, Zillow dùng Knative/KServe có tinh chỉnh, Lyft tự làm từ 2017; chưa có nguồn so sánh trên cùng tải.
- Huấn luyện lại tự động (Zillow `online_publish`, LyftLearn train lại theo lịch) cần cổng gì trước khi tự lên production: chưa nguồn nào mô tả cổng ngoài shadow của PayPal.
- Liên hệ: [[ha-tang-llm-inference]], [[pipeline-du-lieu-va-analytics]], [[nen-tang-noi-bo-cho-service]], [[observability-va-monitoring]], [[deploy-va-release-an-toan]], [[thu-nghiem-ab-va-experimentation]], [[chi-phi-ha-tang]].
