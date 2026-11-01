---
type: "source"
company: "Meta"
year: 2013
year_note: "Ngày đăng 2013-06-13 (trong URL). Bài ngoài sheet."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2013/06/13/core-infra/wormhole-pub-sub-system-moving-data-through-space-and-time/"
tags: "Wormhole, Pub/sub, MySQL binlog, UDB, Cache invalidation, At-least-once, Per-shard stream, Rewind, Caravan"
concepts: ["event-driven-va-message-queue", "cache-va-invalidation"]
fulltext: true
---
# Wormhole pub/sub system (2013)

**[[meta]] · 2013 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2013/06/13/core-infra/wormhole-pub-sub-system-moving-data-through-space-and-time/)

> Số liệu và nhận định ghi "theo Facebook".

## Bối cảnh
- Mỗi thay đổi ở user database (UDB) phải đến cache, các service như Graph Search và data warehouse, trong và giữa các data center. Cần một pub/sub đáng tin cậy cho việc đó.

## Thay đổi chính
- **Đi theo binary log của database:** producer nhét message vào cùng transaction ghi UDB; publisher đọc binlog, tách message, đẩy thành stream; consumer đăng ký. Message chỉ vào binlog khi thao tác database thành công, nên atomicity có sẵn.
- **Một stream cho mỗi shard:** thứ tự chỉ đảm bảo trong shard, lỗi một shard không kéo cả hệ thống.
- **Rewind:** consumer có checkpoint và quay lại điểm cũ khi lỗi. Giao **at-least-once, in-order**; khi backlog sau outage dài, consumer có thể chạy stream real-time trước và xử lý backlog song song, rồi giải quyết xung đột bằng versioning.
- **Rẻ cho nguồn:** gộp subscription vào ít "caravan", lọc ở phía server, nối chuỗi publisher qua link đắt.
- **Quy mô (theo Facebook, 2013):** hơn **1 nghìn tỉ message/ngày** riêng UDB; CPU UDB giảm 40%, I/O giảm 60%, latency vào warehouse từ một ngày xuống vài giây.

## Vì sao
- Update synchronous xuyên data center hy sinh availability; stream bất đồng bộ chỉ thêm vài ms. Lợi lớn nhất: cache nhất quán hơn giữa data center và nạp dữ liệu giao dịch vào warehouse theo thời gian thực.

## Bài học cho SWE
- Ghi sự kiện cùng transaction với dữ liệu rồi đọc từ log giải bài toán dual write một cách sạch.
- Chia stream theo shard, có rewind và versioning, thay vì đòi thứ tự toàn cục.


## Liên quan
- [[event-driven-va-message-queue]] · [[cache-va-invalidation]]
- [[meta-2013-tao]] · [[meta-2022-cache-made-consistent]]
