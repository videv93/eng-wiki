---
type: "source"
company: "Meta"
year: 2020
year_note: "Bài đăng 2020-12-10 (trong URL); Suggested Posts ra mắt 8/2020. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 78)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2020/12/10/web/how-instagram-suggests-new-content/"
tags: "Instagram, Suggested Posts, Recommendation, Candidate generation, Candidate selection, Embeddings, KNN, Cold start, MTML, GBDT, LambdaRank"
concepts: ["nen-tang-ml", "thu-nghiem-ab-va-experimentation"]
fulltext: true
---
# How Instagram suggests new content (2020)

**[[meta]] · 2020 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2020/12/10/web/how-instagram-suggests-new-content/)

> Số liệu là theo Facebook, năm 2020. Bài không nêu số liệu về quy mô hay kết quả.

## Bối cảnh
- Home Feed chỉ xếp hạng bài từ các nguồn user đã follow (connected recommendation); Explore mở ra mọi bài public liên quan. Instagram muốn một hệ thống ở giữa: gợi ý bài từ account chưa follow nhưng vẫn "như tự mình chọn".
- 8/2020 ra mắt Suggested Posts, hiện ở cuối feed. Nguồn của hệ thống này (unconnected recommendation) suy ra từ hoạt động của user chứ không do user khai báo.

## Thay đổi chính
Suggested Posts theo thiết kế hai bước kinh điển của information retrieval:
1. **Candidate generation** (thiên về recall): hoạt động của user dựng thành đồ thị sở thích; mỗi node (author hoặc media user đã tương tác) là một **seed**. Seed chạy qua pipeline KNN theo hai cách: account embedding học như word embedding (coi các account user tương tác như chuỗi từ trong câu) và co-occurrence của media.
2. **Sourcing query** viết bằng query language nội bộ để prototype nguồn mới nhanh (ví dụ chuỗi `liked` → `account_nn` → `posted_media` → `filter` → `rank` → `diversify_by`).
3. **Cold start:** user ít tương tác thì lấy seed từ quan hệ một và hai bước (account mà account họ like đang follow); user hoàn toàn mới thì bắt đầu bằng popular media rồi chỉnh theo phản hồi đầu tiên.
4. **Candidate selection** (xếp hạng): các label engagement (like, comment, save) và aversion ("not interested", "see fewer") được gộp bằng user value model dạng log-linear, `Value = P(like)^w1 · (1 − P(not interested))^w2`. Weight tune bằng offline replay trên session và Bayesian optimization online. Model thuộc nhóm MTML (sparse neural net nhiều task, nhiều label), GBDT và LambdaRank list-wise tối ưu NDCG.
5. **Feels Like Home:** seed từ Home được merge trước seed từ surface khác, rồi mới tới seed từ graph exploration (H > R > F); phân bố khi train và đánh giá không được lệch khỏi nguồn Home; dùng cùng heuristic freshness với Home Feed; giữ tỉ lệ photo/video/album gần Home.

## Vì sao
- Nguyên tắc dẫn đường là "Feels Like Home": cuộn Suggested Posts phải giống cuộn tiếp Home Feed. Vì vậy hệ thống được dựng trên nguyên tắc thiết kế mang tính chủ quan, không chỉ trên metric khách quan như ROC-AUC hay NDCG; user experience researcher và khảo sát user cho hướng dẫn định kỳ.
- Cái giá: weight và kiến trúc phải tune thường xuyên bằng offline replay và A/B test khi hệ thống đổi. Bài không nêu số liệu hiệu quả, latency hay chi phí serving.

## Bài học cho SWE
- Khi gợi ý nội dung từ account chưa follow mà vẫn phải giống trải nghiệm hiện có, hãy dùng chính surface hiện có làm nguồn seed ưu tiên và ép phân bố nội dung bám theo (vì metric offline thuần tuý không đo được cảm giác "giống nhà").
- Khi user ít dữ liệu, mở rộng seed theo quan hệ một đến hai bước rồi mới rơi về nội dung phổ biến (vì candidate generation cần đủ inventory trước khi ranking có việc để làm).

## Liên quan
- [[nen-tang-ml]] · [[thu-nghiem-ab-va-experimentation]]
- [[meta-2023-instagram-explore]] · [[meta-2022-ml-data-ingestion]]
