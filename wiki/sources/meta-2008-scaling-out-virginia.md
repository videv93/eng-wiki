---
type: "source"
company: "Meta"
year: 2008
year_note: "Ngày đăng 2008-08-20 (trong URL); data center Virginia phục vụ user đầu tiên khoảng chín tháng trước đó. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 62)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2008/08/20/core-infra/scaling-out/"
tags: "Second data center, MySQL replication, Memcache invalidation, Replication lag, Layer 7 routing, Read-your-writes, Single write region"
concepts: ["cache-va-invalidation", "do-tin-cay-va-multi-region", "failover-va-replica"]
fulltext: true
---
# Scaling Out (2008)

**[[meta]] · 2008 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2008/08/20/core-infra/scaling-out/)

> Số liệu là "theo Facebook", năm 2008.

## Bối cảnh
- Năm 2007 Facebook chỉ chạy ở các data center California. Lý do mở thêm data center ở Virginia: chủ yếu là latency (gửi một packet qua nước Mỹ mất khoảng 70 ms, nên user bờ Đông và châu Âu bị chậm), sau đó là sắp hết chỗ, sắp hết điện, và chỉ có một nơi thì một thảm hoạ có thể làm site chết lâu.
- Virginia dựng lại đúng mô hình ba tầng: web server, memcache, MySQL. MySQL ở Virginia là secondary, nhận replication từ primary ở California. Hai bài toán ở application layer: cache consistency và routing.

## Thay đổi chính
- **Cache consistency:** với một region, ghi database xong mới xoá key trong memcache nên lần đọc sau luôn lấy giá trị mới. Có secondary thì không còn đúng: replication lag thường dưới 1 giây nhưng lúc tải cao lên tới 20 giây. Nếu xoá key ở Virginia ngay khi ghi California, một lần đọc ở Virginia có thể lấy giá trị cũ từ secondary và nhét lại vào cache, giữ ở đó tới lần xoá sau.
- **Cách sửa:** sửa grammar của MySQL để câu query mang thêm danh sách key memcache (`MEMCACHE_DIRTY ...`). Khi secondary áp dụng câu đó từ replication stream thành công, chính nó xoá các key ở cache Virginia. Như vậy cache chỉ bị xoá sau khi dữ liệu mới đã có ở secondary; giá trị cũ trong cache có thể còn tới lúc đó, nhưng không bị "kẹt" nữa.
- **Page routing:** chỉ primary ở California nhận ghi. Load balancer chạy ở Layer 7, xem URI để gửi các trang "an toàn" (chỉ đọc: home, profile, ảnh) tới Virginia theo vị trí user; trang có ghi đi California.
- **Read-your-writes:** mỗi lần ghi đặt cookie có thời điểm ghi; trong 20 giây sau đó load balancer luôn gửi user về California, để user không thấy dữ liệu cũ hoặc đăng lại hai lần.

## Vì sao
- Trang đọc nhiều nhất không ghi gì, nên tách theo loại trang là đủ đơn giản. Đưa invalidation vào replication stream gắn việc xoá cache với đúng thời điểm dữ liệu tới secondary, thay vì đoán lag.
- Theo Facebook, một hai tháng đầu hệ cache consistency còn lỗi, có lúc phải chuyển traffic khỏi Virginia để sửa; chín tháng sau kiến trúc vẫn giữ nguyên. Giới hạn lớn còn lại là mọi lần ghi phải về một nơi.

## Bài học cho SWE
- Thêm replica ở xa thì invalidation phải theo thứ tự replication, không theo thời điểm ghi ở primary.
- Routing theo loại request (đọc/ghi) cộng một cửa sổ "vừa ghi thì về primary" là cách rẻ để có read-your-writes.
- Region thứ hai chỉ đọc vẫn là bước đầu tiên hợp lý; ghi ở nhiều nơi là bài toán khác hẳn.

## Liên quan
- [[cache-va-invalidation]] · [[do-tin-cay-va-multi-region]] · [[failover-va-replica]]
- [[meta-2008-scaling-memcached]] · [[meta-2011-project-triforce]] · [[meta-2010-outage-config-error]]
