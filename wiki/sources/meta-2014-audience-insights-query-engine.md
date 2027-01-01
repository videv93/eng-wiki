---
type: "source"
company: "Meta"
year: 2014
year_note: "Ngày đăng 2014-11-10 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 63)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2014/11/10/web/audience-insights-query-engine-in-memory-integer-store-for-social-analytics/"
tags: "Audience Insights, Query engine, Fan-out, Aggregator, Leaf, Bitmap index, Cumulative bitmap, Columnar layout, Tail latency, Partial results, GPU"
concepts: ["query-planner-va-hieu-nang-truy-van", "realtime-va-fan-out", "olap-va-query-engine"]
fulltext: true
---
# Audience Insights query engine: In-memory integer store for social analytics (2014)

**[[meta]] · 2014 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2014/11/10/web/audience-insights-query-engine-in-memory-integer-store-for-social-analytics/)

> Số liệu là "theo Facebook", năm 2014. Dữ liệu nạp từ pipeline [[meta-2009-hive]] mỗi ngày.

## Bối cảnh
- Audience Insights cho chủ Page xem số liệu tổng hợp, ẩn danh về một nhóm người. Một query phải quét hàng chục TB, có khi hàng tỉ lượt like Page để tính affinity, trong vài trăm ms.

## Thay đổi chính
- **Fan-out hai tầng, leaf không phụ thuộc nhau:** aggregator gửi query tới mọi data node, mỗi node chạy trên shard của nó rồi trả kết quả cục bộ. Dữ liệu chỉ là số nguyên ẩn danh, shard theo user: 1.024 shard trên 168 node mỗi cluster; mỗi shard nhận 35 GB raw, chiếm 8 GB memory và 4 GB flash. Ba region giống hệt nhau (504 node), vừa phục vụ traffic vừa dự phòng failover.
- **Cập nhật không phối hợp giữa shard:** batch hằng ngày từ HDFS dựng lại từng shard; một số index cập nhật lúc query. Theo bài, cluster vì thế chỉ loosely consistent và hội tụ dần.
- **Bitmap thay list user ID:** list ID buộc phải intersection khi lọc nhiều điều kiện, tốn trên dữ liệu lớn. Bitset một bit mỗi người biến lọc thành AND; bitmap cộng dồn nên lọc khoảng (25–44 tuổi) chỉ cần một XOR thay 20 phép OR. Attribute nhiều key (city gần một triệu) vẫn dùng index thường và đổi sang bitmap lúc query. Thời gian lọc từ khoảng 50 ms xuống dưới 5 ms.
- **Giảm chi phí group-by và cache miss:** đổi ID 64-bit thành index 32-bit liên tục trong shard để bỏ hash khi đếm; lưu attribute theo cột thay object mỗi user, vì nhảy qua hàng chục attribute làm CPU cache kém.
- Affinity tính candidate ở từng shard rồi chọn greedy; có GPU thì từ 2.500 ms xuống dưới 500 ms, tiết kiệm 90% CPU time.

## Vì sao
- Leaf chạy CPU-bound: p50, p75, p95, p99 là 9, 28, 363, 8.600 ms. Tail cao vì vài node chậm (máy lỗi, IO lúc nạp dataset) và vì query phức tạp chênh nhau nhiều.
- **Cắt node chậm, trả kết quả thiếu:** aggregator theo dõi thời gian, khi đủ node đã trả thì bỏ những node chậm hẳn so với số đã trả. Query của Audience Insights chịu được thiếu vài phần trăm node. p99 ở aggregator còn 769 ms (giảm hơn 90%); có cache thì p50 bằng 0 vì cache phục vụ hơn nửa request.
- Cái giá theo bài: kết quả dựa trên dưới 100% dữ liệu, và cluster không nhất quán tức thì.

## Bài học cho SWE
- Khi query fan-out tới hàng trăm leaf mà sản phẩm chịu được kết quả gần đúng thì cho aggregator cắt các leaf chậm sau khi đủ số trả lời, vì vài node chậm quyết định p99.
- Khi lọc nhiều điều kiện trên attribute ít giá trị thì dùng bitmap cộng dồn, vì AND và XOR thay được intersection và chuỗi OR.

## Liên quan
- [[olap-va-query-engine]]
- [[query-planner-va-hieu-nang-truy-van]] · [[realtime-va-fan-out]]
- [[meta-2010-typeahead]] · [[meta-2013-presto]]
