---
type: "company"
name: "DuckDB Labs"
years: "2021–2026"
sources: 6
---
# DuckDB Labs

## Mạch tiến hoá
DuckDB Labs có ba nguồn trong wiki, đều năm 2026 và đều là nhà cung cấp viết về format lakehouse. Lập luận chung: metadata của lake nên nằm trong một database (catalog) thay vì rải thành file trên object storage. Data inlining ghi thay đổi nhỏ (dưới 10 dòng) thẳng vào catalog rồi flush thành một file khi checkpoint; theo benchmark của họ, streaming vào lake nhanh hơn Iceberg hai bậc [[duckdb-2026-ducklake-data-inlining]]. DuckLake 1.0 (4/2026), một năm sau manifesto, cam kết tương thích ngược; 68 trên 108 PR để lên 1.0 là sửa tính đúng dưới ghi đồng thời và các đường dọn dẹp [[duckdb-2026-ducklake-1-0]]. Một bài giải phẫu bảng Iceberg cho thấy phía bên kia: mọi file bất biến, catalog chỉ giữ con trỏ, mỗi commit thêm manifest nên ghi nhỏ nhiều làm chậm đọc [[duckdb-2026-ben-trong-bang-iceberg]]. Ở tầng SQL, parser mượn từ PostgreSQL năm 2018 được thay dần bằng parser PEG, giữ nguyên AST cho phần sau, và thành mặc định ở v2.0 năm 2026 [[duckdb-2026-peg-parser]]. Toán tử sort được thiết kế lại hai lần: 2021 để chạy song song và vượt RAM [[duckdb-2021-sort-ngoai]], 2025 để dùng chung layout tràn đĩa với join và aggregation [[duckdb-2025-sort-lan-hai]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2018 | 1. Khởi đầu | Dùng parser và grammar lấy từ PostgreSQL ngay từ commit đầu tiên (bài 2026). | [[duckdb-2026-peg-parser]] |
| 2021 | 2. Tăng trưởng | Sort song song vượt RAM: khoá chuẩn hoá + radix, cascade merge, Merge Path, pointer swizzling. | [[duckdb-2021-sort-ngoai]] |
| 2025 | 4. Điều chỉnh | Sort viết lại lần hai trên layout tràn đĩa chung: k-way merge, Vergesort/Ska/pdqsort; nhanh 2–10 lần. | [[duckdb-2025-sort-lan-hai]] |
| 2026 | 3. Quy mô lớn | (Nhà cung cấp) Data inlining: ghi nhỏ vào database catalog, flush ra Parquet khi checkpoint; chèn 5,2 lần, aggregation 926 lần nhanh hơn không inline. | [[duckdb-2026-ducklake-data-inlining]] |
| 2026 | 3. Quy mô lớn | DuckLake 1.0: spec ổn định, inlining mặc định cho cả delete/update, sorted tables, bucket partitioning; 68/108 PR là sửa tính đúng. | [[duckdb-2026-ducklake-1-0]] |
| 2026 | 3. Quy mô lớn | Giải phẫu bảng Iceberg: catalog giữ con trỏ, metadata → manifest list → manifest → Parquet và file xoá; commit là dời con trỏ có điều kiện. | [[duckdb-2026-ben-trong-bang-iceberg]] |
| 2026 | 4. Điều chỉnh | Parser PEG thành mặc định ở v2.0 sau các bước autocomplete (v1.2) và opt-in (v1.5); giữ nguyên AST, packrat chống backtracking hàm mũ, grammar mở rộng lúc chạy. | [[duckdb-2026-peg-parser]] |

## Concept liên quan
- [[batching-va-round-trip]]
- [[cdc-va-lakehouse]]
- [[migration-khong-downtime]]
- [[pipeline-du-lieu-va-analytics]]
- [[scale-doc-truoc]]
- [[tach-compute-va-storage]]
