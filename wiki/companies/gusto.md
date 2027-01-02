---
type: "company"
name: "Gusto"
years: "2019–2025"
sources: 2
---
# Gusto

## Mạch tiến hoá
Phần mềm trả lương và nhân sự, có API cho đối tác nhúng. Nguồn duy nhất trong wiki (2025) kể service webhook: endpoint thử nghiệm bị bỏ hoang làm hơn 90% lượt gửi ở môi trường Demo thất bại, nên Gusto tự ngừng gửi tới subscription đã chết [[gusto-2025-retry-storm-webhook]]. Năm 2019, một job ngốn bộ nhớ làm đứng mọi job nền, vì cơ chế chống mất job luôn chạy lại nó trước tiên [[gusto-2019-sidekiq-poison-pill]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 2. Tăng trưởng | Incident job độc trong Sidekiq; đổi Reliable Fetch sang Super Fetch. | [[gusto-2019-sidekiq-poison-pill]] |
| 2025 | 2. Tăng trưởng | Chặn retry storm trong webhook: đếm lỗi theo subscription bằng sliding window trên Redis, ngừng gửi, retry sang queue ưu tiên thấp. | [[gusto-2025-retry-storm-webhook]] |

## Concept liên quan
- [[job-queue-va-workflow]]
- [[load-shedding-va-backpressure]]
- [[su-co-va-postmortem]]
- [[timeout-va-tail-latency]]
- [[webhook-va-event-delivery]]
