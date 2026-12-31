---
type: "source"
company: "LinkedIn"
year: 2022
year_note: "Ngày 16/3/2022 ghi trên trang."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.linkedin.com/blog/engineering/data-management/opal-building-a-mutable-dataset-in-data-lake"
tags: "Data lake, Bitmap, RocksDB, ORC, Compaction, Time travel"
concepts: ["cdc-va-lakehouse", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Opal: sửa dữ liệu trong lake bằng một bitmap, không viết lại file (LinkedIn, 2022)

**[[linkedin]] · 2022 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://www.linkedin.com/blog/engineering/data-management/opal-building-a-mutable-dataset-in-data-lake)

> Theo LinkedIn, 2022.

## Bối cảnh
Database cho sửa và xoá từng dòng; file trong lake thì không. Hệ cũ, Lumos, gom thay đổi thành delta rồi định kỳ merge vào snapshot gốc. Đổi vài dòng cũng phải viết lại file lớn, và snapshot chỉ mới sau mỗi lần merge.

Nhiều bảng của LinkedIn **rất lớn nhưng ít đổi**, nên viết lại file là phí nhất.

## Thay đổi chính
Opal chỉ ghi thêm, rồi đánh dấu dòng nào còn hiệu lực. Mỗi dòng có một địa chỉ riêng gồm segment và offset.

- **Key store:** mỗi primary key đang nằm ở địa chỉ nào.
- **Segment log:** dòng nào bắt đầu hoặc hết hiệu lực, lúc nào.
- **Bitmap:** mỗi dòng một bit, 1 là còn dùng.

Khi một dòng được sửa:

1. Job ingest ghi dòng mới vào file mới.
2. Job metadata tra key store để biết bản cũ ở đâu.
3. Nó ghi vào segment log: bản cũ hết hiệu lực, bản mới bắt đầu.
4. Bitmap được cập nhật, key store trỏ sang địa chỉ mới.
5. Reader quét file, bỏ dòng có bit 0.

Muốn xem bảng ở một thời điểm trong quá khứ thì lấy bitmap cũ rồi áp log tới lúc đó.

## Hai cách cập nhật metadata
| Cách | Hợp khi |
|---|---|
| Job Spark join dữ liệu mới với cả key store | Nhiều dòng đổi so với cỡ bảng |
| Tra từng key trong RocksDB ngay lúc ingest | Bảng lớn, ít đổi |

## Vì sao tự làm
Lúc bắt đầu chỉ có Hudi là open source, mà LinkedIn muốn tránh merge khi đọc và bớt dựa vào compaction. Iceberg và Delta Lake ra sau, khi đó chưa sửa được từng dòng. Họ nói sẽ xét lại khi Iceberg V2 xong.

## Cái giá
Dòng cũ vẫn chiếm chỗ, nên vẫn cần compaction nền. Minor compaction gộp file nhỏ. Major compaction xoá hẳn bản cũ, và từ đó không xem lại được quá mốc đã chọn. Bài không nêu số đo so với Lumos.

## Bài học cho SWE
- Khi bảng lớn mà ít đổi thì đánh dấu dòng hết hiệu lực thay vì viết lại file (vì chi phí khi đó đi theo số dòng đổi).
- Khi phải tra key thì chọn join hay tra từng key theo tỉ lệ dòng đổi (vì join quét cả key store).

## Liên quan
- [[cdc-va-lakehouse]] · [[pipeline-du-lieu-va-analytics]]
- [[linkedin-2017-cdc-oracle-goldengate]] · [[uber-2026-hudi-data-lake-nghin-ty-ban-ghi]] · [[duckdb-2026-ben-trong-bang-iceberg]]
