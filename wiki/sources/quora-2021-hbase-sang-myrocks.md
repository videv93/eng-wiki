---
type: "source"
company: "Quora"
year: 2021
year_note: "Trang chỉ hiện tuổi tương đối (\"5y\"); creationTime trong dữ liệu trang là 2021-09-14."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki   # sheet "Roadmap đọc" không có stage/difficulty
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://quoraengineering.quora.com/Migration-from-HBase-to-MyRocks-at-Quora"
tags: "HBase, MyRocks, MySQL, Migration"
concepts: ["chon-database-theo-workload", "migration-khong-downtime", "storage-engine"]
fulltext: false
read_via: browser   # Quora chặn crawler; đã đọc toàn văn qua trình duyệt ngày 2026-10-16
---
# Migration from HBase to MyRocks at Quora

**[[quora]] · 2021 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://quoraengineering.quora.com/Migration-from-HBase-to-MyRocks-at-Quora)

## Bối cảnh
- Quora có hai kho dữ liệu chính, **MySQL** (đã tự shard dọc và ngang) và **HBase** (key-value, 3 cluster để cô lập). Hai hệ rất phức tạp và **không chia sẻ được kiến thức hay công cụ** với nhau.
- HBase được truy cập từ Python và C++ (qua Thrift) với p99 rất "giật".
- **Lý do chuyển sang MyRocks (MySQL + RocksDB):** ngắn hạn là p99 đọc tốt hơn, ít timeout hơn; dài hạn là **gom về một họ công nghệ** để dùng chung kiến thức và công cụ với MySQL. Đây cũng là lý do chọn MyRocks thay vì một hệ RocksDB khác (Rocksandra, Rocksplicator). Họ được truyền cảm hứng từ việc Facebook cũng chuyển HBase sang MyRocks.

## Thay đổi chính
- **Schema:** khoá chính `(rowkey, column family, column, timestamp)`, tương ứng mô hình của HBase. Đơn giản và linh hoạt; đã cân nhắc rồi loại các phương án gộp cột vào JSON (khó versioning) hay mỗi column family một bảng. **64 shard cố định, shard theo hash của rowkey** để cân tải.
- **Mô phỏng tính năng của HBase:**
  - *TTL*: dùng TTL của MyRocks với một cột `ttl_ts`; đặt timestamp lùi về quá khứ để mỗi column family có TTL riêng trong cùng một bảng;
  - *versioning*: cột `ts`, kèm job dọn bản cũ hằng ngày;
  - *check-and-set*: cột `cas_version` cùng hàng với giá trị để cập nhật nguyên tử.
- **"dataservice"** (gRPC) làm trung gian cho client C++.
- **Bulk load:** MyRocks không nhập được file SST, nên Spark sinh CSV rồi `LOAD DATA`. Để việc nạp không làm chậm lượt đọc: không dùng replication cho bulk load mà **nạp lần lượt vào từng host** trong partition, xoay thứ tự host để luôn đọc từ một host không đang nạp; khoá bằng ZooKeeper để không nạp đồng thời nhiều bảng; bảng `load_data_status` dùng khi khôi phục host.
- **Quy trình migrate mỗi bảng:** dual write → backfill bằng `INSERT IGNORE` (không đè dữ liệu dual write) → **shadow read ~5%** so sánh, log chỗ lệch → cắt sang MyRocks làm source of truth (vẫn dual write và shadow read HBase để quay lại được) → sau một thời gian mới xoá bảng HBase. Bảng đầu tiên giữ HBase thêm 6 tháng cho chắc.
- **Tinh chỉnh:**
  - một bảng thông báo lưu cả danh sách vào một cột (đọc–sửa–ghi lại cả danh sách, ghi vài TB/ngày cho một bảng vài chục GB), tách mỗi phần tử một cột thì giảm write amplification vài bậc độ lớn; một bảng khác thì làm ngược lại (gộp danh sách) nên bulk load nhanh gấp ~8 lần;
  - `IN (...)` thay cho chuỗi `OR`; truy vấn theo khoảng thay cho danh sách IN dài (CPU ~25% → ~15%);
  - **cấu hình InnoDB vẫn quan trọng**: replication của MyRocks dùng bảng InnoDB nội bộ, đổi `innodb_flush_log_at_trx_commit` trên slave giảm hơn 60% CPU.

## Kết quả
- p99 ổn định hơn hẳn: một bảng **~80ms → dưới 4ms**; bảng đầu tiên hết ~50 lỗi timeout/phút.
- **Hơn 85% QPS key-value đã đi qua MyRocks**, còn hơn 100 bảng ít traffic trên HBase.
- **Bonus:** việc so sánh dữ liệu làm lộ một bug có sẵn trong một job offline cho kết quả không xác định.

## Bài học cho SWE
- **Giảm số loại kho dữ liệu là một lý do chính đáng** để migrate: chia sẻ kiến thức và công cụ quan trọng ngang hiệu năng. Cùng tinh thần "chuyên môn vận hành là tài sản" trong [[chon-database-theo-workload]].
- Mẫu dual write → backfill → shadow read → cắt → giữ đường lui là mẫu chung ([[slack-2020-vitess]], [[shopify-2026-redis-sang-mysql]]).
- **Mô hình dữ liệu quyết định write amplification**: cùng một dạng dữ liệu (danh sách) có thể cần lưu ngược nhau tuỳ cách dùng.

## Liên quan
- [[chon-database-theo-workload]]
- [[migration-khong-downtime]]
- [[storage-engine]]
