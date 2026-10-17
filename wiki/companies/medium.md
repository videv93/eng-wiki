---
type: "company"
name: "Medium"
years: "2015–2015"
sources: 1
---
# Medium

## Mạch tiến hoá
Năm 2015 Medium gặp throttle trên DynamoDB dù tổng capacity còn dư, vì capacity bị chia cho các partition ẩn; họ tự dựng access log qua ELK để tìm key nóng [[medium-2015-hotspot-dynamodb]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2015 | 2. Tăng trưởng | Phát hiện hot key trên DynamoDB bằng access log tự ghi + ELK. | [[medium-2015-hotspot-dynamodb]] |

## Concept liên quan
- [[hot-partition-va-thundering-herd]]
