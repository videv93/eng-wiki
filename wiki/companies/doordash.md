---
type: "company"
name: "DoorDash"
years: "2022–2026"
sources: 3
---
# DoorDash

## Mạch tiến hoá
Nguồn đầu tiên của DoorDash trong wiki là bài 2022 của một thực tập sinh nghiên cứu (CMU): chaos engineering ở production không hợp với DoorDash vì khách mất đơn, nên thử fault injection có hệ thống ở mức service (Filibuster): tiêm mọi lỗi có thể ở từng chỗ gọi RPC khi chạy test chức năng, buộc developer khai báo hành vi khi dependency lỗi; mới chạy được trên hai service ở môi trường dev [[doordash-2022-fault-injection]]. Năm 2026, DoorDash dọn hàng nghìn feature flag chết bằng hệ multi-agent đọc trạng thái rollout thật và chỉ mở PR khi qua build, test, coverage [[doordash-2026-don-feature-flag-bang-agent]]. Năm 2022, sau khi staging cho hàng trăm microservice lệch dần khỏi production, test end-to-end chuyển vào production bằng một tenant riêng [[doordash-2022-e2e-test-trong-production]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2021 | 3. Quy mô lớn | Filibuster: fault injection có hệ thống mức service cho Kotlin/gRPC, prototype trên hai service (bài 2022). | [[doordash-2022-fault-injection]] |
| 2022 | 3. Quy mô lớn | Test e2e chuyển từ staging vào production bằng tenant DoorTest (OpenTelemetry baggage, database riêng, guardrail). | [[doordash-2022-e2e-test-trong-production]] |
| 2026 | 3. Quy mô lớn | Dọn feature flag chết bằng multi-agent: trạng thái rollout qua MCP, git worktree, cổng coverage 95%; 45/50 PR dùng được. | [[doordash-2026-don-feature-flag-bang-agent]] |

## Concept liên quan
- [[coding-agent-trong-engineering]]
- [[deploy-va-release-an-toan]]
- [[kiem-thu-do-tin-cay]]
- [[monolith-va-microservices]]
- [[quan-ly-fleet-va-migrate-code]]
