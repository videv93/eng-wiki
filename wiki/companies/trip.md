---
type: "company"
name: "Trip.com"
years: "2024–2024"
sources: 1
---
# Trip.com

## Mạch tiến hoá
Công ty đặt phòng và vé máy bay. Nguồn duy nhất trong wiki (2024) kể platform log của cả công ty: Elasticsearch từ 2012, sang ClickHouse xong năm 2022, rồi tách thành nhiều cluster khi gần 30 PB [[trip-2024-logging-50pb-clickhouse]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2012 | 2. Tăng trưởng | Gom log cả công ty về một platform trên Elasticsearch. | [[trip-2024-logging-50pb-clickhouse]] |
| 2022 | 3. Quy mô lớn | Chuyển xong sang ClickHouse, giữ nguyên Kibana; sau đó chia bảng theo ngày trên nhiều cluster. | [[trip-2024-logging-50pb-clickhouse]] |

## Concept liên quan
- [[observability-va-monitoring]]
- [[olap-va-query-engine]]
