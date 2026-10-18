---
type: "company"
name: "Snowflake"
years: "2026–2026"
sources: 1
---
# Snowflake

## Mạch tiến hoá
Nguồn duy nhất của Snowflake trong wiki là bài về đường ghi của Adaptive Warehouses (2026): micro-partition bất biến làm sửa nhỏ thành viết lại lớn, nên họ ghi delta + bitmap, dùng lại thống kê cột, rồi chồng I/O với CPU khi chờ I/O lộ ra; một MERGE từ 6 phút 28 giây còn 28 giây, theo Snowflake có phần nhờ phần cứng mới [[snowflake-2026-adaptive-warehouses]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 3. Quy mô lớn | (Nhà cung cấp) Adaptive write path: ghi delta, dùng lại thống kê, prefetch + cache metadata, xếp cột theo workload; byte ghi giảm 545 lần trong một MERGE. | [[snowflake-2026-adaptive-warehouses]] |

## Concept liên quan
- [[pipeline-du-lieu-va-analytics]]
- [[tach-compute-va-storage]]
