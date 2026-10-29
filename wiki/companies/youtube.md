---
type: "company"
name: "YouTube"
years: "2007–2007"
sources: 1
---
# YouTube

## Mạch tiến hoá
Nguồn duy nhất trong wiki là bản tóm tắt của HighScalability (2007) cho một talk của YouTube, nguồn thứ cấp với số liệu 2006–2007: 100 triệu lượt xem/ngày với một nhóm rất nhỏ, vòng lặp tìm và sửa bottleneck nhiều lần mỗi ngày. Video phổ biến lên CDN, video long tail phục vụ từ colo nơi cache ít tác dụng; thumbnail nhiều file nhỏ khó hơn video và được chuyển sang BigTable; database đi từ master + read slave sang shard theo user, giảm 30% phần cứng [[youtube-2007-highscalability-kien-truc]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2006 | 2. Tăng trưởng | (Qua HighScalability) 100 triệu lượt xem/ngày (7/2006); Python + MySQL + lighttpd; CDN cho video phổ biến, BigTable cho thumbnail; master + read slave → shard theo user. | [[youtube-2007-highscalability-kien-truc]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[sharding-va-tach-database]]
