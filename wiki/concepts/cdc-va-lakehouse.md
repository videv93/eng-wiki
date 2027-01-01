---
type: concept
name: CDC và lakehouse
sources: [linkedin-2013-databus, uber-2026-hudi-data-lake-nghin-ty-ban-ghi, linkedin-2019-brooklin, linkedin-2017-cdc-oracle-goldengate, airbnb-2018-spinaltap-cdc, zalando-2025-debezium-lsn-offset, netflix-2019-dblog-cdc, linkedin-2022-opal-mutable-dataset, notion-2024-data-lake-hudi, uber-2023-incremental-etl-hudi, uber-2023-parquet-copy-on-write, grab-2024-hudi-near-real-time, linkedin-2024-lakechime-data-trigger, allegro-2024-db-sang-data-warehouse, planetscale-2025-postgres-ha-cdc, duckdb-2026-ducklake-1-0, duckdb-2026-ducklake-data-inlining, doximity-2026-batch-sang-near-real-time, grab-2026-data-lake-iceberg, meta-2026-migrate-data-ingestion, spotify-2026-random-access-parquet, yelp-2026-partition-access-s3]
---
# CDC và lakehouse

## Bài toán
Database online phục vụ người dùng; data lake phục vụ phân tích, ML và báo cáo. Dữ liệu phải đi từ bên này sang bên kia, và có ba chỗ khó:

- **Lấy ra:** biết dòng nào vừa đổi mà không đè tải lên database, không sót, không sai thứ tự. Đây là change data capture (CDC).
- **Ghi vào:** file trong lake không sửa được từng dòng, trong khi database thì sửa và xoá liên tục. Lakehouse là table layer cho phép sửa trên các file đó.
- **Dùng tiếp:** pipeline sau biết lúc nào dữ liệu đã đủ, và chỉ tính lại phần đổi.

## Diễn tiến theo thời gian
- **2005→2013 · LinkedIn:** Databus đọc log của database; consumer tụt lại quá xa thì lấy snapshot từ một service riêng, không hỏi database. [[linkedin-2013-databus]]
- **2015→2026 · Uber:** Hudi đưa upsert và đọc tăng dần vào data lake; tới 2026 là 19.500 dataset. [[uber-2026-hudi-data-lake-nghin-ty-ban-ghi]]
- **2016→2019 · LinkedIn:** Brooklin thay Databus, chuyển dữ liệu giữa nhiều loại hệ chứ không riêng database. [[linkedin-2019-brooklin]]
- **2017 · LinkedIn:** bỏ SQL theo giờ sửa, đọc redo log của Oracle. [[linkedin-2017-cdc-oracle-goldengate]]
- **2018 · Airbnb:** SpinalTap, epoch để chặn hai leader, và bộ kiểm so liên tục với binlog. [[airbnb-2018-spinaltap-cdc]]
- **2018→2025 · Zalando:** hàng trăm stream bằng Debezium; góp tuỳ chọn để slot tiến lên khi bảng im lặng. [[zalando-2025-debezium-lsn-offset]]
- **2019 · Netflix:** DBLog chụp bảng theo từng chunk xen với log, không cần table lock. [[netflix-2019-dblog-cdc]]
- **2020→2022 · LinkedIn:** Opal đánh dấu dòng hết hiệu lực bằng bitmap thay vì viết lại file. [[linkedin-2022-opal-mutable-dataset]]
- **2022→2024 · Notion:** Debezium, Kafka, Hudi thay 480 connector Fivetran, vì 90% là sửa. [[notion-2024-data-lake-hudi]]
- **2023 · Uber:** ETL chỉ tính phần đổi; bảng tài xế từ 220 xuống 39 phút. [[uber-2023-incremental-etl-hudi]]
- **2023 · Uber:** viết lại file Parquet mà chép nguyên các page không đổi (mới ở mức benchmark). [[uber-2023-parquet-copy-on-write]]
- **2024 · Grab:** merge-on-read cho nguồn ghi nhiều, copy-on-write cho nguồn ghi ít. [[grab-2024-hudi-near-real-time]]
- **2024 · LinkedIn:** LakeChime báo dữ liệu đã đổi, chung cho Hive lẫn Iceberg. [[linkedin-2024-lakechime-data-trigger]]
- **2024 · Allegro:** không dùng CDC; copy theo khoảng ngày rồi so số dòng, vì dữ liệu chỉ thêm và cho trễ hai giờ. [[allegro-2024-db-sang-data-warehouse]]
- **2025 · PlanetScale:** theo PlanetScale, replication slot nằm trên primary nên CDC ràng buộc với failover. [[planetscale-2025-postgres-ha-cdc]]
- **2025→2026 · DuckDB:** DuckLake để metadata trong một database thay vì trong file. [[duckdb-2026-ducklake-1-0]]
- **2026 · DuckDB:** thay đổi nhỏ nằm trong catalog trước, gom đủ mới thành Parquet. [[duckdb-2026-ducklake-data-inlining]]
- **2026 · Doximity:** snapshot làm mốc tin cậy, CDC thêm freshness, giữ cả hai. [[doximity-2026-batch-sang-near-real-time]]
- **2026 · Grab:** Iceberg thành mặc định, chuyển bảng giá trị cao trước. [[grab-2026-data-lake-iceberg]]
- **2026 · Meta:** thay hệ ingest bằng cách chạy song song, so checksum, rồi đảo vai. [[meta-2026-migrate-data-ingestion]]
- **2026 · Spotify:** index ngoài trỏ thẳng tới dòng, để lake trả lời được query của một người. [[spotify-2026-random-access-parquet]]
- **2026 · Yelp:** đo ai đọc partition nào, giảm 33% tiền S3. [[yelp-2026-partition-access-s3]]

