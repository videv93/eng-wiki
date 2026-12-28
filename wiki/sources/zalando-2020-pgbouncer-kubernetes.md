---
type: "source"
company: "Zalando"
year: 2020
year_note: "Ngày đăng 2020-06-24 (datePublished)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.zalando.com/posts/2020/06/postgresql-connection-poolers.html"
tags: "PgBouncer, PostgreSQL, Kubernetes, Hyper-Threading, Benchmark"
concepts: ["connection-pooling-va-database-proxy"]
fulltext: true
---
# PgBouncer trên Kubernetes: thêm instance có thể làm latency tăng (Zalando, 2020)

**[[zalando]] · 2020 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.zalando.com/posts/2020/06/postgresql-connection-poolers.html)

> Theo Zalando, 2020. Số đo chính là thí nghiệm trên laptop 2 core vật lý, latency network giả lập 1 ms.

## Bối cảnh
Postgres Operator của Zalando thêm connection pooler. PostgreSQL mở một process cho mỗi connection, nên quá nhiều connection thì process tranh CPU; một số bước của transaction còn chậm theo số connection.

## Thay đổi chính
**Đặt pooler ở giữa,** thành component riêng. Pooler trong ứng dụng thì operator không kiểm soát được; pooler trong PostgreSQL thì phải tự phát triển. Zalando chọn PgBouncer nhưng để ngỏ việc thay.

Bản mặc định đơn giản: một Deployment pooler sau một Service, pod rải qua các availability zone, thêm pod khi CPU gần đầy. Hệ nào không chịu được latency dao động thì dựng tay một pooler lớn cạnh database.

## Đo được gì
Với 1.000 connection và query rỗng để cô lập phần pooler:

| Cách đặt | Latency | Throughput |
|---|---|---|
| Một PgBouncer | Thấp nhất | Gốc so sánh |
| Hai, cùng core vật lý (hai hyperthread) | Gần gấp đôi | Tăng rất ít |
| Hai, khác core vật lý | Ở giữa | Cao nhất |

## Vì sao
PgBouncer chủ yếu làm việc network. Đo bằng `perf` cho thấy xử lý network interrupt chậm hơn khi hai process chung một core vật lý. Vì vậy thêm pod có thể phản tác dụng, tuỳ Kubernetes đặt pod vào đâu. Trên cluster thật họ còn thấy Service chia tải không đều: một pod chỉ nhận khoảng nửa số query so với các pod khác, có thể do kube-proxy chọn ngẫu nhiên theo xác suất.

## Cái giá
Pooler đứng riêng thêm một chặng network, và pod ở zone khác database thì xa hơn. Zalando chấp nhận để giữ thiết kế đơn giản. Bài không nêu số connection hay latency ở production.

## Bài học cho SWE
- Khi scale một proxy nặng về network thì đo theo core vật lý, không theo số vCPU (vì hyperthread chia nhau phần xử lý interrupt).
- Khi chọn chỗ đặt pooler thì xét ai kiểm soát được nó, rồi mới tới latency (vì pooler trong ứng dụng phải cấu hình ở từng ứng dụng).

## Liên quan
- [[connection-pooling-va-database-proxy]]
- [[notion-2023-great-re-shard]] (vận hành khoảng 100 PgBouncer) · [[neon-2023-giam-round-trip-ket-noi]]
