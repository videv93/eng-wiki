---
type: "company"
name: "Cockroach Labs"
years: "2016–2026"
sources: 4
---
# Cockroach Labs

## Mạch tiến hoá
Bài 2026 của Cockroach Labs nói về bên trong storage engine Pebble của CockroachDB: từ v25.4 (bật trong benchmark nightly cuối 6/2025), value lớn được tách khỏi key ra blob file để compaction chỉ chép handle; theo Cockroach Labs, workload value 4 KiB tăng khoảng 47% throughput trên cùng phần cứng. Đây là bài của nhà cung cấp và số liệu do họ tự đo [[cockroach-2026-pebble-value-separation]]. Năm 2025, vector index được dựng sao cho khớp đơn vị range sẵn có để thừa hưởng split và rebalance [[cockroach-2025-cspann-vector-index]]. Cùng năm, họ đề xuất benchmark đo hiệu năng dưới lỗi (bảo trì, disk stall, phân vùng, mất zone/region) thay vì chỉ trong điều kiện lý tưởng [[cockroach-2025-stress-test-resilience]]. Từ 2016, CockroachDB xử lý lệch giờ bằng cách cho giao dịch đọc lại, thay vì chờ khi ghi như Spanner [[cockroach-2016-khong-can-atomic-clock]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2016 | 3. Quy mô lớn | (Nhà cung cấp) Serializable không cần atomic clock: khoảng không chắc chắn và chạy lại khi đọc. | [[cockroach-2016-khong-can-atomic-clock]] |
| 2025 | 4. Điều chỉnh | Value separation trong Pebble (v25.4): blob file, value handle, giới hạn reference depth, blob file rewrite (bài nhà cung cấp, đăng 1/2026). | [[cockroach-2026-pebble-value-separation]] |
| 2025 | 3. Quy mô lớn | (Nhà cung cấp) Vector index C-SPANN: cây K-means phân tầng trong range, RaBitQ, mỗi tenant một cây; preview ở 25.2. | [[cockroach-2025-cspann-vector-index]] |
| 2025 | 3. Quy mô lớn | (Nhà cung cấp) Benchmark "Performance under Adversity": bảy giai đoạn lỗi trên tải TPC-C; admission control, WAL failover, leader lease. | [[cockroach-2025-stress-test-resilience]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[dong-ho-va-thoi-gian]]
- [[giao-dich-phan-tan]]
- [[ha-tang-tim-kiem]]
- [[hot-partition-va-thundering-herd]]
- [[kiem-thu-do-tin-cay]]
- [[load-shedding-va-backpressure]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[storage-engine]]
- [[vector-search-va-index-ann]]
