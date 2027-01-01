---
type: "company"
name: "Snowflake"
years: "2026–2026"
sources: 2
---
# Snowflake

## Mạch tiến hoá
Nguồn đầu tiên của Snowflake trong wiki là bài về write path của Adaptive Warehouses (2026): micro-partition bất biến làm sửa nhỏ thành viết lại lớn, nên họ ghi delta + bitmap, dùng lại thống kê cột, rồi chồng I/O với CPU khi chờ I/O lộ ra; một MERGE từ 6 phút 28 giây còn 28 giây, theo Snowflake có phần nhờ phần cứng mới [[snowflake-2026-adaptive-warehouses]]. Một bài khác cùng năm mô tả optimizer mượn feedback thực thi giữa các truy vấn có chung mảnh plan [[snowflake-2026-optima-planning]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 3. Quy mô lớn | (Nhà cung cấp) Adaptive write path: ghi delta, dùng lại thống kê, prefetch + cache metadata, xếp cột theo workload; byte ghi giảm 545 lần trong một MERGE. | [[snowflake-2026-adaptive-warehouses]] |
| 2026 | 3. Quy mô lớn | Optima Planning học xuyên truy vấn: hash plan fragment/operator, mượn số dòng thật từ truy vấn khác; 19 join từ gần 2 giờ xuống 30 giây. | [[snowflake-2026-optima-planning]] |

## Concept liên quan
- [[olap-va-query-engine]]
- [[pipeline-du-lieu-va-analytics]]
- [[query-planner-va-hieu-nang-truy-van]]
- [[tach-compute-va-storage]]
