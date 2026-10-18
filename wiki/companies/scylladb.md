---
type: "company"
name: "ScyllaDB"
years: "2026–2026"
sources: 5
---
# ScyllaDB

## Mạch tiến hoá
ScyllaDB trong wiki là các bài kỹ thuật năm 2026 của nhà cung cấp. Series ba phần về I/O trên instance NVMe (AWS i7i): một giá trị mặc định `INT_MAX` trong IO Scheduler bóp băng thông ở khoảng 8,5 GB/s [[scylladb-2026-bigger-instances-khong-scale]]; sau khi sửa, throughput ghi lại giảm vì XFS block 1K (do script cài đặt đặt) làm request căn lệch và đĩa phải read-modify-write [[scylladb-2026-ghi-xuong-dia-xfs]]; phần tổng kết gom thành checklist ba tầng đĩa, filesystem, ứng dụng [[scylladb-2026-storage-io-pitfalls]]. Từ việc giám sát IO stack, họ đề xuất integrated gauge (tích phân giá trị theo thời gian) cho các đại lượng dao động nhanh như độ dài hàng đợi [[scylladb-2026-integrated-gauges-io]]. Một driver Rust cho API tương thích DynamoDB cân tải phía client thay vì dồn vào một endpoint như SDK của AWS [[scylladb-2026-rust-driver-dynamodb]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 3. Quy mô lớn | (Nhà cung cấp) Checklist I/O ba tầng: sector size báo sai (−25% IOPS đọc, −42% ghi), XFS 4K, fallocate/truncate, Little's Law, request 128K. | [[scylladb-2026-storage-io-pitfalls]] |
| 2026 | 3. Quy mô lớn | (Nhà cung cấp, phần 1) IOTune đo thiếu trên i7i lớn: `INT_MAX` mặc định vào công thức fair queue khi không cấu hình, trần khoảng 8,5 GB/s; sửa một dòng. | [[scylladb-2026-bigger-instances-khong-scale]] |
| 2026 | 3. Quy mô lớn | (Nhà cung cấp, phần 2) Ghi giảm khoảng 10%: firmware báo sai sector, XFS block 1K làm request 128K căn lệch → read-modify-write; format XFS 4K. | [[scylladb-2026-ghi-xuong-dia-xfs]] |
| 2026 | 3. Quy mô lớn | (Nhà cung cấp) Integrated gauge cho độ dài hàng đợi IO của Seastar: cộng dồn giá trị × thời gian, `rate()` ra trung bình. | [[scylladb-2026-integrated-gauges-io]] |
| 2026 | 3. Quy mô lớn | (Nhà cung cấp) Driver Rust cho Alternator: cân tải phía client (round-robin/key affinity), bỏ header thừa; throughput hơn SDK AWS khoảng 58%. | [[scylladb-2026-rust-driver-dynamodb]] |

## Concept liên quan
- [[batching-va-round-trip]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[hot-partition-va-thundering-herd]]
- [[load-shedding-va-backpressure]]
- [[observability-va-monitoring]]
