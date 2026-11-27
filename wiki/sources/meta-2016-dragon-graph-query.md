---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-03-18 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 73, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Dữ liệu & lưu trữ"
url: "https://engineering.fb.com/2016/03/18/data-infrastructure/dragon-a-distributed-graph-query-engine/"
tags: "Dragon, TAO, Social graph, Multi-hop query, Partial index, RocksDB, Inverted index, Denormalization, Graph partitioning, Fan-out, Social Hash"
concepts: ["query-planner-va-hieu-nang-truy-van", "sharding-va-tach-database"]
fulltext: true
---
# Dragon: A distributed graph query engine (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2016/03/18/data-infrastructure/dragon-a-distributed-graph-query-engine/)

> Theo Facebook, 2016. Số liệu là theo Facebook. Tầng nằm dưới: [[meta-2013-tao]]; partition đồ thị bằng Giraph: [[meta-2014-giraph-graph-partitioning]].

## Bối cảnh
- Truy vấn social graph đi từ memcached + MySQL tới TAO, vốn tối ưu cho rất nhiều query một bước (lấy mọi edge một loại của một node). Đến 2016 có bài triệu like, video Live trăm nghìn comment trong vài phút; TAO lấy vài nghìn association một lúc, ví dụ comment chỉ sort theo timestamp trong RAM rồi application phải lật hàng nghìn comment để lọc theo ngôn ngữ. Query nhiều bước, nhiều dữ liệu thì latency cao.

## Thay đổi chính
- **Dragon** theo dõi cập nhật realtime của graph và dựng index để fetch, lọc, sắp lại ngay gần storage:
  1. Query lần đầu thì fallback về TAO để nạp dữ liệu vào RocksDB trên persistent storage; giữ dữ liệu mới nhất hoặc hay được hỏi.
  2. Key ghép theo cách hỏi, ví dụ `<PostID, Language>` hay `<Language, Score, CommentID>`, seek thẳng tới phần cần.
  3. **Partial index:** chỉ ghi edge chính (Alice → uploaded → Photo) rồi dựng index theo cách điều hướng, và chỉ khi đáng (post 10 comment thì scan bằng TAO là đủ). Trước đó một lần upload ảnh ghi khoảng 20 edge; dữ liệu tăng 20 lần trong sáu năm, khoảng nửa là edge. Nhờ partial index và filter/orderby trong query language, index được một hệ lớn hơn khoảng 150 lần; 90% query phục vụ từ cache.
- **Socially aware inverted index:** profile cơ bản của bạn bè (tên, sinh nhật) đọc nhiều ghi ít nên được denormalize ra mọi host phụ trách một người bạn. Inverted index (ai đã like Shakira) đặt những người bạn cùng một cluster bạn bè (gia đình, đồng nghiệp) trên cùng host; theo số liệu ban đầu, có thể giảm 30% block read và khoảng 7% CPU so với bản Dragon trước chưa dùng inverted index. Partition graph offline theo friend edge, kèm kỹ thuật tối ưu fan-out: fan-out thấp hơn 3 lần so với shard ngẫu nhiên.
- Hai biến thể: index-only shard y như MySQL/TAO; biến thể cho query "bạn tôi làm X" cần aggregator tier và update service chuyển dữ liệu giữa hai cách shard. Cả hai dựa trên distributed log replay được với at-least-once. Khoảng 20 primitive (`assoc`, `filter`, `orderby`, `count`), UDF bằng Lua/JavaScript; query 1–2 ms.

## Vì sao
- Đẩy lọc và sắp xếp xuống gần storage tránh chuyển hàng nghìn edge qua network rồi lọc ở web tier. Cái giá bài nêu: index làm đọc nhanh nhưng ghi chậm; denormalize thì mỗi lần ghi phải nhân ra mọi host có bạn bè và có thể thất bại một phần (đánh đổi consistency và availability); query tổng phụ thuộc host chậm nhất (100 ms so với khoảng 10 ms), nên dùng nhiều core để song song.

## Bài học cho SWE
- Khi query phổ biến là lọc/sắp trên danh sách edge rất dài thì dựng index theo đúng cách hỏi nhưng chỉ cho danh sách đủ lớn (vì index nào cũng làm chậm write path).
- Khi query hay đi theo quan hệ có tính cluster (bạn bè) thì shard theo cluster thay vì ngẫu nhiên (vì fan-out và số block đọc giảm theo).

## Liên quan
- [[query-planner-va-hieu-nang-truy-van]] · [[sharding-va-tach-database]]
- [[meta-2013-tao]] · [[meta-2014-giraph-graph-partitioning]] · [[meta-2015-rocksdb-osquery]]
