---
type: "company"
name: "Prometheus"
years: "2019–2026"
sources: 2
---
# Prometheus

## Mạch tiến hoá
Nguồn duy nhất của dự án Prometheus trong wiki là thay đổi giao thức remote read ở bản 2.13 (2019): thay vì gom toàn bộ kết quả chưa nén vào một message protobuf (tới 2,5 GB mỗi bên cho 10.000 series), server stream từng frame khoảng 1 MB chứa chính chunk nén của TSDB, nên bộ nhớ mỗi request gần như không đổi; Thanos là bên hưởng lợi chính [[prometheus-2019-remote-read-streaming]]. Năm 2026, Prometheus thêm chế độ ghi bỏ qua page cache cho compaction, để bộ nhớ của container dễ đoán hơn [[prometheus-2026-uncached-io]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 3. Quy mô lớn | Remote read dạng stream (STREAMED_XOR_CHUNKS): bộ nhớ khoảng 50 MB/request không đổi, latency giảm khoảng 2,5 lần; tương thích hai chiều. | [[prometheus-2019-remote-read-streaming]] |
| 2026 | 4. Điều chỉnh | Feature flag use-uncached-io: ghi chunk lúc compaction bằng direct I/O, page cache giảm 20–50%. | [[prometheus-2026-uncached-io]] |

## Concept liên quan
- [[load-shedding-va-backpressure]]
- [[observability-va-monitoring]]
