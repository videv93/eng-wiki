---
type: "company"
name: "Asana"
years: "2019–2020"
sources: 2
---
# Asana

## Mạch tiến hoá
Phần mềm quản lý công việc; hai nguồn trong wiki đều về data layer. Asana shard theo domain (tenant) từ 2015, nhưng một phần dữ liệu dùng chung cho mọi workspace vẫn nằm trong một MySQL trên RDS. Mùa hè 2019, ba lần downtime vì database đó: failover thành công nhưng máy mới cũng quá tải do positive feedback loop, nên họ thêm admission control ở cả InnoDB lẫn ứng dụng và load test tới khi hỏng [[asana-2019-phan-tich-downtime]]. Cuối 2019, vùng EU cho data residency buộc đổi giả định "đọc được mọi DB" thành "mỗi session chỉ chạm master shard và một domain shard" [[asana-2020-data-center-eu]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 3. Quy mô lớn | Ba lần downtime (92/51/34 phút) vì DB dùng chung: positive feedback loop sau failover; admission control (innodb_thread_concurrency + ứng dụng), Redis lock, load test tới khi hỏng. | [[asana-2019-phan-tich-downtime]] |
| 2019 | 3. Quy mô lớn | Vùng EU: domain DB không mở qua ranh giới vùng, master shard ở Mỹ qua mesh xuyên vùng, mỗi session một domain shard (bài 3/2020). | [[asana-2020-data-center-eu]] |

## Concept liên quan
- [[data-placement-va-locality]]
- [[do-tin-cay-va-multi-region]]
- [[load-shedding-va-backpressure]]
- [[sharding-va-tach-database]]
- [[su-co-va-postmortem]]
