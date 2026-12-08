---
type: "source"
company: "Meta"
year: 2012
year_note: "Ngày đăng 2012-10-03 (trong URL); App Center mở toàn cầu từ 1/8/2012. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 70, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2012/10/03/core-infra/under-the-hood-building-the-app-center-recommendation-engine/"
tags: "Recommendation, Aggregator-leaf, Sharding, Replica, Candidate selection, Matrix factorization, Latent feature, Real-time update"
concepts: ["nen-tang-ml", "ha-tang-tim-kiem"]
fulltext: true
---
# Under the Hood: Building the App Center recommendation engine (2012)

**[[meta]] · 2012 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2012/10/03/core-infra/under-the-hood-building-the-app-center-recommendation-engine/)

> Số liệu là theo Facebook, 2012.

## Bối cảnh
- App Center có trung bình 220 triệu người vào mỗi tháng (2012). Cần gợi ý app cá nhân hoá thay vì biên tập tay, với dữ liệu và traffic lớn, trả lời nhanh và học từ feedback ngay lập tức.

## Thay đổi chính
1. **Web server** gửi request gợi ý tới aggregator.
2. **Aggregator** phát request tới các leaf; object chia shard, mỗi leaf giữ một shard.
3. **Leaf** chọn candidate từ dữ liệu cục bộ (phổ biến theo nhân khẩu học, hoạt động của bạn bè, object liên quan tới thứ user từng tương tác), lấy feature và chấm điểm.
4. **Aggregator** merge kết quả từ các leaf, trả về client; frontend thu feedback đưa ngược vào engine.
- **Scale:** thêm shard để chứa thêm dữ liệu, thêm replica để chịu thêm traffic và chịu được máy hỏng.
- **Điểm số:** feature tường minh (nhân khẩu học), feature động (like, impression) và latent feature học bằng low-rank matrix factorization trên ma trận user × object (hơn 950 triệu user).
- **Real-time update** khi có feedback: cập nhật index (object mới, hành động của bạn bè), lịch sử user, feature động và cả latent feature.
- **Chất lượng app:** khảo sát ngẫu nhiên ngay sau khi user dùng app, rating trung bình có hiệu chỉnh theo số lượt; công thức chủ yếu dựa trên rating và DAU trung bình.

## Vì sao
- Kiến trúc aggregator-leaf giống search engine vì dữ liệu quá lớn cho một máy; chọn candidate cần nhanh và recall cao trước khi chấm điểm đắt.
- Chọn DAU thay MAU vì MAU bị thổi phồng bởi các đợt tăng đột biến trong tháng. Bài không nêu cái giá hay latency của hệ thống.

## Bài học cho SWE
- Khi gợi ý trên dữ liệu không vừa một máy, shard object cho leaf chọn và chấm candidate tại chỗ rồi để aggregator merge, vì chỉ top-k của mỗi shard đi qua network.
- Khi đo độ lớn của một mục để xếp hạng, chọn chỉ số trung bình theo ngày thay vì theo tháng, vì đỉnh ngắn hạn làm chỉ số tháng sai lệch.

## Liên quan
- [[nen-tang-ml]] · [[ha-tang-tim-kiem]]
- [[meta-2012-location-api]] · [[meta-2010-typeahead]]