## Các lựa chọn và đánh đổi
**Lấy thay đổi ra bằng cách nào?**

| Cách | Được | Mất | Nguồn |
|---|---|---|---|
| Query theo giờ sửa hoặc khoảng ngày | Đơn giản, dễ kiểm lại | Trễ, nặng cho database | [[linkedin-2017-cdc-oracle-goldengate]] [[allegro-2024-db-sang-data-warehouse]] |
| Đọc log của database | Nhanh, giữ thứ tự, nhẹ | Phải giữ vị trí đọc; log đầy nếu không tiến | [[airbnb-2018-spinaltap-cdc]] [[zalando-2025-debezium-lsn-offset]] |
| Dump cả bảng | Một mốc nhất quán | Notion: hơn 10 giờ, đắt gấp đôi | [[notion-2024-data-lake-hudi]] |

**Sửa một dòng trong lake bằng cách nào?**

| Cách | Hợp khi | Mất | Nguồn |
|---|---|---|---|
| Copy-on-write: viết lại file | Sửa ít, hoặc dồn được vào ít file | Uber: có bảng viết lại 100 TB mỗi lần | [[notion-2024-data-lake-hudi]] [[uber-2023-parquet-copy-on-write]] |
| Merge-on-read: ghi phần đổi riêng | Ghi dồn dập | Người đọc phải ghép; cần compaction | [[grab-2024-hudi-near-real-time]] |
| Bitmap đánh dấu dòng cũ | Bảng lớn, ít đổi | Phải nuôi một key store | [[linkedin-2022-opal-mutable-dataset]] |
| Giữ thay đổi nhỏ trong catalog | Nhiều lần ghi tí một | Catalog là một database phải lo | [[duckdb-2026-ducklake-data-inlining]] |

## Quy tắc rút ra
1. **Bắt đầu nghe log trước, chụp snapshot sau.** Rồi đọc log từ lúc chụp, để không mất thay đổi xảy ra trong khi chụp. [[notion-2024-data-lake-hudi]] [[doximity-2026-batch-sang-near-real-time]]
2. **Nói rõ nơi nào giữ vị trí đọc đúng, và nó có sống qua failover không.** Slot và offset có thể lệch nhau [[zalando-2025-debezium-lsn-offset]]; slot nằm trên primary thì failover phụ thuộc vào consumer [[planetscale-2025-postgres-ha-cdc]].
3. **Kiểm dữ liệu liên tục, đừng chỉ tin thiết kế.** [[airbnb-2018-spinaltap-cdc]] [[meta-2026-migrate-data-ingestion]]
4. **Đo tỉ lệ sửa so với thêm mới rồi mới chọn định dạng bảng.** [[notion-2024-data-lake-hudi]] [[linkedin-2022-opal-mutable-dataset]]
5. **Dồn các sửa đổi vào ít file,** bằng partition và thứ tự sắp. [[notion-2024-data-lake-hudi]]
6. **Index càng chỉ sát thì càng ít phải đọc:** file, rồi page, rồi dòng. [[uber-2023-parquet-copy-on-write]] [[spotify-2026-random-access-parquet]]
7. **Báo mỗi lần dữ liệu đổi, không chỉ lần đầu.** [[linkedin-2024-lakechime-data-trigger]]
8. **Dữ liệu chỉ thêm và không cần tươi thì đừng dựng CDC.** Batch theo khoảng thời gian, chạy lại được và so được số dòng là đủ. [[allegro-2024-db-sang-data-warehouse]]

## Câu hỏi mở
- Notion chọn Hudi năm 2022 vì dữ liệu sửa nhiều; Grab dùng Hudi năm 2024 rồi lấy Iceberg làm mặc định năm 2026. Chưa có nguồn nào đo lại hai định dạng trên cùng một workload sửa nhiều.
- Consumer nên đọc thay đổi của bảng hay event của domain? Airbnb thêm một bước đổi sang event vì sợ lộ schema; các pipeline vào lake thì cần đúng dòng của bảng.
- Liên hệ: [[pipeline-du-lieu-va-analytics]], [[event-driven-va-message-queue]], [[stream-processing]], [[object-storage-va-file-system]], [[failover-va-replica]].
