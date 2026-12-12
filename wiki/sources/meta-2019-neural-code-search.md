---
type: "source"
company: "Meta"
year: 2019
year_note: "Ngày 24/6/2019 ghi trên trang; bản Wayback sớm nhất cùng ngày. Bài đăng khi công ty còn tên Facebook."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://ai.facebook.com/blog/neural-code-search-ml-based-code-search-using-natural-language-queries/"
tags: "Code search, natural language query, embedding, fastText, TF-IDF, FAISS, unsupervised vs supervised, UNIF, attention, Stack Overflow benchmark, Aroma"
concepts: ["coding-agent-trong-engineering", "vector-search-va-index-ann"]
fulltext: true
---
# Neural Code Search: ML-based Code Search Using Natural Language Queries

**[[meta]] · 2019 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://ai.facebook.com/blog/neural-code-search-ml-based-code-search-using-natural-language-queries/)

> Bài nghiên cứu của Facebook AI; số liệu là theo Facebook (2019), đo trên corpus Android công khai từ GitHub, không phải codebase nội bộ.

## Bối cảnh
- Câu hỏi chung ("ẩn bàn phím Android thế nào?") có sẵn trên Stack Overflow, nhưng câu hỏi về API nội bộ hay ngôn ngữ ít phổ biến thì không. Giả định của Facebook: codebase lớn thường đã có sẵn đoạn code trả lời câu hỏi, chỉ cần tìm được bằng ngôn ngữ tự nhiên.
- Search theo từ khoá truyền thống (BM25) không khớp được ý nghĩa khi code và câu hỏi dùng từ khác nhau.

## Thay đổi chính
- **NCS (không giám sát): biến code thành "văn bản" rồi embed:**
  1. Với mỗi method, trích tên method, lời gọi method, enum, string literal, comment; tách từ theo khoảng trắng, dấu câu, snake_case và camelCase.
  2. fastText (skip-gram) học embedding từ, train thẳng trên corpus cần search.
  3. Embedding của method là trung bình có trọng số TF-IDF của các từ.
  4. Query được tách từ cùng cách, lấy trung bình embedding (bỏ từ ngoài vocab), rồi FAISS tìm method gần nhất theo cosine, kèm bước xếp hạng lại.
- **UNIF (có giám sát) cho khoảng cách từ vựng:** trên 14.005 bài Stack Overflow, chưa tới một nửa từ trong câu hỏi (6.072/13.972) có xuất hiện trong code. UNIF tách hai ma trận embedding cho query và code, thay TF-IDF bằng trọng số attention học được; train trên 451.000 cặp (tiêu đề câu hỏi, đoạn code) từ dữ liệu Stack Exchange.
- **Benchmark tái lập được:** 287 câu hỏi Stack Overflow (tag Android và Java, có đáp án code được upvote, có bản khớp trong corpus 26.109 repo Android phổ biến nhất). Chấm tay khó lặp lại vì mỗi người đánh giá khác nhau, nên Facebook dùng Aroma chấm độ giống giữa kết quả và đáp án theo ngưỡng.

## Vì sao
- NCS trả lời đúng 175/287 câu trong top 10 (hơn 60%), hơn BM25. Lợi thế của cách không giám sát: train nhanh, học thẳng trên corpus cần search.
- Giới hạn của NCS là giả định từ trong query cũng có trong code ("free space" không khớp "available"); UNIF trả lời được nhiều câu hơn đáng kể khi có dữ liệu cặp tốt. Facebook ghi chú dữ liệu cặp này là trường hợp tốt nhất: train bằng docstring cho kết quả kém.
- Bài không nêu NCS có được triển khai cho engineer nội bộ hay không, cũng không nêu latency.

## Bài học cho SWE
- Khi cần search code bằng ngôn ngữ tự nhiên mà chưa có dữ liệu gán nhãn thì bắt đầu bằng embedding không giám sát train trên chính corpus, rồi mới thêm giám sát khi có cặp câu hỏi–code, vì theo Facebook cách đơn giản đã vượt BM25.
- Khi đánh giá công cụ cho developer thì dựng benchmark có đáp án và chấm tự động, vì chấm tay khó lặp lại giữa người này với người khác.

## Liên quan
- [[coding-agent-trong-engineering]] · [[vector-search-va-index-ann]]
- [[google-2022-ml-code-completion]] · [[github-2023-llm-sau-copilot]]
