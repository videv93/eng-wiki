---
type: "source"
company: "Grab"
year: 2024
year_note: "Bài không ghi ngày trong thân bài; năm lấy theo danh sách nguồn."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.grab.com/enabling-near-realtime-data-analytics"
tags: "Apache Hudi, Flink, Merge-on-read, Copy-on-write, Bucket index"
concepts: ["cdc-va-lakehouse", "stream-processing"]
fulltext: true
---
# Đưa dữ liệu vào lake trong vài phút: mỗi loại nguồn một cấu hình (Grab, 2024)

**[[grab]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.grab.com/enabling-near-realtime-data-analytics)

> Theo Grab; bài không nêu số liệu về khối lượng.

## Bối cảnh
Lake của Grab là file Parquet với Hive metastore. Sửa một dòng trong bảng không chia partition thì phải đọc và viết lại cả bảng. Các job biến đổi chạy theo lịch lại cộng thêm chờ đợi.

Người cần dữ liệu tươi là analyst theo dõi vận hành, và đội chống gian lận khi có kiểu tấn công mới.

## Thay đổi chính
Grab chuyển sang Hudi, ghi bằng Flink, và chọn cấu hình theo nguồn.

**Nguồn nhiều thay đổi** (như event đặt xe) dùng merge-on-read:

1. Flink ghi log dạng Avro, theo dòng nên nhanh.
2. Flink cũng lập kế hoạch compaction.
3. Một job Spark riêng nhận kế hoạch và đổi Avro thành Parquet.

Chỉ Flink ra quyết định, nên hai bên không tranh nhau.

**Nguồn ít thay đổi** dùng copy-on-write: chỉ có Flink, ghi thẳng Parquet ở mỗi checkpoint. Đơn giản hơn, đổi lại trễ 10–15 phút.

**Từ Kafka:** chia partition theo giờ của event. File không phình mãi, và compaction chỉ xét các partition gần đây.

**Từ MySQL:** connector CDC của Flink đọc binlog như một replica. Lúc đầu chụp snapshot nên cần nhiều tài nguyên; sau đó chỉ còn theo kịp tốc độ ghi, giảm tài nguyên xuống được.

## Chọn index
Upsert phải biết key đang ở file nào. Bản Flink của Hudi khi đó có hai loại:

- **State index** nhớ mọi key trong bộ nhớ. Nguồn Kafka không có điểm dừng nên nó lớn mãi, và phải giữ qua mỗi lần deploy.
- **Bucket index** hash key ra số bucket. Grab chọn loại này.

## Cái giá
Số bucket khó đổi, và nó chặn trên mức song song của pipeline. Traffic tăng thì cấu hình sẽ lỗi thời. Grab định thử consistent hashing.

## Bài học cho SWE
- Khi nguồn ghi dồn dập thì ghi theo dòng trước, đổi sang cột sau (vì ghi Parquet liên tục rất đắt).
- Khi chọn số bucket cố định thì tính cho tải tương lai (vì sau này khó đổi).

## Liên quan
- [[cdc-va-lakehouse]] · [[stream-processing]]
- [[grab-2026-data-lake-iceberg]] (hai năm sau, chọn Iceberg) · [[notion-2024-data-lake-hudi]]
