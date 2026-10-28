---
type: "source"
company: "Twitter"
year: 2010
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
url: "https://blog.twitter.com/engineering/en_us/a/2010/announcing-snowflake"
tags: "Database, ID"
concepts: ["sinh-id-phan-tan", "sharding-va-tach-database"]
fulltext: false
read_via: browser   # blog.twitter.com → blog.x.com chặn crawler; đã đọc toàn văn qua trình duyệt ngày 2026-10-16
---
# Announcing Snowflake

**[[twitter]] · 2010 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://blog.twitter.com/engineering/en_us/a/2010/announcing-snowflake)

## Bối cảnh
- 6/2010. Dữ liệu online chủ yếu trên MySQL: từ một instance nhỏ thành một instance lớn rồi thành nhiều cluster lớn. Twitter đang thay dần bằng **Cassandra** hoặc **MySQL shard ngang (qua Gizzard)**.
- Cả Cassandra lẫn MySQL đã shard đều không có cách sinh ID duy nhất có sẵn.

## Thay đổi chính
- **Yêu cầu:**
  - Hàng chục nghìn ID/giây, high availability, nên chọn cách **không phối hợp** (uncoordinated).
  - *Gần như* sắp theo thời gian ("k-sorted"): tweet đăng cách nhau dưới ~1 giây thì ID cũng gần nhau, vì client sắp tweet theo ID.
  - Vừa 64 bit. Họ từng tăng số bit của tweet ID và đã khổ vì có hơn 100.000 codebase phụ thuộc.
- **Phương án bị loại:** ticket server MySQL kiểu Flickr (không đảm bảo thứ tự nếu không tự viết cơ chế đồng bộ lại); UUID (đều cần 128 bit); ZooKeeper sequential node (không đủ hiệu năng, và phối hợp làm giảm availability).
- **Giải pháp:** ID = **timestamp + số worker + sequence**. Sequence tính theo thread; số worker lấy qua ZooKeeper lúc khởi động (hoặc từ file config). Mã nguồn mở, lúc đó còn alpha, chưa chạy production.

## Vì sao
Theo Twitter: chuyển sang lưu trữ phân tán làm mất auto-increment, mà client lại phụ thuộc vào thứ tự ID. Phối hợp toàn cục làm giảm availability mà không được lợi gì thật.

## Bài học cho SWE
- **Đổi kích thước ID là việc cực đắt** khi nhiều hệ thống bên ngoài phụ thuộc vào nó. Chọn 64 bit ngay từ đầu.
- "Sắp xếp gần đúng" (k-sorted) đủ dùng và rẻ hơn nhiều so với thứ tự tuyệt đối.
- Snowflake về sau được dùng rộng rãi: Discord dùng Snowflake làm mọi ID ([[discord-2017-billions-messages]]); Instagram mượn ý tưởng nhưng đưa vào trong Postgres ([[instagram-2011-sharding-ids]]).

## Liên quan
- [[sinh-id-phan-tan]]
- [[sharding-va-tach-database]]
- [[twitter-2013-tweets-per-second]] (Snowflake trong bối cảnh tách storage)
