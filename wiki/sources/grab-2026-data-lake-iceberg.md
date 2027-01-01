---
type: "source"
company: "Grab"
year: 2026
year_note: "Ngày đăng 2026-07-10 (datePublished trên trang)."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.grab.com/our-journey-to-apache-iceberg-adoption"
tags: "Data lake, Apache Iceberg, Hive Metastore, Parquet, S3, Small files, Z-ordering, Spark catalog, Trino, Migration"
concepts: ["migration-khong-downtime", "chi-phi-ha-tang", "pipeline-du-lieu-va-analytics", "cdc-va-lakehouse"]
fulltext: true
---
# Scaling Grab's Data Lake: Our journey to Apache Iceberg adoption

**[[grab]] · 2026 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://engineering.grab.com/our-journey-to-apache-iceberg-adoption)

## Bối cảnh
- Data lake của Grab: hàng petabyte, hàng tỉ object trên S3, phục vụ cả metric gần thời gian thực lẫn batch lớn qua hai nền tảng nội bộ (Slide cho batch, Hugo cho ingest từ hệ online). Nhiều năm, phần lớn bảng là **Hive Parquet** quản lý bằng Hive Metastore (HMS) với bố cục theo thư mục.
- Bốn bottleneck khi dữ liệu lớn lên:
  - **HMS thành điểm lỗi trung tâm**; thời gian lập query plan tăng tuyến tính theo số partition do phải liệt kê.
  - **File nhỏ**: vài dataset ML trung bình dưới 1 MB/file, hàng nghìn file mỗi partition, làm tăng chi phí API S3 và chậm scan.
  - **Việc tay**: đăng ký partition thủ công; không có ACID (không `UPSERT`/`DELETE`) nên phải làm vòng.
  - **Catalog và storage lệch nhau**: HMS là source of truth, sửa thẳng trên S3 làm catalog cũ.

## Thay đổi chính
- Chọn **Apache Iceberg** làm định dạng mặc định (theo Grab vì quản trị cộng đồng, tương thích engine, linh hoạt lâu dài), nhưng vẫn muốn giữ khả năng không phụ thuộc định dạng.
- **Chuyển dần, bảng giá trị cao trước**, không đổi cả lake một lần, để không làm hỏng consumer hạ tầng đang đọc bảng bằng nhiều engine. Kết quả theo Grab:
  - Bảng điều hướng truy cập nhiều: **Z-ordering** cho Trino bỏ qua file không liên quan, truy vấn từ 70 xuống 6 giây.
  - Bảng vận hành truy vấn nhiều: chi phí API S3 mỗi ngày giảm tới 95% mà không đổi truy vấn (file lớn hơn, bỏ liệt kê object).
  - Dataset phân tích phễu: tài nguyên cluster giảm khoảng một nửa.
- **UnifiedSparkCatalog** (open source): Spark chỉ có một catalog mặc định, nên khi Iceberg, Delta, Hudi, Hive cùng tồn tại người dùng phải gõ tiền tố theo định dạng, và **mỗi lần một bảng đổi định dạng thì mọi truy vấn hạ nguồn có tiền tố cứng đều hỏng**. Catalog mới đọc metadata từ HMS, nhận diện định dạng, chuyển thao tác sang catalog riêng của định dạng đó (ý tưởng từ Table Redirection của Trino). Tự đặt tên `spark_catalog` để giữ các đường code Hive cũ; khởi tạo lười; thiếu JAR của định dạng nào thì bỏ qua định dạng đó; không thấy bảng thì rơi về catalog gốc.
- Trục trặc khi rollout: **lock "zombie"** trong HMS chặn commit do read timeout thấp dưới tải (tăng timeout, chỉnh retry); Spark 3.4 dùng `TIMESTAMP_NTZ` còn Iceberg mặc định `TIMESTAMP_LTZ`, lệch với view Hive cũ (workflow migration riêng, vá Trino); sinh metadata Iceberg phải đọc dữ liệu cũ nên gây **spike chi phí một lần** khi file chuyển tầng lưu trữ S3, nên ưu tiên migration theo tần suất scan và chi phí API thay vì đổi hết.

## Vì sao
- Bố cục theo thư mục với một metastore trung tâm không scale theo số partition và số file; định dạng bảng giữ metadata cùng dữ liệu bỏ được việc liệt kê và cho ACID.

## Bài học cho SWE
- Migration định dạng dữ liệu nên chọn bảng theo giá trị và chi phí, không đổi tất cả cùng lúc ([[migration-khong-downtime]]).
- Khi hai định dạng phải sống chung lâu, đặt một **lớp chuyển hướng** để người dùng không phải biết bảng đang ở định dạng nào; migration không làm vỡ truy vấn hạ nguồn.
- Tính cả chi phí một lần của chính migration (đọc lại cold data) vào kế hoạch ([[chi-phi-ha-tang]]).
- Cùng hướng với Meta 2026: thay nền tảng dữ liệu dần dần, giữ giao diện cho người dùng ([[meta-2026-migrate-data-ingestion]]).

## Liên quan
- [[pipeline-du-lieu-va-analytics]]
- [[cdc-va-lakehouse]]
- Cùng công ty: [[grab-2016-rails-sang-go]] · [[grab-2017-aws]] · [[grab-2018-grab-kit]] · [[grab-2019-bulkhead-fallback]] · [[grab-2022-orders-oltp-olap]] · [[grab-2024-migrate-streaming]] · [[grab-2025-counter-service-rust]]
- [[migration-khong-downtime]] · [[chi-phi-ha-tang]]
