---
type: "company"
name: "Stream (GetStream)"
years: "2026–2026"
sources: 1
---
# Stream (GetStream)

## Mạch tiến hoá
Stream là nhà cung cấp API feed, chat và video; nguồn duy nhất trong wiki (9/2026) là bài tiếp thị cho app giao dịch nhưng có mô tả kiến trúc: feed fan-out on read có cache kết quả trong TiKV với cursor theo từng nguồn, nhiều cache layer chống stampede, chat qua edge, video cascade SFU, kèm benchmark tự chạy [[getstream-2026-realtime-trading]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 3. Quy mô lớn | Materialized feed (pull + cache trong TiKV, cursor theo nguồn), singleflight, cuckoo filter, edge cho chat, SFU cascade; benchmark 4,5 triệu user đồng thời, đọc p50 khoảng 15 ms (tự đo). | [[getstream-2026-realtime-trading]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[hot-partition-va-thundering-herd]]
- [[realtime-va-fan-out]]
