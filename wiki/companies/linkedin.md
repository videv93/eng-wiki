---
type: "company"
name: "LinkedIn"
years: "2017–2018"
sources: 2
---
# LinkedIn

## Mạch tiến hoá
Voyager-API là monolith API cho web và mobile (400+ kỹ sư, gần 300 service phía dưới). Thay vì tách microservice, LinkedIn chạy cùng một codebase thành nhiều cụm theo product vertical để cô lập lỗi [[linkedin-2017-multi-cluster-monolith]]. Ở mảng search, họ đi chiều gộp: ba mid-tier federation (2012–2014) được gộp thành một trong 2015–2018, migrate có parity check; đổi lại service gộp thành monolith mới [[linkedin-2018-search-federation]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2015 | 4. Điều chỉnh | Gộp ba mid-tier search/typeahead về một, workflow theo vertical; parity check; QPS 16K → 8K. | [[linkedin-2018-search-federation]] |
| 2017 | 3. Quy mô lớn | Multi-clustering Voyager-API theo vertical; fan-out tới service phía dưới giảm còn 35%. | [[linkedin-2017-multi-cluster-monolith]] |

## Concept liên quan
- [[do-tin-cay-va-multi-region]]
- [[hot-partition-va-thundering-herd]]
- [[migration-khong-downtime]]
- [[monolith-va-microservices]]
