---
type: "source"
company: "Meta"
year: 2014
year_note: "Ngày đăng 2014-09-15 (trong URL), bài công bố mã nguồn mở. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 60)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2014/09/15/web/introducing-mcrouter-a-memcached-protocol-router-for-scaling-memcached-deployments/"
tags: "mcrouter, memcached, Proxy, Consistent hashing, Replicated pool, Shadow traffic, Cold cache warmup, Reliable delete stream"
concepts: ["cache-va-invalidation", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# Introducing mcrouter: A memcached protocol router (2014)

**[[meta]] · 2014 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2014/09/15/web/introducing-mcrouter-a-memcached-protocol-router-for-scaling-memcached-deployments/)

> Bài công bố mã nguồn mở; số đo là "theo Facebook", năm 2014.

## Bối cảnh
- Khi cache chuyển từ tối ưu thành điều kiện bắt buộc, việc định tuyến tới hàng nghìn cache server trong hàng chục cluster trở thành một hệ phân tán riêng. Facebook đưa logic đó ra một proxy nói protocol memcached: mcrouter, lúc cao điểm xử lý gần 5 tỉ request/giây.

## Thay đổi chính
- **Đứng giữa trong suốt:** với client nó là memcached server, với server nó là client; không phải sửa client. Gom connection của nhiều client lại.
- **Định tuyến:** consistent hashing, định tuyến theo prefix key để tách workload, pool replicated (ghi mọi bản, đọc một bản theo client) khi một host không chịu nổi lượng đọc.
- **Route handle ghép được:** cấu hình là đồ thị các module nhỏ (all-sync, all-async, all-majority, failover...), đổi cấu hình lúc chạy không thêm latency.
- **Vận hành:** shadow traffic production sang pool mới để thử phần cứng, warm-up cluster lạnh từ cluster ấm, failover nhanh khi host không trả lời (phân biệt lỗi mềm và cứng), throttle theo host/pool/cluster.
- **Delete stream tin cậy:** với look-aside cache, delete không tới được đích thì ghi ra đĩa rồi replay bất đồng bộ, để cache cuối cùng vẫn nhất quán.

## Vì sao
- Gom chính sách vào một proxy dùng chung thay vì để mỗi client tự làm. Instagram chạy mcrouter trên AWS trước khi sang hạ tầng Facebook.

## Bài học cho SWE
- Invalidation phải được giao tới nơi, kể cả khi đích đang lỗi.

## Liên quan
- [[cache-va-invalidation]] · [[nen-tang-noi-bo-cho-service]]
- [[meta-2008-scaling-memcached]] · [[meta-2013-tao]] · [[meta-2022-cache-made-consistent]]
