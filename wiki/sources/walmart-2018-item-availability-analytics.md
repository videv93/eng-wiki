---
type: "source"
company: "Walmart"
year: 2018
year_note: "Ngày đăng 2018-08-06 (hiện trên trang Medium, đọc qua trình duyệt); sheet không ghi năm."
stage: "2. Tăng trưởng"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://medium.com/walmartlabs/how-we-build-a-robust-analytics-platform-using-spark-kafka-and-cassandra-lambda-architecture-70c2d1bc8981"
tags: "Analytics, Lambda architecture, Kafka, Spark Streaming, Spark batch, Cassandra, Parquet, Tableau, Upsert"
concepts: ["pipeline-du-lieu-va-analytics", "chon-database-theo-workload", "stream-processing", "order-inventory-va-reservation"]
fulltext: false
read_via: browser
---
# How we build a robust analytics platform using Spark, Kafka and Cassandra

**[[walmart]] · 2018 · 2. Tăng trưởng · Độ khó: Dễ** — [bài gốc](https://medium.com/walmartlabs/how-we-build-a-robust-analytics-platform-using-spark-kafka-and-cassandra-lambda-architecture-70c2d1bc8981)

> Bài ngắn (3 phút đọc), mô tả kiến trúc ở mức khối. Site chặn crawler; ghi chú viết từ bản đọc qua trình duyệt.

## Bối cảnh
- Người dùng nghiệp vụ cần dashboard **mức độ còn hàng** (item availability) tổng hợp ở các địa điểm then chốt, không theo dõi được từng SKU.
- Dữ liệu tồn kho đổi liên tục theo đơn hàng, tới khoảng **100 MB/giây** (2018).

## Thay đổi chính
- **Kafka** nhận cập nhật availability do ứng dụng quản lý tồn kho phát ra.
- **Spark Streaming** đọc Kafka, xử lý và **upsert** vào **Cassandra**: cần kho chịu lượng upsert lớn mà đọc vẫn nhanh. Theo Walmart, RDBMS lưu được nhiều nhưng không cho upsert và đọc đủ ổn định; team đã có kinh nghiệm tốt với Cassandra.
- **Spark batch** mỗi **6 giờ** đọc toàn bảng Cassandra, join nguồn khác, gộp theo nhiều cột, ghi Parquet vào Swift storage.
- Bảng Hive trên Parquet, Spark SQL Thrift server để **Tableau** đọc.

## Vì sao
- Một engine (Spark) cho cả nhánh stream lẫn batch; Kafka và Cassandra đều phân tán, chịu lỗi.

## Bài học cho SWE
- Dạng **lambda** gọn: stream giữ trạng thái mới nhất trong kho chịu ghi, batch định kỳ dựng bảng gộp cho BI ([[pipeline-du-lieu-va-analytics]]).
- Chọn kho cho nhánh ghi theo mẫu truy cập (upsert dày + full table scan định kỳ) ([[chon-database-theo-workload]]).
- Bài không nói về xử lý trùng, trễ hay lỗi giữa hai nhánh; xem [[allegro-2024-db-sang-data-warehouse]] cho lý do chọn batch để kiểm được tính đầy đủ.

## Liên quan
- [[stream-processing]]
- [[order-inventory-va-reservation]]
- Cùng công ty: [[walmart-2017-scale-cassandra]] · [[walmart-2019-bcdr-microservices]] · [[walmart-2019-member-transaction-history]]
- [[pipeline-du-lieu-va-analytics]] · [[chon-database-theo-workload]]
