---
type: "company"
name: "Deno"
years: "2023–2024"
sources: 4
---
# Deno

## Mạch tiến hoá
Deno chạy code ở nhiều region qua Deno Deploy, và theo Deno, compute phân tán thì dữ liệu cũng phải phân tán. Năm 2023 họ dựng Deno KV trên FoundationDB, thêm một transaction layer chỉ có giao dịch không tương tác và thực thi suy đoán [[deno-2023-deno-kv-internals]]. Cùng năm, một đợt DDoS vào website làm sập luôn registry module chạy chung chỗ, cho thấy coupling giữa website và hạ tầng của cả hệ sinh thái [[deno-2023-deploy-postmortem]]. Trên Deno KV họ dựng tiếp Deno Queues, cho phép phát việc trong cùng giao dịch với lệnh ghi [[deno-2023-deno-queues]]. Năm 2024 Deno mô tả kiến trúc Deno Deploy: deployment là artifact bất biến được nhân bản sẵn, Postgres quản trị nằm ngoài đường request, và mỗi tenant chạy trong isolate V8 với nhiều lớp cách ly [[deno-2024-nen-tang-multi-tenant]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2023 | 2. Tăng trưởng | DDoS vào deno.com kéo sập registry deno.land/x 90 phút; isolation giữa deployment giữ tenant khác an toàn. | [[deno-2023-deploy-postmortem]] |
| 2023 | 2. Tăng trưởng | Deno KV trên FoundationDB: transaction layer sequencer → evaluator → writer, giao dịch không tương tác. | [[deno-2023-deno-kv-internals]] |
| 2023 | 2. Tăng trưởng | Deno Queues trên Deno KV: enqueue trong cùng giao dịch với ghi KV, at-least-once, retry 5 lần rồi bỏ. | [[deno-2023-deno-queues]] |
| 2024 | 3. Quy mô lớn | Deno Deploy: control plane/data plane, deployment bất biến vendor dependency, nhân bản lên bucket toàn cầu, Postgres ngoài đường request, isolate V8 trong runner. | [[deno-2024-nen-tang-multi-tenant]] |

## Concept liên quan
- [[batching-va-round-trip]]
- [[chon-database-theo-workload]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[giao-dich-phan-tan]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[su-co-va-postmortem]]
