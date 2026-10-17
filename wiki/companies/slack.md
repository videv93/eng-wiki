---
type: "company"
name: "Slack"
years: "2016–2020"
sources: 3
---
# Slack

## Mạch tiến hoá
Slack bắt đầu bằng LAMP và giữ PHP vì *môi trường* của nó (mỗi request trạng thái sạch, vòng lặp sửa–tải lại). Họ cải tiến dần bằng HHVM và Hack thay vì viết lại [[slack-2016-php]]. Tầng dữ liệu đi từ MySQL active-active shard theo workspace sang Vitess. Lý do: khoá shard theo workspace vỡ vì khách doanh nghiệp lớn, Slack Connect và hot spot. Họ chọn giữ MySQL thay vì sang NoSQL/NewSQL [[slack-2020-vitess]]. Theo Slack, công ty bảo thủ với công nghệ mới ở phần sống còn. Một ví dụ nhỏ hơn cùng mạch: JSON blob tuỳ chọn workspace phình lên 55 KB+ được tách sang bảng EAV bằng ghi kép, đọc kép so sánh, bật dần [[slack-2018-workspace-preferences-eav]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| (đầu, năm không nêu) | 1. Khởi đầu | LAMP; MySQL shard theo workspace, mỗi shard 2 host active-active ở 2 data center. | [[slack-2020-vitess]] |
| 2016 | 2. Tăng trưởng | Web chuyển sang HHVM (latency giảm), bắt đầu chuyển sang Hack (gradual typing). | [[slack-2016-php]] |
| 2017 | 3. Quy mô lớn | Bắt đầu chuyển sang Vitess, prototype trên một tính năng nhỏ (RSS) với ghi kép + đọc kép có diff. | [[slack-2020-vitess]] |
| 2018 | 3. Quy mô lớn | Tuỳ chọn workspace từ JSON blob (55 KB+) sang bảng EAV trên Vitess: ghi kép, backfill, dark/light mode. | [[slack-2018-workspace-preferences-eav]] |
| 2020 | 3. Quy mô lớn | Vitess phục vụ 99% traffic MySQL, đỉnh 2,3M QPS, p99 11ms; COVID tăng 50% query/tuần thì tách keyspace ngay. | [[slack-2020-vitess]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[chon-database-theo-workload]]
- [[doi-ngon-ngu-va-runtime]]
- [[hot-partition-va-thundering-herd]]
- [[migration-khong-downtime]]
- [[sharding-va-tach-database]]
