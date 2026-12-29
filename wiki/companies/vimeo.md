---
type: "company"
name: "Vimeo"
years: "2016–2016"
sources: 1
---
# Vimeo

## Mạch tiến hoá
Nền tảng video. Nguồn duy nhất trong wiki (2016) kể cách đưa consistent hashing có trần tải vào HAProxy, để server cắt video vừa giữ được cache vừa không bị video hot làm quá tải [[vimeo-2016-bounded-load-consistent-hashing]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2015 | 2. Tăng trưởng | Bỏ consistent hashing, chia theo ít kết nối nhất, thêm memcached dùng chung. | [[vimeo-2016-bounded-load-consistent-hashing]] |
| 2016 | 2. Tăng trưởng | Consistent hashing có trần tải, vào HAProxy 1.7. | [[vimeo-2016-bounded-load-consistent-hashing]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[hot-partition-va-thundering-herd]]
- [[service-mesh-va-load-balancing]]
