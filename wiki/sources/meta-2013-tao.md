---
type: "source"
company: "Meta"
year: 2013
year_note: "Ngày đăng 2013-06-25 (trong URL). Bài ngoài sheet; bài tóm tắt paper USENIX ATC 2013, TAO đã chạy production từ khoảng 2009."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2013/06/25/core-infra/tao-the-power-of-the-graph/"
tags: "TAO, Social graph, Objects and associations, Memcache, MySQL, Follower/leader cache, Eventual consistency, Shard, Read-after-write"
concepts: ["chon-database-theo-workload", "cache-va-invalidation", "sharding-va-tach-database"]
fulltext: true
---
# TAO: the power of the graph (2013)

**[[meta]] · 2013 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2013/06/25/core-infra/tao-the-power-of-the-graph/)

> Số liệu và nhận định ghi "theo Facebook". Phần "vì sao cache khó nhất quán" của TAO xem thêm [[meta-2022-cache-made-consistent]].

## Bối cảnh
- Khối lượng đọc rất lớn, dữ liệu là đồ thị khó chia, và vài item (ảnh người nổi tiếng) có spike request. News Feed phải dựng ngay trong vài trăm ms, nên không thể tính trước.
- Trước TAO, web server dùng API đối tượng/quan hệ do client viết trên memcache và MySQL. Giới hạn: thêm một edge vào list làm mất cả item trong cache; đọc một list phải kéo cả list qua network; khó giữ cache nhất quán; chống thundering herd cần phối hợp phân tán mà memcache lúc đó không có.

## Thay đổi chính
- **Một service riêng từ đầu 2009:** TAO ("Associations and Objects") lưu object có kiểu và association (edge) có kiểu, nhóm theo nguồn; theo bài, chạy với hơn một tỉ đọc và hàng triệu ghi mỗi giây.
- **API cố ý nhỏ:** object create/set/get/delete; association có thuộc tính time (để tối ưu working set); point query, range query theo thời gian, count. Không có duyệt đồ thị phức tạp và không có set intersection phía server; client tự ghép bằng query đơn giản.
- **Kiến trúc:** các cluster đặt theo địa lý, chia lớp lưu bền (MySQL) và cache layer RAM/Flash để scale riêng. Dữ liệu chia thành **hàng trăm nghìn shard**, mỗi shard một MySQL database. Mỗi vùng có hai cache layer: follower (client nói chuyện) và leader (nói chuyện với MySQL); ghi đi qua follower tới leader (write-through), leader giữ cache nhất quán trong vùng.
- **Hot spot:** dời hoặc nhân bản shard giữa server để san tải; có thể gán các object liên quan vào cùng shard để giảm giao tiếp.
- **Consistency:** mặc định eventual consistency; chọn vì CAP và vì với nhiều sản phẩm mất consistency đỡ tệ hơn mất availability. Mỗi shard có một primary region, các region khác chuyển tiếp ghi về đó, replication bằng MySQL; có thể đổi primary region tự động khi một MySQL hỏng. Use case cần strong consistency chấp nhận tốn hơn.

## Vì sao
- Theo bài, API đơn giản giúp kỹ sư sản phẩm tự chia việc hợp lý giữa application server, data store và network, và schema đổi được mà không cần thao tác vận hành.

## Bài học cho SWE
- Khi cache phía client làm tốn network và khó nhất quán, chuyển logic sang một service có API hẹp.
- Chia lớp "cache nhiều tầng + database chia shard" và cho phép gán shard thủ công để giảm hot spot.

## Liên quan
- [[chon-database-theo-workload]] · [[cache-va-invalidation]] · [[sharding-va-tach-database]]
- [[meta-2022-cache-made-consistent]] · [[meta-2014-link-imbalance-metastable]] · [[meta-2013-wormhole-pubsub]]
