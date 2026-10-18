---
type: "company"
name: "Cockroach Labs"
years: "2026–2026"
sources: 1
---
# Cockroach Labs

## Mạch tiến hoá
Nguồn duy nhất của Cockroach Labs trong wiki nói về bên trong storage engine Pebble của CockroachDB: từ v25.4 (bật trong benchmark nightly cuối 6/2025), value lớn được tách khỏi key ra blob file để compaction chỉ chép handle; theo Cockroach Labs, workload value 4 KiB tăng khoảng 47% throughput trên cùng phần cứng. Đây là bài của nhà cung cấp và số liệu do họ tự đo [[cockroach-2026-pebble-value-separation]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2025 | 4. Điều chỉnh | Value separation trong Pebble (v25.4): blob file, value handle, giới hạn reference depth, blob file rewrite (bài nhà cung cấp, đăng 1/2026). | [[cockroach-2026-pebble-value-separation]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
