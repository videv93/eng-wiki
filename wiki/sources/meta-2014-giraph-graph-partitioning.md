---
type: "source"
company: "Meta"
year: 2014
year_note: "Ngày đăng 2014-04-09 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 63)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2014/04/09/core-infra/large-scale-graph-partitioning-with-apache-giraph/"
tags: "Graph partitioning, Apache Giraph, Balanced label propagation, Edge locality, Sharding, Fan-out query, Range partitioner, Cache hit rate"
concepts: ["sharding-va-tach-database", "realtime-va-fan-out", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Large-scale graph partitioning with Apache Giraph (2014)

**[[meta]] · 2014 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2014/04/09/core-infra/large-scale-graph-partitioning-with-apache-giraph/)

> Số liệu là "theo Facebook", năm 2014. Chạy trên Giraph đã scale ở [[meta-2013-giraph-trillion-edges]].

## Bối cảnh
- Nhiều service trả lời query về một người và bạn bè, dữ liệu shard trên nhiều máy: query "thông tin mọi bạn bè" đi tới shard của người đó rồi tới shard của từng người bạn.
- Shard theo hash user ID làm query chạm gần như mọi máy, nhiều network traffic và latency cao.
- Bài toán: chia graph thành k phần bằng nhau sao cho nhiều cạnh nằm trong cùng phần nhất. Ràng buộc cân bằng là bắt buộc vì một máy quá đông người thành bottleneck và có thể không đủ memory; chính nó làm lời giải tối ưu thành NP-hard, nên cần heuristic.

## Thay đổi chính
- **Hoán đổi lặp có giữ cân bằng, theo balanced label propagation:** mỗi vòng gồm hai superstep:
1. Mỗi vertex gửi partition hiện tại cho hàng xóm, đếm số hàng xóm ở từng partition, chọn partition muốn chuyển tới theo xác suất nghiêng về nơi đông hàng xóm (chọn cứng nơi đông nhất dễ kẹt).
2. Vertex chỉ khai báo ý định; số ý định được aggregate theo từng cặp partition.
3. Master tính số vertex được chuyển giữa i và j là min(m_ij, m_ji), nên hai chiều cân nhau.
4. Mỗi vertex muốn chuyển tung đồng xu xác suất x_ij/m_ij để quyết định, chạy song song mà gần như vẫn cân bằng.
- **Khởi tạo theo địa lý:** người dùng thường kết bạn với người ở gần.
- **Cập nhật tăng dần:** chạy lại từ partition hôm trước, thường một vòng là đủ.

## Vì sao
- Thử trên 1,15 tỉ người dùng hằng tháng và 150 tỉ quan hệ bạn bè, 200 máy, 100 partition, mỗi vòng dưới bốn phút: khởi tạo ngẫu nhiên đi từ 1% lên 65% cạnh cục bộ sau 137 vòng; khởi tạo địa lý bắt đầu ở 60,8%, đạt 76% sau 10 vòng và 77% sau 31 vòng.
- PageRank trên 100 máy dùng range partitioner theo partition mới: mỗi vòng từ 363 xuống 165 giây so với hash. Một service có cache layer shard theo người, đổi shard thành partition: hit rate tăng, bandwidth dùng tốt gấp đôi.
- Bài không nêu cái giá khi dời dữ liệu giữa shard sau mỗi lần partition lại.

## Bài học cho SWE
- Khi query fan-out theo quan hệ giữa các entity thì shard theo graph partition thay vì hash ID, vì hash rải bạn bè ra gần như mọi máy.
- Khi di chuyển song song phải giữ cân bằng thì để worker khai báo ý định, một master tính hạn mức theo cặp rồi chọn ngẫu nhiên theo tỉ lệ, vì không cần phối hợp từng vertex.

## Liên quan
- [[sharding-va-tach-database]] · [[realtime-va-fan-out]] · [[pipeline-du-lieu-va-analytics]]
- [[meta-2018-akkio]] · [[meta-2013-tao]]
