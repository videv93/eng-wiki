---
type: "source"
company: "Grab"
year: 2017
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày. Hành vi mô tả là của Redis 2.x."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.grab.com/a-key-expired-in-redis-you-wont-believe-what-happened-next"
tags: "Redis, TTL, Replica, ElastiCache"
concepts: ["cache-va-invalidation", "failover-va-replica"]
fulltext: true
---
# Key Redis đã hết hạn nhưng replica vẫn trả dữ liệu (Grab, 2017)

**[[grab]] · 2017 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineering.grab.com/a-key-expired-in-redis-you-wont-believe-what-happened-next)

> Số liệu là theo Grab, 2017. Bài dùng từ đùa “Unicorn” thay cho tên dữ liệu thật.

## Bối cảnh
Cộng TTL của mọi cache layer thì một thay đổi phải tới người dùng trong khoảng 11 phút. Thực tế có khi mất 60 phút, và API trả dữ liệu cũ tới 45 phút. Redis của API có một master chỉ nhận ghi và hai replica chỉ để đọc, giữ khoảng 5,6 triệu key.

## Thử nghiệm
Trên replica, chờ một key đếm TTL về 0 rồi `GET`: **vẫn ra dữ liệu**. `GET` key đó trên master thì rỗng, và sau đó replica cũng rỗng.

## Cơ chế
1. Replica của Redis 2.x không tự xoá key hết hạn. Nó chờ lệnh `DEL` từ master, kể cả khi biết key đã hết hạn.
2. Master chỉ gửi `DEL` khi nó phát hiện key hết hạn, theo hai cách.
3. **Bị động:** có người đọc key đó trên master. Grab không đọc từ master nên cách này không xảy ra.
4. **Chủ động:** 10 lần mỗi giây, master lấy ngẫu nhiên 20 key có TTL để kiểm tra. Nó chỉ lặp lại ngay khi hơn 25% mẫu đã hết hạn.

Vì vậy luôn có thể còn tới khoảng 25% key hết hạn nằm lại. Grab ước tính với số key này, dọn hết mất ít nhất 110 giờ.

## Cách xử lý
Bản Redis mới hơn đã sửa: replica dùng đồng hồ của mình để trả rỗng. Cái giá là nếu đồng hồ replica chạy nhanh hơn master thì key có thể hết hạn sớm. Grab rút ra là phải nâng cấp Redis thường xuyên hơn.

Bài không nêu họ đã nâng cấp hay đổi cách đọc ra sao.

## Bài học cho SWE
- Khi đọc cache từ replica thì thử TTL ngay trên replica (vì luật hết hạn ở đó có thể khác master).
- Khi dữ liệu có hạn chót để cập nhật thì invalidate chủ động, đừng chỉ dựa vào TTL (vì TTL qua nhiều cache layer cộng dồn).

## Liên quan
- [[cache-va-invalidation]] · [[failover-va-replica]]
- [[heroku-2018-rolling-redis-fleet]] · [[allegro-2024-couchbase-ttl-replication-lag]] (cũng là TTL với replica)
