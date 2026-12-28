---
type: "source"
company: "Notion"
year: 2023
year_note: "Ngày đăng 2023-07-17 (datePublished); việc chuyển làm đầu 2023, vấn đề lộ ra cuối 2022. Bài ngoài sheet, lấy để trả lời câu hỏi mở về resharding khi đang chạy."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.notion.com/blog/the-great-re-shard"
tags: "Resharding, Postgres, 32 → 96 shard, Logical schema, Logical replication, Index rebuild, PgBouncer sharding, Dark read, Failover, Reverse replication, Zero downtime"
concepts: ["sharding-va-tach-database", "migration-khong-downtime", "multi-tenancy-va-co-lap-tenant", "connection-pooling-va-database-proxy"]
fulltext: true
---
# The Great Re-shard: adding Postgres capacity (again) with zero downtime

**[[notion]] · 2023 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.notion.com/blog/the-great-re-shard)

> Bài ngoài sheet. Phần tiếp hai năm sau [[notion-2021-shard-postgres]].

## Bối cảnh
- Cluster "space shards" lưu toàn bộ nội dung workspace (block, comment, collection), chia theo workspace ID: **32 DB Postgres**, mỗi DB chứa **15 logical schema**; mỗi workspace nằm trọn trên một shard. Giữa web server và DB là PgBouncer (khoảng 100 instance, mỗi cái mở tới 6 kết nối vào mỗi shard, tức 600 kết nối/shard).
- Cuối 2022: vài shard vượt **90% CPU** lúc cao điểm, nhiều shard gần chạm trần IOPS đã cấp, PgBouncer chạm giới hạn kết nối; trong khi đỉnh traffic đầu năm mới sắp tới.

## Thay đổi chính
- **Chọn scale ngang chứ không dọc:** máy to hơn chỉ hoãn vấn đề, và nhiều máy nhỏ cho phép chỉnh từng instance theo tải thật (hot shard khác cold shard). Sau capacity planning: **32 → 96** máy, instance và đĩa nhỏ hơn để giữ chi phí (đĩa chưa phải bottleneck, nới sau được).
- **Nhờ logical schema có sẵn:** không phải chia lại dữ liệu theo key; chỉ dời schema, từ 15 xuống 5 schema mỗi shard. Hạ tầng dựng bằng Terraform.
- **Sync:** logical replication của Postgres, mỗi DB cũ có 3 publication (mỗi cái 5 schema), mỗi DB mới subscribe một cái. **Bỏ tạo index lúc chép rồi dựng lại sau** làm thời gian sync giảm từ **3 ngày xuống 12 giờ**.
- **Shard luôn tầng PgBouncer trước:** thêm 96 entry trỏ tạm về 32 DB cũ sẽ làm mỗi PgBouncer mở 18 kết nối vào mỗi shard cũ; giảm kết nối thì query bị dồn. Lời giải: tách PgBouncer thành cluster riêng cho mỗi DB không shard và cho **mỗi nhóm 24 shard** (4 nhóm), chuyển dần ở load balancer theo từng bước nhỏ, chờ kết nối rút hết.
- **Dark read:** trên một mẫu nhỏ request, đọc song song từ DB mới (chờ 1 giây cho replication đuổi kịp) và so với primary; chỉ so query trả tối đa 5 dòng vì thêm CPU vào hot path ở quy mô production làm tăng latency. Kết quả khớp gần 100% (phần lệch có lẽ do query non-deterministic như `LIMIT` hoặc trễ replication).
- **Failover từng DB bằng script:** tạm dừng traffic ở PgBouncer và để query đang chạy xong → kiểm tra replication đã đuổi kịp → đổi mapping sang DB mới, thu quyền đăng nhập của ứng dụng vào DB cũ, **đảo chiều replication** (DB mới sao chép ngược về DB cũ) → mở lại traffic. Mỗi bước có checkpoint và đường lùi; tập dượt nhiều lần ở staging.

## Kết quả (theo Notion)
- Không có downtime người dùng nhận thấy; tệ nhất khoảng một giây biểu tượng "đang lưu". CPU và IOPS giảm mạnh. Chia tải ra nhiều máy hơn lại làm **lộ rõ các workspace ngoại lai** chiếm CPU quá mức trên một số shard.

## Bài học cho SWE
- Chia dữ liệu thành nhiều logical schema hơn số máy ngay từ đầu biến resharding thành dời schema, không phải chia lại key.
- Proxy layer/pool kết nối cũng có trần; khi nhân số shard phải tính lại số kết nối.
- Replication ngược sau cutover là đường lùi rẻ và đáng tin.
- Shard nhỏ hơn làm tenant lớn nổi bật hơn: resharding đều không giải được tenant khổng lồ.

## Liên quan
- [[multi-tenancy-va-co-lap-tenant]]
- [[connection-pooling-va-database-proxy]]
- [[notion-2021-shard-postgres]] (lần shard đầu, 2021) · [[figma-2024-horizontal-sharding]] · [[shopify-2018-pods]]
- [[sharding-va-tach-database]] · [[migration-khong-downtime]]
