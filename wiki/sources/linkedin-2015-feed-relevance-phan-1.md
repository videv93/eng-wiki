---
type: "source"
company: "LinkedIn"
year: 2015
year_note: "Ngày đăng 2015-11 (URL /blog/2015/11/). Bài ngoài sheet, lấy ở đợt 55."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "1. Bức tranh tổng thể"
url: "https://engineering.linkedin.com/blog/2015/11/making-your-feed-more-relevant--part-i"
tags: "Feed relevance, First pass ranker, Second pass ranker, Feed mixer, Re-ranker, Logistic regression, Heterogeneous inventory"
concepts: ["nen-tang-ml", "realtime-va-fan-out"]
fulltext: true
---
# Making Your Feed More Relevant – Part I

**[[linkedin]] · 2015 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://engineering.linkedin.com/blog/2015/11/making-your-feed-more-relevant--part-i)

## Bối cảnh
- Feed LinkedIn trộn nhiều loại update: bài chia sẻ của kết nối, gợi ý việc làm, tin tức, gợi ý kết bạn (PYMK), quảng cáo. Phản hồi là hành vi ngầm (click, like, comment, share, thời gian xem); đồ thị kết nối và profile chất lượng cao là tín hiệu mạnh.

## Thay đổi chính
- **Kiến trúc ba tầng:** nhiều **First Pass Ranker (FPR)**, mỗi cái chấm điểm kho của mình và trả top-k; **Second Pass Ranker (SPR)** trong feed mixer gộp và chấm lại bằng logistic regression (feature của viewer, của update, điểm FPR); **re-ranker** chỉnh danh sách cuối để đa dạng.
- FPR quan trọng nhất là "hoạt động từ mạng lưới của bạn", chiếm hơn 50% update (2015).
- Ba lý do tách nhiều tầng: (1) quy mô: FPR phải lấy top-k thật nhanh từ index lớn, SPR chỉ chấm ít ứng viên nên dùng được feature đắt; (2) mỗi đội làm FPR riêng song song (quảng cáo khác việc làm); (3) một số thuộc tính cần nhìn cả danh sách (đa dạng), không chấm từng update riêng được.

## Bài học cho SWE
- Tách retrieval rẻ và ranking đắt thành tầng riêng vừa là quyết định hiệu năng vừa là quyết định tổ chức: mỗi nguồn ứng viên là ranh giới sở hữu của một đội.

## Liên quan
- [[linkedin-2016-followfeed]] · [[linkedin-2019-feed-cong-dong]] · [[linkedin-2014-network-distribution]]
- [[nen-tang-ml]] · [[realtime-va-fan-out]]
