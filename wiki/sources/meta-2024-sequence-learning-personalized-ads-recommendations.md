---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-11-19 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 79, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2024/11/19/data-infrastructure/sequence-learning-personalized-ads-recommendations/"
tags: "Sequence learning, DLRM, Event-based features, Transformer, Jagged tensor, Ads recommendation, Attention pooling, Embedding"
concepts: ["nen-tang-ml", "ha-tang-tim-kiem"]
fulltext: true
---
# Sequence learning thay feature thủ công cho ads recommendation (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2024/11/19/data-infrastructure/sequence-learning-personalized-ads-recommendations/)

> Theo Meta, 2024. Con số duy nhất bài nêu: 2–4% conversion nhiều hơn ở một số segment, sau khi launch.

## Bối cảnh
Ads recommendation của Meta chạy trên deep learning recommendation model (DLRM) với hàng chục nghìn sparse feature do người thiết kế, mỗi feature gộp hành động của user theo cửa sổ thời gian. Giới hạn theo bài: mất thứ tự event, mất chi tiết mịn (nhiều attribute cùng một event), phụ thuộc trực giác con người, và không gian feature dư thừa do nhiều biến thể aggregate, tăng chi phí compute, storage và quản lý.

## Thay đổi chính
Thiết kế lại cả hệ thống (data storage, định dạng input, kiến trúc model) quanh sequence learning (2024):
1. Event-based feature (EBF) thay sparse feature: mỗi EBF là một object gồm event stream (ví dụ chuỗi ad vừa tương tác), sequence length (số event gần nhất, tuỳ độ quan trọng của stream) và event information (ngữ nghĩa, timestamp).
2. Event model học embedding cho từng attribute, nén tuyến tính thành một embedding, rồi cộng timestamp encoding để giữ độ mới và thứ tự.
3. Event sequence model (transformer tuỳ biến) tóm tắt chuỗi thành một số embedding cố định theo ad cần xếp hạng; multi-headed attention pooling giảm độ phức tạp self-attention từ O(N·N) xuống O(M·N).
4. Thay sum pooling bằng kiến trúc học tương tác từ embedding chưa pool.

## Vì sao
Mỗi request xếp hạng hàng nghìn ad trong vài trăm ms, trong khi hệ cũ tối ưu cho embedding độ dài cố định pool bằng trung bình. Chuỗi event dài ngắn khác nhau theo người, sinh jagged tensor làm chi phí tăng, nên Meta co-design với phần cứng: jagged tensor native trong PyTorch, kernel GPU riêng và Jagged Flash Attention. Chuỗi dài hơn dùng multi-precision quantization và value-based sampling; vector quantization cho embedding giàu ngữ nghĩa.

## Cái giá
Phải làm lại toàn bộ hạ tầng và xây hạ tầng lấy người dùng làm trung tâm; bài thừa nhận thách thức hiệu năng và hiệu quả ở production. Kế tiếp: mở rộng chuỗi 100 lần, linear attention, state space model, tối ưu KV cache. Bài không nêu chi phí GPU hay latency.

## Bài học cho SWE
- Khi feature aggregate làm mất thứ tự và chi tiết event thì đưa chuỗi event thô vào model qua một schema chuẩn (vì không gian feature dư thừa và tốn chi phí quản lý).
- Khi độ dài input thay đổi theo người dùng thì dùng jagged tensor và kernel riêng thay vì pad hoặc pool (vì pooling cố định không còn hợp).

## Liên quan
- [[nen-tang-ml]] · [[ha-tang-tim-kiem]]
- [[meta-2025-gem-ads-model]] · [[meta-2024-tail-utilization-ads-inference]]
