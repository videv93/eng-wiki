---
type: "source"
company: "Uber"
year: 2023
year_note: "Bài không ghi ngày trong thân bài; năm lấy theo danh sách nguồn."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.uber.com/us/en/blog/fast-copy-on-write-within-apache-parquet/"
tags: "Apache Parquet, Copy-on-write, Row-level index, Upsert"
concepts: ["cdc-va-lakehouse", "chi-phi-ha-tang"]
fulltext: true
---
# Sửa một dòng Parquet mà chỉ viết lại page chứa nó (Uber, 2023)

**[[uber]] · 2023 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://www.uber.com/us/en/blog/fast-copy-on-write-within-apache-parquet/)

> Benchmark do Uber tự chạy, Delta Lake để cấu hình mặc định.

## Bối cảnh
Có hai cách sửa bảng trong lakehouse. **Merge-on-read** ghi phần đổi ra file riêng và để người đọc ghép. **Copy-on-write** viết lại file, nên đọc nhanh nhưng ghi đắt. Xoá dữ liệu người dùng theo yêu cầu thường dùng cách thứ hai.

Ở Uber, có bảng mà thay đổi rải trên 90% số file, mỗi lần cập nhật viết lại khoảng **100 TB**.

## Phí ở đâu
Hudi biết file nào cần sửa, nhưng không biết chỗ nào trong file. Nên nó đọc hết từng dòng: giải nén, giải mã, ghép lại thành bản ghi, sửa, rồi làm ngược lại để ghi. Phần lớn công đó dành cho dữ liệu không đổi.

## Thay đổi chính
File Parquet chia thành nhiều **page**, đơn vị nhỏ nhất phải đọc trọn.

1. Lúc ghi file, hoặc quét lại sau, tạo index từ key tới **file và số dòng**, thay vì chỉ tới file.
2. Có cập nhật thì index và metadata của Parquet chỉ ra đúng page cần sửa.
3. Page đó được giải nén, sửa, nén lại.
4. Các page còn lại được **chép nguyên byte** sang file mới.

## Kết quả
Trên dữ liệu TPC-DS với 5–50% dữ liệu bị sửa, cách này nhanh hơn Delta Lake rõ rệt ở mọi mức. Bài chỉ có biểu đồ, không nêu con số, cũng không nói index tốn bao nhiêu chỗ. Lúc viết, nó chưa được đưa vào Hudi.

## Bài học cho SWE
- Khi viết lại file quá đắt thì tìm phần chép nguyên được (vì giải nén và giải mã mới là phần tốn, không chỉ đọc ghi).
- Khi index chỉ tới file thì xét chỉ tới dòng (vì trong mỗi file, phần lớn dữ liệu thường không đổi).

## Liên quan
- [[cdc-va-lakehouse]] · [[chi-phi-ha-tang]]
- [[uber-2023-incremental-etl-hudi]] · [[spotify-2026-random-access-parquet]] (cùng ý: index chỉ thẳng tới dòng)
