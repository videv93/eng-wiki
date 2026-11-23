---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-06-02 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 72, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2015/06/02/core-infra/recommending-items-to-more-than-a-billion-people/"
tags: "Collaborative filtering, Matrix factorization, SGD, ALS, Apache Giraph, Skewed degree, Network traffic, Ball tree, Top-K"
concepts: ["nen-tang-ml", "hot-partition-va-thundering-herd", "vector-search-va-index-ann"]
fulltext: true
---
# Recommending items to more than a billion people (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2015/06/02/core-infra/recommending-items-to-more-than-a-billion-people/)

> Số liệu là theo Facebook, 2015. Giraph ở Facebook: [[meta-2013-giraph-trillion-edges]], [[meta-2014-giraph-graph-partitioning]].

## Bối cảnh
- Collaborative filtering (CF) gợi ý page, group, event, game. Dataset CF trung bình (2015): 100 tỉ rating, hơn 1 tỉ user, hàng triệu item; Netflix Prize chỉ có 100 triệu rating. Item được lọc theo ngưỡng chất lượng (đơn giản nhất: degree trên 100).
- Matrix factorization: mỗi user và item là một vector latent feature sao cho dot product khớp rating đã biết; giải lặp bằng SGD hoặc ALS. Giraph được chọn vì team đã có kinh nghiệm scale nó.

## Thay đổi chính
- **Cách chuẩn (user và item đều là vertex, gửi vector qua mọi cạnh) không dùng được:**
  1. Network traffic tỉ lệ với số rating × số feature: khoảng 80 TB mỗi iteration với 100 tỉ rating, 100 feature double.
  2. Degree item lệch nặng: một item 100 triệu rating nhận 80 GB, gây hết memory và cả iteration chờ vài item lớn nhất.
  3. SGD không còn đúng công thức tuần tự vì mỗi vertex dùng vector cũ từ đầu iteration.
- **Rotational hybrid:** mở rộng Giraph với worker-to-worker messaging. User là vertex; item chia thành phần rời nhau, mỗi worker giữ một phần, xếp worker thành vòng và chuyển phần item sang worker kế tiếp sau mỗi superstep. Traffic còn tỉ lệ số item × số feature × số worker (khoảng 400 GB, nhỏ hơn 20 lần với 10 triệu item, 50 worker), không phụ thuộc số rating; item không giữ rating nên hết vấn đề skew; SGD đúng như tuần tự.
- **ALS:** quay ma trận A và vector B thay vì vector feature; item degree dưới khoảng số worker × số feature (khoảng 5.000) vẫn dùng cách chuẩn, item lớn hơn dùng cách quay.
- **Top-K cho mọi user:** ball tree trên vector item, duyệt tham lam và cắt nhánh theo cận trên của dot product, nhanh 10–100 lần so với xét từng cặp; hoặc clustering item rồi chọn cluster, nhanh hơn nhưng chất lượng giảm nhẹ, đổi lại gợi ý đa dạng hơn.
- Feedback ngầm: thêm negative rating ngẫu nhiên theo degree của user và item, đánh trọng số thấp hơn positive; cài thêm ALS cho implicit feedback.

## Vì sao
- Bottleneck của mọi matrix factorization phân tán là network traffic. Đổi data layout để thứ di chuyển là item (ít) thay vì rating (rất nhiều) cắt traffic và xoá luôn hot vertex. So với ALS của Spark MLlib trên cùng dataset Amazon: nhanh khoảng 10 lần tính theo tổng CPU phút, cùng chất lượng; MLlib thử tới 3,5 tỉ rating, cách mới trên 100 tỉ.

## Bài học cho SWE
- Khi job phân tán bị nghẽn vì gửi dữ liệu theo từng cạnh, đổi layout để di chuyển phía có ít phần tử hơn, vì traffic khi đó không còn tăng theo số quan hệ.
- Khi degree phân phối lệch, chọn chiến lược theo ngưỡng degree thay vì một cách cho tất cả, vì phần tử lớn và nhỏ có chi phí tối ưu khác nhau.
- Khi cần top-K theo dot product trên hàng triệu vector, dùng cấu trúc cắt nhánh hoặc clustering, vì xét mọi cặp user–item không khả thi ở quy mô tỉ user.

## Liên quan
- [[nen-tang-ml]] · [[hot-partition-va-thundering-herd]] · [[vector-search-va-index-ann]]
- [[meta-2013-giraph-trillion-edges]] · [[meta-2014-giraph-graph-partitioning]]
