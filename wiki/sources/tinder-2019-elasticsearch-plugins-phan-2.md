---
type: "source"
company: "Tinder"
year: 2019
year_note: "Ngày đăng 2019-09-19 (hiện trên trang Medium, kiểm qua trình duyệt); sheet không ghi năm. Toàn văn tải bằng trafilatura."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://medium.com/tinder-engineering/how-we-improved-our-performance-using-elasticsearch-plugins-part-2-b051da2ee85b"
tags: "Elasticsearch, Terms query, Skip list, RoaringBitmap, Bloom filter, Plugin, Performance test, CPU"
concepts: ["ha-tang-tim-kiem", "chi-phi-ha-tang"]
fulltext: true
---
# How We Improved Our Performance Using ElasticSearch Plugins: Part 2

**[[tinder]] · 2019 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://medium.com/tinder-engineering/how-we-improved-our-performance-using-elasticsearch-plugins-part-2-b051da2ee85b)

> Phần 2 trong hai bài; phần 1: [[tinder-2019-elasticsearch-plugins-phan-1]].

## Bối cảnh
- Mỗi query gợi ý phải gửi kèm **danh sách bỏ qua** (người đã xem gần đây, đã match), dùng `terms` query. Với người dùng rất tích cực, danh sách này dài.
- Test hiệu năng: latency tăng rõ theo kích thước danh sách; trong mọi thành phần của query, đây là nút cổ chai lớn nhất. Cắt ngắn danh sách thì user thấy lại gợi ý cũ, nên bị loại.

## Thay đổi chính
- **Gửi danh sách đã nén** (serialize) thay cho `terms`, giải nén trong ES.
- **So hai cách cắm vào ES:**
  - *ActionPlugin* (API `_newsearch`): node query xin thêm document từ data node rồi lọc sau khi xếp hạng. Dễ làm, nhưng chấm điểm thừa cho document sẽ bị bỏ, tăng tải node query và traffic nội bộ, cập nhật phải restart cluster.
  - *Script qua LoaderPlugin* của phần 1: script giải nén danh sách ngay trên data node, trả điểm dưới `min_score` cho document cần bỏ. Không chấm thừa, không restart. Ở 125 QPS với danh sách 50k, cách này tốt hơn hẳn.
- **Chọn cấu trúc dữ liệu bằng đo:** terms (gốc), hash set (to hơn cả giá trị thô), Bloom filter và **RoaringBitmap** (cả hai nhỏ hơn nhiều). Bloom nhanh hơn chút nhưng có dương tính giả, tức bỏ nhầm người; chọn **RoaringBitmap** vì chênh lệch nhỏ và không đổi logic nghiệp vụ.
- **Kết quả production (theo Tinder):** latency giảm khoảng **80%** ở mọi percentile; CPU node query và data node giảm khoảng 35% và 50%; network IO giảm khoảng 50%. Cluster có thêm nhiều headroom.

## Vì sao
- Lucene/ES không được thiết kế cho `terms` filter rất lớn; đẩy logic lọc vào hàm chấm điểm trên data node vừa bỏ được filter đắt vừa giữ đúng nghiệp vụ.

## Bài học cho SWE
- Tìm nút cổ chai bằng cách bỏ từng thành phần của query rồi đo, trước khi tối ưu ([[ha-tang-tim-kiem]]).
- Cấu trúc xác suất (Bloom) chỉ dùng khi sai số chấp nhận được về nghiệp vụ; ở đây bỏ nhầm người là lỗi sản phẩm.
- Tối ưu một query nóng trả về headroom cho cả cluster, tức hoãn được việc mua thêm máy ([[chi-phi-ha-tang]]).
- Nền tảng nạp code nóng ở phần 1 là thứ làm vòng thử nhanh này khả thi.

## Liên quan
- Cùng công ty: [[tinder-2019-geosharding]] · [[tinder-2019-geosharding-kien-truc]] · [[tinder-2019-geosharding-consistency]] · [[tinder-2022-api-gateway]] · [[tinder-2019-elasticsearch-plugins-phan-1]]
- [[ha-tang-tim-kiem]] · [[chi-phi-ha-tang]]
