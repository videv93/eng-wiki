---
type: "source"
company: "Onehouse"
year: 2024
year_note: "Trang không ghi rõ ngày đăng; bản Wayback sớm nhất 2024-04-05. Tóm tắt talk của Uber tại Open Source Data Summit 2023."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://www.onehouse.ai/blog/diving-into-ubers-cutting-edge-data-infrastructure"
tags: "Uber, Lambda architecture, Apache Hudi, Kafka, Flink, Pinot, Presto, Spark, HDFS, Alluxio, Hive Sync, Query routing, Google Cloud Storage"
concepts: ["pipeline-du-lieu-va-analytics", "do-tin-cay-va-multi-region", "stream-processing"]
fulltext: true
---
# Diving into Uber's cutting-edge data infrastructure

**[[onehouse]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.onehouse.ai/blog/diving-into-ubers-cutting-edge-data-infrastructure)

> Nguồn thứ cấp: Onehouse (công ty do người tạo ra Hudi ở Uber lập) tóm tắt talk của Girish Baliga, Director of Engineering ở Uber, tại Open Source Data Summit 2023. Company ghi theo sheet. Mọi nhận định là **theo Uber qua lời kể của Onehouse**; không có số liệu nội bộ ngoài quy mô kinh doanh.

## Bối cảnh
- Uber (2023): hơn 10.000 thành phố, **137 triệu người dùng/tháng**, **25 triệu chuyến/ngày**. Khách nội bộ của đội Data Infrastructure (vận hành cộng đồng, ML, growth marketing) đều muốn insight từ dữ liệu nhưng khác nhau về freshness, quy mô và công cụ.
- Bốn loại nhu cầu: **streaming** (dưới một phút, ví dụ cân bằng surge pricing, nối với Kafka); **real-time** (món phổ biến gần bạn trên Uber Eats, tươi nhanh, tới khoảng **2.000 QPS** qua RPC); **interactive** (báo cáo ngày cho chủ nhà hàng); **batch** (xu hướng một năm).

## Thay đổi chính
- **Lambda architecture:** một luồng dữ liệu vào phục vụ cả hai nhánh. Nhánh realtime: Kafka → Flink → **Pinot**, trên đó một lớp Presto tự viết cho phép viết Presto SQL chạy trên Pinot như backend production. Nhánh batch: ingest bằng Spark vào data lake (Parquet trên HDFS), Hive dựng data model.
- **Hudi** (khởi đầu ở Uber, vào Apache năm 2016): theo Onehouse, đưa upsert xuống khoảng 10 phút và freshness đầu-cuối từ 24 giờ xuống một giờ, vì xử lý tăng dần thay vì nạp lại; Record Level Index bỏ được kho khoá–giá trị phụ (HBase).
- **Ba tầng truy vấn:** Presto SQL mặc định (hàng nghìn người dùng, soạn trong QueryBuilder, chạy production qua orchestrator uWorc); Flink SQL/Spark SQL cho UDF và job lớn (hàng trăm người); API lập trình trên Flink/Spark cho ca phức tạp nhất.
- **Độ tin cậy và scale:** định tuyến truy vấn nặng và nhẹ sang cluster khác nhau; cluster riêng cho interactive và cho job theo lịch; **Hive Sync** chép dữ liệu sang region phụ, khi mất region thì một cluster Presto dự phòng chạy job ưu tiên cao, còn lại chạy với SLA giảm; retry tự động khi deploy/restart cluster; nhiều bản sao dữ liệu; thêm replica cho hot shard; erasure coding và tiered storage cho dữ liệu cũ.
- **Hiệu năng:** reader vector hoá, nested column, predicate pushdown trong Presto; thư viện **Alluxio** trong worker Presto dùng SSD cục bộ làm cache, kèm **affinity scheduling** để truy vấn rơi đúng chỗ đã cache.
- **Hybrid cloud:** đang đưa dữ liệu lên Google Cloud (Hive Sync từ HDFS sang GCS); router Presto hỏi Hive Metastore xem bảng nằm on-prem hay cloud để đặt truy vấn; Presto đọc GCS qua một HDFS client tự viết như thể đọc HDFS.

## Vì sao
- Theo Uber, các nhu cầu khác nhau về freshness và tải được gom vào một kiến trúc có hai nhánh dùng chung nguồn, thay vì mỗi nhu cầu một hệ ([[pipeline-du-lieu-va-analytics]]); đường lùi khi mất region là chạy phần quan trọng trước và chấp nhận SLA giảm cho phần còn lại ([[do-tin-cay-va-multi-region]]).

## Bài học cho SWE
- Phân loại khách theo freshness và QPS trước khi chọn engine; một engine khó phục vụ cả bốn loại.
- Tách cluster theo loại truy vấn (nặng/nhẹ, interactive/lịch) để truy vấn lớn không làm chậm truy vấn nhỏ.
- Cache cục bộ chỉ có ích khi scheduler gửi việc về đúng nơi đã cache.

## Liên quan
- [[stream-processing]]
- [[netflix-2014-presto-tren-aws]] · [[stripe-2025-realtime-analytics-billing]] (Pinot cho analytics thời gian thực) · [[uber-2025-compute-len-kubernetes]] · [[grab-2026-data-lake-iceberg]]
- [[pipeline-du-lieu-va-analytics]] · [[do-tin-cay-va-multi-region]]
