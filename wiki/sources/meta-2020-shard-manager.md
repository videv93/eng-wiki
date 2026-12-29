---
type: "source"
company: "Meta"
year: 2020
year_note: "Ngày đăng 2020-08-24 (trong URL); Shard Manager đã chạy khoảng chín năm. Bài ngoài sheet."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2020/08/24/production-engineering/scaling-services-with-shard-manager/"
tags: "Shard Manager, Sharding platform, add_shard/drop_shard, Intent-based spec, Constrained optimization, TaskControl, Shard scaling, Control plane"
concepts: ["sharding-va-tach-database", "nen-tang-noi-bo-cho-service", "data-placement-va-locality"]
fulltext: true
---
# Scaling services with Shard Manager (2020)

**[[meta]] · 2020 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2020/08/24/production-engineering/scaling-services-with-shard-manager/)

> Số liệu 2020 và nhận định ghi "theo Facebook"; theo họ, đây là nền tảng sharding tổng quát duy nhất đạt quy mô này.

## Bối cảnh
- Nhiều team ở Facebook tự viết giải pháp sharding riêng: thường làm được failover nhưng load balancing rất hạn chế, nên reliability kém và vận hành tốn công.
- Hashing đơn giản (`hash(key) % n`) làm xáo trộn dữ liệu khi thêm server; consistent hashing đỡ hơn nhưng cần key mịn và khó đặt ràng buộc (ví dụ dữ liệu người dùng EU nằm ở EU). Cách còn lại là chia dữ liệu thành shard rõ ràng rồi **tính toán** việc gán shard cho server, kèm nhiều replica với vai trò khác nhau.

## Thay đổi chính
- **Một nền tảng chung** quản lý hàng chục triệu shard trên hàng trăm nghìn server, hàng trăm application (từ counter service nhỏ tới storage dùng Paxos).
- **Chỉ cần hai hàm:** application cài `add_shard` và `drop_shard`; shard là thứ "mờ" với Shard Manager (có thể là database instance, nhóm log, bucket dữ liệu). Chọn mỗi application vài trăm shard trên một server để cân bằng chất lượng load balancing và chi phí quản lý.
- **Ba loại application:** chỉ primary (67% số app nhưng chỉ 17% số server, kiểu worker xử lý stream, đảm bảo tối đa một primary), chỉ secondaries (ví dụ ML inference tải model về rồi phục vụ) và primary cộng secondaries (storage như ZippyDB).
- **Khai báo ý định:** owner mô tả ràng buộc; nền tảng cho sẵn chịu lỗi, load balancing, **shard scaling** (tự chỉnh replication factor theo tải trung bình mỗi replica, có throttle) và an toàn vận hành. Dùng **bộ giải tối ưu có ràng buộc** tổng quát nên thêm chiến lược mới chỉ là thêm ràng buộc.
- **Phối hợp với Twine qua TaskControl:** sự kiện (update binary, bảo trì, nâng kernel) được đánh giá trước; bảo đảm mỗi shard luôn có ít nhất một replica khoẻ (hoặc đa số, với Paxos), và áp update tuần tự khi chạy song song sẽ làm shard không khả dụng.
- **Kiến trúc:** control plane tập trung, chia shard bên trong; mất control plane thì application chạy ở chế độ degraded với phân bổ hiện có. Client dùng chung routing library tra service discovery rồi gọi thẳng server, nên Shard Manager không nằm trên critical path.

## Vì sao
- Theo bài, tách các layer (host, container, shard, application) và thiết kế chung qua tín hiệu đi lên giúp từng lớp tiến hoá riêng mà vẫn an toàn khi vận hành.

## Bài học cho SWE
- Thay vì để mỗi team tự làm sharding, cung cấp interface hai hàm và khai báo ràng buộc; phần còn lại (failover, rebalance, scale replica, an toàn khi bảo trì) làm một lần.
- Chọn độ mịn shard theo cân bằng giữa chất lượng cân tải và chi phí quản lý.

## Liên quan
- [[data-placement-va-locality]]
- [[sharding-va-tach-database]] · [[nen-tang-noi-bo-cho-service]]
- [[meta-2019-twine]] · [[meta-2021-zippydb]] · [[meta-2013-tao]]
