---
type: "company"
name: "Kuaishou"
years: "2020–2020"
sources: 1
---
# Kuaishou

## Mạch tiến hoá
App video ngắn của Trung Quốc. Nguồn duy nhất trong wiki (2020) kể các chỗ Flink hỏng ở quy mô lớn: RocksDB nghẽn CPU và đĩa, và job không hồi phục được vì các nguồn đọc lệch nhau [[kuaishou-2020-flink]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020 | 3. Quy mô lớn | Interval join trên RocksDB cho quảng cáo; điều tốc nguồn theo watermark khi đọc lại dữ liệu cũ. | [[kuaishou-2020-flink]] |

## Concept liên quan
- [[stream-processing]]
