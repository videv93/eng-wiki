---
type: "company"
name: "Tiger Data"
years: "2026–2026"
sources: 3
---
# Tiger Data

## Mạch tiến hoá
Tiger Data (trước là Timescale) là nhà cung cấp Postgres cho time-series; cả hai nguồn trong wiki là bài hướng dẫn kiêm quảng bá, nên mọi nhận định là theo Tiger Data. Chủ đề chung là **mặt ghi của index**: trên Postgres 16 mặc định, bảng 3 index sinh 4 bản ghi WAL mỗi dòng, khoảng 345 byte WAL cho dòng 40 byte, và khoảng 70% WAL là bảo trì index [[tigerdata-2026-chi-phi-mot-insert]]. Bài thứ hai biến điều đó thành quy trình quyết định: đo lợi ích bằng số buffer trong EXPLAIN, đo chi phí theo cột đầu của index (rải chèn hay dồn chèn), rồi so trần ingest có index với đỉnh tải [[tigerdata-2026-composite-index-chi-phi-ghi]]. Cả hai kết thúc bằng lời giới thiệu engine cột và hypertable của họ. Một bài hướng dẫn cùng năm chỉ cách đo kích thước dòng thật và trần ghi trước khi deploy [[tigerdata-2026-sizing-bang-iiot]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 2. Tăng trưởng | (Nhà cung cấp) Đo write amplification của một insert: 4 bản ghi WAL/dòng với 3 index, khoảng 70% WAL là bảo trì index; bốn cách giảm theo rủi ro. | [[tigerdata-2026-chi-phi-mot-insert]] |
| 2026 | 2. Tăng trưởng | (Nhà cung cấp) Composite index có đáng chi phí ghi: buffer tiết kiệm vs mật độ lá 57,6%, WAL thêm, trần ingest −7,8%; so với đỉnh ingest. | [[tigerdata-2026-composite-index-chi-phi-ghi]] |
| 2026 | 2. Tăng trưởng | Sizing bảng IIoT: 20 byte dữ liệu thành 95,6 byte với một index; trần ghi đo trên bảng đã nạp; chi phí tích luỹ theo bình phương thời gian giữ. | [[tigerdata-2026-sizing-bang-iiot]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[query-planner-va-hieu-nang-truy-van]]
