---
type: "source"
company: "LinkedIn"
year: 2019
year_note: "Ngày đăng 2019-06 (URL /blog/2019/06/). Bài ngoài sheet, lấy ở đợt 55."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://engineering.linkedin.com/blog/2019/06/community-focused-feed-optimization"
tags: "Two-pass ranking, Candidate generation, FollowFeed, Quasar, Model data pack, Feature tracking, Samza join, XGBoost, Recall, Randomized exploration"
concepts: ["nen-tang-ml", "thu-nghiem-ab-va-experimentation", "deploy-va-release-an-toan"]
fulltext: true
---
# Community-focused Feed optimization

**[[linkedin]] · 2019 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.linkedin.com/blog/2019/06/community-focused-feed-optimization)

## Bối cảnh
- Feed hai tầng ([[linkedin-2015-feed-relevance-phan-1]]): các **first pass ranker** (FPR) chọn ứng viên từ kho của mình, **second pass ranker** (SPR) gộp và chấm điểm. FollowFeed là FPR chính: hơn 80% update trên feed, đóng góp hơn 95% cuộc hội thoại của member (2019).
- Model chọn ứng viên trong FollowFeed bị gắn chặt với code (vì index node không được gọi ra ngoài), nên đổi hệ số model là phải deploy service.

## Thay đổi chính
- **Engine ranking Quasar** (thuộc Pro-ML) thay engine cũ: cùng một codebase biểu diễn model lúc train và lúc phục vụ; dễ mang model, transformer từ SPR xuống FollowFeed.
- **Model là "data pack":** model đóng gói thành multiproduct riêng chỉ gồm file tĩnh, deploy qua CI/CD như dữ liệu. Thời gian triển khai model giảm **từ 3 ngày xuống 30 phút**.
- **Feature cục bộ:** feature của viewer đi kèm request; feature của update được ingest và lưu cạnh update trên index node.
- **Theo dõi feature:** index node và broker gửi bất đồng bộ tracking event lên Kafka, một job Samza join thành một event đầy đủ cho mỗi request, để dữ liệu train khớp dữ liệu lúc phục vụ.
- **Model:** thêm mục tiêu "contribution" (chia sẻ, comment, react) và phản hồi kịp thời cho người viết; từ nhiều logistic regression với feature thủ công chuyển sang **một cây XGBoost**. Bản chỉ dùng cây giữ được phần lớn mức tăng tương tác mà giảm tail latency so với baseline.
- **Đánh giá bằng recall, không precision:** đo phần giao giữa top K của FollowFeed và của SPR; ngẫu nhiên hoá đầu ra FollowFeed cho một phần nhỏ traffic để SPR thấy ứng viên đại diện. Recall tăng gấp đôi. Thử khoảng 100 biến thể model qua A/B test.

## Bài học cho SWE
- Ở hệ nhiều tầng, tầng đầu nên tối ưu cho recall với chi phí thấp; độ chính xác là việc của tầng sau.
- Tách vòng đời model khỏi vòng đời service (model là dữ liệu deploy được) để thử nghiệm nhanh mà không đụng service stateful.

## Liên quan
- [[linkedin-2016-followfeed]] · [[linkedin-2015-feed-relevance-phan-1]] · [[linkedin-2019-followfeed-features-auditing]] · [[linkedin-2020-t-rex-experimentation]]
- [[nen-tang-ml]] · [[thu-nghiem-ab-va-experimentation]] · [[deploy-va-release-an-toan]]
