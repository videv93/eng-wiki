---
type: "company"
name: "Gojek"
years: "2022–2022"
sources: 1
---
# Gojek

## Mạch tiến hoá
Dịch vụ tìm tài xế của Gojek đi từ Postgres (không chịu được vị trí cập nhật liên tục) sang Redis, rồi khi GoFood và Logistics tăng trưởng thì phải scale ngang: đẩy đọc sang replica nhờ lệnh EVAL_RO họ đề xuất cho Redis, chia query geo cho nhiều node, chấp nhận kết quả một phần khi hết timeout [[gojek-2022-geo-search-10x]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2022 | 2. Tăng trưởng | Geo-search scale ngang trên Redis Cluster: EVAL_RO, scatter-gather, best effort; 600k ghi + 200k tìm/phút. | [[gojek-2022-geo-search-10x]] |

## Concept liên quan
- [[chon-database-theo-workload]]
- [[hot-partition-va-thundering-herd]]
- [[scale-doc-truoc]]
