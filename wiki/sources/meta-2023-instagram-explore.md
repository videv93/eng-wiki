---
type: "source"
company: "Meta"
year: 2023
year_note: "Ngày đăng 2023-08-09 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 66)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2023/08/09/ml-applications/scaling-instagram-explore-recommendations-system/"
tags: "Instagram Explore, Recommendation system, Retrieval, Two Tower, Word2Vec, ANN, FAISS, Ranking, Distillation, MTML, Value model, Bayesian optimization, Precompute"
concepts: ["nen-tang-ml", "vector-search-va-index-ann", "cache-va-invalidation"]
fulltext: true
---
# Scaling the Instagram Explore recommendations system (2023)

**[[meta]] · 2023 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2023/08/09/ml-applications/scaling-instagram-explore-recommendations-system/)

> Theo Meta, năm 2023. Bài mô tả kiến trúc, không nêu số đo latency hay chi phí compute.

## Bối cảnh
- Mỗi ngày hàng trăm triệu người mở Explore; hệ thống phải chọn real-time từ hàng tỉ media. Không đủ compute và latency để rank tất cả, nên dùng phễu nhiều tầng: từ hàng nghìn candidate xuống hàng trăm.
- Chủ đề xuyên suốt của bài là cache và precompute ở mọi tầng để dùng được model nặng hơn và bớt heuristic.

## Thay đổi chính
1. **Retrieval** gộp nhiều nguồn candidate với trọng số chỉnh được: heuristic (bài trending), ML, real-time (tương tác mới nhất) và tạo sẵn offline giờ thấp điểm.
2. **Two Tower NN** thay Word2Vec theo ID: một network cho user, một cho item, mỗi bên chỉ dùng feature của mình và ra embedding; mục tiêu là đoán engagement bằng độ giống nhau của hai embedding. Pipeline offline tạo embedding item hằng ngày và đưa vào service ANN (FAISS, HNSW); lúc online, tower user tính embedding từ feature mới nhất rồi tìm item gần nhất.
3. **Lịch sử tương tác**: tìm item giống những item user đã like, save, share; lọc trước bằng rule (nội dung phản cảm, bài bị report nhiều) để không kéo theo candidate rác.
4. **First-stage ranker** cũng là Two Tower, nhưng được train để đoán item nào lọt top K của tầng hai, tức distill model lớn vào model nhỏ.
5. **Second-stage ranker** là model MTML nặng, dùng được feature tương tác user-item, chạy trên khoảng 100 candidate tốt nhất. Xác suất click, like, "see less"... được cộng có trọng số thành value model. Một số user được tính sẵn giờ thấp điểm.
6. **Final reranking** hạ hạng theo điểm integrity và xáo trộn theo rule đa dạng, ví dụ không xếp liền các item cùng tác giả.

## Vì sao
- Hai tower độc lập sau khi train nên embedding của cả user lẫn item cache được, inference rất rẻ. Đổi lại model không dùng được feature tương tác user-item (thường mạnh nhất), vì dùng thì mất khả năng cache; tầng hai bù phần đó.
- Neural network cho cả hai tầng rank vì cần thích nghi nhanh với trend: train tiếp online mỗi giờ, và embedding xử lý tự nhiên feature dạng category.
- Cái giá theo bài: hệ thống có hàng trăm tham số. Bayesian optimization online có khi mất hơn một tháng mới hội tụ; tuning offline chỉ mất vài giờ để dựng nhưng cần metric offline và online tương quan mạnh. Độ phức tạp tăng dần làm khó bảo trì và sinh feedback loop.

## Bài học cho SWE
- Khi phải chọn vài trăm item từ hàng tỉ, chia phễu retrieval, rank nhẹ, rank nặng, và để tầng đầu dùng embedding cache được, vì chỉ tầng cuối mới đủ ngân sách cho feature tương tác.
- Khi model nặng không kịp chạy giờ cao điểm, tính sẵn kết quả cho một phần user giờ thấp điểm, vì nếu không sẽ có user không nhận được gợi ý.
- Khi train model nhỏ cho tầng lọc, cho nó học đầu ra của model lớn phía sau, vì mục tiêu của tầng lọc là giữ lại thứ tầng sau sẽ chọn.

## Liên quan
- [[nen-tang-ml]] · [[vector-search-va-index-ann]] · [[cache-va-invalidation]]
- [[meta-2016-fblearner-flow]] · [[meta-2015-multifeed-redesign]]
