---
type: "company"
name: "ScyllaDB"
years: "2026–2026"
sources: 1
---
# ScyllaDB

## Mạch tiến hoá
Nguồn duy nhất của ScyllaDB trong wiki là bài tổng kết series điều tra hiệu năng I/O trên instance NVMe (AWS i7i, 2026): firmware báo sai sector vật lý làm công cụ đo đánh giá thấp đĩa và IO Scheduler dùng đĩa như model kém hơn; XFS block 1K trên NVMe 4K gây read-modify-write; và ở tầng ứng dụng, kích thước request cùng số request đang bay quyết định có bão hoà được thiết bị hay không [[scylladb-2026-storage-io-pitfalls]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 3. Quy mô lớn | (Nhà cung cấp) Checklist I/O ba tầng: sector size báo sai (−25% IOPS đọc, −42% ghi), XFS 4K, fallocate/truncate, Little's Law, request 128K. | [[scylladb-2026-storage-io-pitfalls]] |

## Concept liên quan
- [[batching-va-round-trip]]
- [[chi-phi-ha-tang]]
- [[load-shedding-va-backpressure]]
