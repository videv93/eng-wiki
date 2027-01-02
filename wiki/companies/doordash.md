---
type: "company"
name: "DoorDash"
years: "2018–2026"
sources: 11
---
# DoorDash

## Mạch tiến hoá
Nguồn đầu tiên của DoorDash trong wiki là bài 2022 của một thực tập sinh nghiên cứu (CMU): chaos engineering ở production không hợp với DoorDash vì khách mất đơn, nên thử fault injection có hệ thống ở mức service (Filibuster): tiêm mọi lỗi có thể ở từng chỗ gọi RPC khi chạy test chức năng, buộc developer khai báo hành vi khi dependency lỗi; mới chạy được trên hai service ở môi trường dev [[doordash-2022-fault-injection]]. Năm 2026, DoorDash dọn hàng nghìn feature flag chết bằng hệ multi-agent đọc trạng thái rollout thật và chỉ mở PR khi qua build, test, coverage [[doordash-2026-don-feature-flag-bang-agent]]. Năm 2022, sau khi staging cho hàng trăm microservice lệch dần khỏi production, test end-to-end chuyển vào production bằng một tenant riêng [[doordash-2022-e2e-test-trong-production]]. Năm 2021, model drift được giám sát mặc định cho mọi model bằng chính hạ tầng Prometheus/Grafana của đội observability [[doordash-2021-giam-sat-model-drift]]. Năm 2022, search viết cho đồ ăn được dựng lại để mở sang tạp hoá và các ngành khác: tìm từng ngành rồi trộn, index tăng dần cho cập nhật gấp, và thử rời Elasticsearch bản host [[doordash-2022-product-search]]. Sớm hơn, năm 2018 DoorDash hạ timeout query PostgreSQL xuống 2 giây như một phương pháp reliability [[doordash-2018-enforce-timeout]]; từ khoảng 2020 họ thay các pipeline event riêng lẻ bằng nền tảng Iguazu trên Kafka và Flink [[doordash-2022-iguazu-kafka-flink]]. Cùng năm DoorDash dựng DashBench để đo AI code reviewer bằng replay PR thay vì acceptance rate [[doordash-2026-tin-ai-code-reviewer]]. Năm 2024 DoorDash giữ traffic trong cùng AZ để giảm phí truyền dữ liệu, và phải dời chính Iguazu vào cell của client mới thấy kết quả [[doordash-2024-zone-aware-routing]]. Từ năm 2020, dispatch dùng solver thương mại để ghép nhiều đơn vào một chuyến [[doordash-2020-dasher-dispatch]]. Năm 2020, team ML so năm database rồi ở lại Redis, và giảm RAM mỗi tỉ feature từ 298 GB xuống 112 GB [[doordash-2020-feature-store-redis]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2018 | 2. Tăng trưởng | statement_timeout PostgreSQL 30 giây → 2 giây; timeout con không vượt cha. | [[doordash-2018-enforce-timeout]] |
| 2020→2022 | 3. Quy mô lớn | Iguazu: Kafka Rest Proxy + Flink (DataStream/SQL) + S3 Parquet → Snowpipe; hàng trăm tỉ event/ngày, onboard tự động (bài 8/2022). | [[doordash-2022-iguazu-kafka-flink]] |
| 2020 | 4. Điều chỉnh | Dispatch đổi từ thuật toán Hungarian sang solver tối ưu; chạy song song so kết quả, khớp hơn 99% rồi đổi. | [[doordash-2020-dasher-dispatch]] |
| 2020 | 3. Quy mô lớn | Feature store ở lại Redis; gộp theo entity và nén theo kiểu dữ liệu. | [[doordash-2020-feature-store-redis]] |
| 2021 | 3. Quy mô lớn | Filibuster: fault injection có hệ thống mức service cho Kotlin/gRPC, prototype trên hai service (bài 2022). | [[doordash-2022-fault-injection]] |
| 2021 | 3. Quy mô lớn | Giám sát model drift: template SQL trên prediction log → metric Prometheus, Grafana, alert trong Terraform; phủ mọi model không cần đăng ký. | [[doordash-2021-giam-sat-model-drift]] |
| 2022 | 3. Quy mô lớn | Test e2e chuyển từ staging vào production bằng tenant DoorTest (OpenTelemetry baggage, database riêng, guardrail). | [[doordash-2022-e2e-test-trong-production]] |
| 2022 | 3. Quy mô lớn | Search mở sang nhiều ngành: indexing thế hệ mới (incremental cho cập nhật gấp), federate-then-blend, thử Lucene tự vận hành thay ES bản host; LTR đầu tiên mất hơn sáu tháng để deploy (bài 5/2022). | [[doordash-2022-product-search]] |
| 2024 | 4. Điều chỉnh | Zone-aware routing trong service mesh; đo byte thì thấy phần lớn traffic trong mesh đi tới Iguazu, dời nó vào cùng cell. | [[doordash-2024-zone-aware-routing]] |
| 2026 | 3. Quy mô lớn | Dọn feature flag chết bằng multi-agent: trạng thái rollout qua MCP, git worktree, cổng coverage 95%; 45/50 PR dùng được. | [[doordash-2026-don-feature-flag-bang-agent]] |
| 2026 | 3. Quy mô lớn | DashBench: benchmark replay PR (có PR lành và PR từng bị revert), nhãn đối chiếu người, finding gốc và LLM judge; scout + reviewer tăng weighted recall từ 30,7% lên 53,6% với giá 3,91 USD mỗi PR. | [[doordash-2026-tin-ai-code-reviewer]] |

## Concept liên quan
- [[cell-based-va-blast-radius]]
- [[chi-phi-ha-tang]]
- [[coding-agent-trong-engineering]]
- [[compression]]
- [[data-placement-va-locality]]
- [[deploy-va-release-an-toan]]
- [[event-driven-va-message-queue]]
- [[feature-flag-va-dynamic-config]]
- [[geospatial]]
- [[ha-tang-tim-kiem]]
- [[key-value-store]]
- [[kiem-thu-do-tin-cay]]
- [[load-shedding-va-backpressure]]
- [[migration-khong-downtime]]
- [[monolith-va-microservices]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-ml]]
- [[observability-va-monitoring]]
- [[pipeline-du-lieu-va-analytics]]
- [[quan-ly-fleet-va-migrate-code]]
- [[query-planner-va-hieu-nang-truy-van]]
- [[service-mesh-va-load-balancing]]
- [[stream-processing]]
- [[timeout-va-tail-latency]]
