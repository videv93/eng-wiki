---
type: "company"
name: "MemSQL (SingleStore)"
years: "2012–2012"
sources: 1
---
# MemSQL (SingleStore)

## Mạch tiến hoá
MemSQL (sau đổi tên SingleStore) do hai cựu kỹ sư Facebook lập năm 2011. Bài phỏng vấn trên HighScalability năm 2012 kể thiết kế của bản đầu: dữ liệu vừa RAM, lock-free mọi nơi, skip list thay B-tree, MVCC, SQL biên dịch sang C++, độ bền bằng group commit + snapshot; phân tán theo aggregator/leaf shared-nothing, chưa có giao dịch xuyên shard [[memsql-2012-kien-truc]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2011 | 1. Khởi đầu | Lập công ty (1/2011), 14 tháng ẩn danh; khách đầu tiên qua Y Combinator lên 1 triệu user trong 6 tuần. | [[memsql-2012-kien-truc]] |
| 2012 | 2. Tăng trưởng | Bản đầu: in-memory, lock-free, skip list, MVCC, codegen SQL → C++, group commit; replication theo dòng; phân tán aggregator/leaf sắp ra. | [[memsql-2012-kien-truc]] |

## Concept liên quan
- [[batching-va-round-trip]]
- [[chon-database-theo-workload]]
- [[failover-va-replica]]
