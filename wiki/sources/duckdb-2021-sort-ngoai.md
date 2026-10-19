---
type: "source"
company: "DuckDB Labs"
year: 2021
year_note: "Ngày đăng 2021-08-27 (trong URL). Phần 1 của cặp bài; phần 2: [[duckdb-2025-sort-lan-hai]]."
stage: "2. Tăng trưởng"
difficulty: "Khó"
assessed_by: wiki
roadmap: "1. Bức tranh tổng thể"
url: "https://duckdb.org/2021/08/27/external-sorting.html"
tags: "Sort, Key normalization, memcmp, Radix sort, Two-phase parallel sort, Cascade merge, Merge Path, Row layout, External sorting, Buffer manager, Pointer swizzling, Predication"
concepts: ["scale-doc-truoc"]
fulltext: true
---
# Fastest Table Sort in the West – Redesigning DuckDB's Sort

**[[duckdb]] · 2021 · 2. Tăng trưởng · Độ khó: Khó** — [bài gốc](https://duckdb.org/2021/08/27/external-sorting.html)

> Bài nhà cung cấp; benchmark do họ tự chạy. Phần sau: [[duckdb-2025-sort-lan-hai]] (thiết kế lại sau bốn năm).

## Bối cảnh
- Sort trong DB không phải sort một mảng số: sắp **cả hàng** (gồm các cột "payload" không nằm trong `ORDER BY`), theo nhiều cột, có chiều tăng/giảm và vị trí NULL. Bộ so sánh kiểu if/else cho mỗi hàng, cộng với lưu trữ cột, gây truy cập bộ nhớ ngẫu nhiên.
- Mục tiêu: sort **song song** và sort được **nhiều hơn RAM**, hiệu năng tốt trong bộ nhớ và **giảm dần mượt** khi vượt bộ nhớ.

## Thay đổi chính
- **Chuẩn hoá khoá thành chuỗi nhị phân** so được bằng `memcmp` (đảo bit theo chiều sắp, mã hoá NULL), nên dùng được **radix sort** trên byte.
- **Sort hai pha song song:** mỗi luồng sort phần dữ liệu nó gom bằng radix sort; rồi **cascade merge** (mỗi lần gộp hai khối, hiệu quả trong bộ nhớ) thay vì k-way merge (ít I/O hơn, kiểu truyền thống cho sort ngoài). Khi số khối ít hơn số luồng, dùng **Merge Path** (tìm điểm cắt bằng tìm nhị phân) để nhiều luồng cùng gộp một cặp khối.
- **Chuyển cột sang hàng** khi sort vì sắp lại cột payload từng cột một là truy cập ngẫu nhiên; việc chép đằng nào cũng phải làm. Dùng chung layout hàng với join và aggregation.
- **Ra đĩa nhờ buffer manager:** chuỗi độ dài thay đổi nằm ở heap riêng nhưng xếp theo hàng; khi block bị đẩy ra đĩa, con trỏ trong hàng được đổi thành offset (pointer swizzling) để đọc lại được.
- **Predication:** bỏ nhánh if/else trong vòng gộp để CPU không đoán sai nhánh.

## Kết quả (theo DuckDB)
- Hiệu năng giảm mượt khi dữ liệu vượt RAM, tận dụng SSD; theo họ các hệ khác hoặc hết bộ nhớ mà chết, hoặc chuyển sang chiến lược sort ngoài chậm hơn nhiều.

## Bài học cho SWE
- Biến phép so sánh phức tạp thành `memcmp` trên khoá chuẩn hoá mở đường cho thuật toán nhanh hơn (radix).
- Một máy được tận dụng triệt để (song song + tràn ra SSD có kiểm soát) đẩy xa thời điểm cần hệ phân tán.

## Liên quan
- [[duckdb-2025-sort-lan-hai]] · [[duckdb-2026-peg-parser]]
- [[scale-doc-truoc]]
