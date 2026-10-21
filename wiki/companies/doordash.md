---
type: "company"
name: "DoorDash"
years: "2021–2026"
sources: 5
---
# DoorDash

## Mạch tiến hoá
Nguồn đầu tiên của DoorDash trong wiki là bài 2022 của một thực tập sinh nghiên cứu (CMU): chaos engineering ở production không hợp với DoorDash vì khách mất đơn, nên thử fault injection có hệ thống ở mức service (Filibuster): tiêm mọi lỗi có thể ở từng chỗ gọi RPC khi chạy test chức năng, buộc developer khai báo hành vi khi dependency lỗi; mới chạy được trên hai service ở môi trường dev [[doordash-2022-fault-injection]]. Năm 2026, DoorDash dọn hàng nghìn feature flag chết bằng hệ multi-agent đọc trạng thái rollout thật và chỉ mở PR khi qua build, test, coverage [[doordash-2026-don-feature-flag-bang-agent]]. Năm 2022, sau khi staging cho hàng trăm microservice lệch dần khỏi production, test end-to-end chuyển vào production bằng một tenant riêng [[doordash-2022-e2e-test-trong-production]]. Năm 2021, model drift được giám sát mặc định cho mọi model bằng chính hạ tầng Prometheus/Grafana của đội observability [[doordash-2021-giam-sat-model-drift]]. Năm 2022, search viết cho đồ ăn được dựng lại để mở sang tạp hoá và các ngành khác: tìm từng ngành rồi trộn, index tăng dần cho cập nhật gấp, và thử rời Elasticsearch bản host [[doordash-2022-product-search]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2021 | 3. Quy mô lớn | Filibuster: fault injection có hệ thống mức service cho Kotlin/gRPC, prototype trên hai service (bài 2022). | [[doordash-2022-fault-injection]] |
| 2021 | 3. Quy mô lớn | Giám sát model drift: template SQL trên prediction log → metric Prometheus, Grafana, alert trong Terraform; phủ mọi model không cần đăng ký. | [[doordash-2021-giam-sat-model-drift]] |
| 2022 | 3. Quy mô lớn | Test e2e chuyển từ staging vào production bằng tenant DoorTest (OpenTelemetry baggage, database riêng, guardrail). | [[doordash-2022-e2e-test-trong-production]] |
| 2022 | 3. Quy mô lớn | Search mở sang nhiều ngành: indexing thế hệ mới (incremental cho cập nhật gấp), federate-then-blend, thử Lucene tự vận hành thay ES bản host; LTR đầu tiên mất hơn sáu tháng để deploy (bài 5/2022). | [[doordash-2022-product-search]] |
| 2026 | 3. Quy mô lớn | Dọn feature flag chết bằng multi-agent: trạng thái rollout qua MCP, git worktree, cổng coverage 95%; 45/50 PR dùng được. | [[doordash-2026-don-feature-flag-bang-agent]] |

## Concept liên quan
- [[coding-agent-trong-engineering]]
- [[deploy-va-release-an-toan]]
- [[ha-tang-tim-kiem]]
- [[kiem-thu-do-tin-cay]]
- [[monolith-va-microservices]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-ml]]
- [[observability-va-monitoring]]
- [[quan-ly-fleet-va-migrate-code]]
