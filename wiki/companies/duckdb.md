---
type: "company"
name: "DuckDB Labs"
years: "2026–2026"
sources: 1
---
# DuckDB Labs

## Mạch tiến hoá
Nguồn duy nhất của DuckDB Labs trong wiki là bài về data inlining của DuckLake (2026): vì catalog là một database, thay đổi nhỏ (dưới 10 dòng) được ghi thẳng vào catalog thay vì thành file Parquet trên object storage, rồi flush thành một file khi checkpoint; theo benchmark của họ, streaming vào lake nhanh hơn Iceberg hai bậc vì không sinh file nhỏ [[duckdb-2026-ducklake-data-inlining]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 3. Quy mô lớn | (Nhà cung cấp) Data inlining: ghi nhỏ vào database catalog, flush ra Parquet khi checkpoint; chèn 5,2 lần, aggregation 926 lần nhanh hơn không inline. | [[duckdb-2026-ducklake-data-inlining]] |

## Concept liên quan
- [[batching-va-round-trip]]
- [[pipeline-du-lieu-va-analytics]]
- [[tach-compute-va-storage]]
