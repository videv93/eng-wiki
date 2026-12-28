---
type: "company"
name: "LMAX"
years: "2011–2011"
sources: 1
---
# LMAX

## Mạch tiến hoá
Sàn giao dịch phái sinh cho nhà đầu tư cá nhân, thuộc Betfair. Nguồn duy nhất trong wiki là bài năm 2011 của Martin Fowler, viết theo lời kể của đội LMAX: sau khi prototype actor model cho thấy CPU bận quản lý queue hơn chạy logic, họ đưa toàn bộ logic sàn lên một thread trong RAM (6 triệu lệnh/giây), bền nhờ event sourcing và ba bản chạy song song, với I/O xung quanh qua Disruptor, một ring buffer không lock [[lmax-2011-lmax-architecture]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2011 | 2. Tăng trưởng | (Theo Fowler) Logic sàn một thread trong RAM, event sourcing + snapshot đêm + ba bản xử lý song song, Disruptor ring buffer không lock, single-writer principle. | [[lmax-2011-lmax-architecture]] |

## Concept liên quan
- [[event-driven-va-message-queue]]
- [[event-sourcing-va-cqrs]]
- [[failover-va-replica]]
- [[he-thong-do-tre-thap]]
