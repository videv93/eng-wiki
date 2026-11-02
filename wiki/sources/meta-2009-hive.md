---
type: "source"
company: "Meta"
year: 2009
year_note: "Ngày đăng 2009-06-10 (trong URL), dịp Hadoop Summit; Hive open source từ 8/2008. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 62)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2009/06/10/web/hive-a-petabyte-scale-data-warehouse-using-hadoop/"
tags: "Hive, Hadoop, HDFS, MapReduce, Data warehouse, Partition, Bucketing, Metastore, SerDe, UDF, Query compiler"
concepts: ["pipeline-du-lieu-va-analytics", "query-planner-va-hieu-nang-truy-van"]
fulltext: true
---
# Hive – A Petabyte Scale Data Warehouse using Hadoop (2009)

**[[meta]] · 2009 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2009/06/10/web/hive-a-petabyte-scale-data-warehouse-using-hadoop/)

> Số liệu là "theo Facebook", năm 2009.

## Bối cảnh
- Năm 2007 mọi xử lý dữ liệu của Facebook xoay quanh một data warehouse trên RDBMS thương mại. Dữ liệu tăng từ 15 TB (2007) lên 2 PB (2009); có job hằng ngày chạy hơn một ngày.
- Chuyển sang Hadoop (open source, đã chạy ở mức PB trên phần cứng thường) thì các job đó còn vài giờ. Nhưng mọi việc, kể cả đếm hay tính trung bình, đều phải viết map/reduce; người phân tích mất hàng giờ tới hàng ngày cho một phân tích bình thường.

## Thay đổi chính
- **Hive:** đưa table, column, partition và một tập con SQL lên Hadoop mà vẫn giữ extensibility và flexibility của Hadoop.
- **Data model:** table và partition là thư mục trên HDFS (ví dụ partition theo ngày `ds=...`); query chỉ một ngày thì bỏ qua dữ liệu ngày khác, dữ liệu cũ dễ chuyển sang storage rẻ. Trong partition có thể chia bucket (ngẫu nhiên hoặc hash theo cột) để lấy mẫu nhanh.
- **Thành phần:** metastore (schema, vị trí dữ liệu, SerDe, bucket); query compiler chuyển SQL thành chuỗi job map/reduce rồi chạy theo thứ tự dependency; SerDe/ObjectInspector cho định dạng và kiểu riêng; UDF/UDAF; CLI và web UI.
- **Tối ưu trong compiler:** predicate pushdown, column pruning, gộp nhiều job thành một, aggregation và join phía map. Group by trên cột bị skew có thể tách thành hai job: job đầu tính partial aggregate với dữ liệu rải ngẫu nhiên, job sau hash theo cột để ra kết quả cuối.
- **Lối thoát khỏi SQL:** `MAP`/`REDUCE`/`TRANSFORM` và `CLUSTER BY` cho phép nhúng script viết bằng ngôn ngữ bất kỳ vào câu query (ví dụ tạo model ML, build index). Thêm driver JDBC (ODBC đang làm) để nối công cụ BI.

## Vì sao
- Bottleneck không còn là máy mà là người: phải để người không biết map/reduce tự phân tích được. Năm 2009 cluster Hive/Hadoop giữ hơn 2 PB chưa nén, nạp 15 TB mỗi ngày, hàng nghìn job, hàng trăm người dùng.
- Xung quanh còn các công cụ nội bộ chưa open source: Hipal (UI cho query ad hoc), Databee (quản lý dependency giữa các job).

## Bài học cho SWE
- Hạ tầng dữ liệu chỉ có giá trị khi người phân tích dùng trực tiếp được; ngôn ngữ quen (SQL) quan trọng như throughput.
- Chọn partition theo cách query lọc dữ liệu (thường là ngày) để bỏ qua phần lớn dữ liệu.
- Giữ một lối thoát cho phép chạy code tuỳ ý khi SQL không đủ.

## Liên quan
- [[pipeline-du-lieu-va-analytics]] · [[query-planner-va-hieu-nang-truy-van]]
- [[meta-2014-data-warehouse-300-pb]] · [[meta-2011-migrate-hadoop-30-pb]] · [[meta-2013-presto]]
