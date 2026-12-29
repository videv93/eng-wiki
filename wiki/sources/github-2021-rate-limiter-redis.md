---
type: "source"
company: "GitHub"
year: 2021
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://github.blog/engineering/infrastructure/how-we-scaled-github-api-sharded-replicated-rate-limiter-redis/"
tags: "Rate limiting, Redis, Lua, Replication"
concepts: ["load-shedding-va-backpressure"]
fulltext: true
---
# Rate limiter của GitHub API chuyển từ Memcached sang Redis (GitHub, 2021)

**[[github]] · 2021 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://github.blog/engineering/infrastructure/how-we-scaled-github-api-sharded-replicated-rate-limiter-redis/)

> Theo GitHub, 2021.

## Bối cảnh
Limiter cũ đếm trong Memcached dùng chung với cache ứng dụng. Kiến trúc Memcached sắp đổi thành mỗi data center một cluster, khiến limit sai khi request đi qua data center khác; và khi đầy, Memcached evict cả dữ liệu limit đang dùng, client được cấp cửa sổ mới.

## Thay đổi chính
- Redis, ứng dụng tự chọn shard theo key; mỗi shard một primary để ghi và nhiều replica để đọc (vì Redis bị giới hạn bởi CPU).
- Logic viết bằng Lua để thao tác atomic.
- Rollout bằng feature flag, tăng dần tỉ lệ client, quay lại được mà không cần deploy.
- Không chọn KV store trên MySQL vì sẽ thêm lượng ghi lớn vào primary vốn đã bận.

## Hai lỗi sau khi phát hành
- **`X-RateLimit-Reset` nhảy 1 giây:** timestamp được tính bằng TTL từ Redis cộng `Time.now` ở Ruby, thời gian giữa hai lệnh có thể vượt ranh giới giây. Sửa: lưu thẳng thời điểm reset, TTL đặt trễ hơn một giây chỉ để dọn key.
- **Bị từ chối mà header báo còn 5.000 lượt:** bước kiểm đọc replica, thấy cửa sổ cũ; replica Redis không tự xoá key hết hạn. Bước tăng đếm chạy trên primary, lại thấy cửa sổ mới. Sửa: ứng dụng tự kiểm hết hạn, và khi từ chối thì dựng header từ chính kết quả đọc đầu, không gọi database lần hai.

## Cái giá
Lưu thêm thời điểm reset làm dung lượng gần gấp đôi. Đếm chỉ tăng sau khi request xong (vì không tính phí `304`), nên còn ca client vượt limit lúc request cuối đang chạy.

## Bài học cho SWE
- Khi đọc replica rồi ghi primary trong cùng một quyết định thì coi dữ liệu replica có thể đã hết hạn (vì expiry do primary phát đi).
- Khi một giá trị trả cho client phải ổn định thì lưu nó, đừng tính lại từ hai đồng hồ (vì latency giữa hai lần đọc làm nó nhảy).

## Liên quan
- [[load-shedding-va-backpressure]]
