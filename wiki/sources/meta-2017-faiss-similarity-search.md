---
type: "source"
company: "Meta"
year: 2017
year_note: "Ngày đăng 2017-03-29 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 75, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2017/03/29/data-infrastructure/faiss-a-library-for-efficient-similarity-search/"
tags: "Faiss, Similarity search, Nearest neighbor, ANN, Product quantization, IMI, OPQ, GPU, k-selection, BLAS, SIMD, Deep1B, k-NN graph, float16, Open source"
concepts: ["vector-search-va-index-ann"]
fulltext: true
---
# Faiss: A library for efficient similarity search (2017)

**[[meta]] · 2017 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2017/03/29/data-infrastructure/faiss-a-library-for-efficient-similarity-search/)

> Theo Facebook, 2017. Top-K theo dot product trước đó: [[meta-2015-collaborative-filtering-giraph]]; năm 2026 Meta nhắc Faiss-GPU như ví dụ tăng tốc từng service, chưa đủ gỡ trần của retrieval nhiều hop: [[meta-2026-silvertorch-index-as-model]].

## Bối cảnh
- Embedding (word2vec, descriptor của CNN) là vector nhiều chiều, sinh ra hàng tỉ cái. Tìm ảnh giống nhau quy về hai phép: lấy các vector gần nhất theo khoảng cách Euclid, và lấy các vector có dot product cao nhất với một vector (ví dụ vector của classifier tuyến tính, gọi là maximum inner-product search).
- Database SQL tối ưu cho search theo hash hoặc khoảng một chiều nên không làm được việc này. Similarity search trong OpenCV hay các thư viện khác chỉ nhắm quy mô "nhỏ" (khoảng 1 triệu vector); phần còn lại là code nghiên cứu viết cho một paper.
- Facebook AI Research bắt đầu viết Faiss từ 2015 và open source vào tháng 3/2017.

## Thay đổi chính
1. **Đo bằng ba trục, cố định memory rồi đổi speed lấy accuracy.** Speed là thời gian lấy top 10; memory là RAM cần dùng (Faiss chỉ search từ RAM vì disk chậm hơn nhiều bậc, kể cả SSD); accuracy so với kết quả brute-force chính xác, đo bằng 1-recall@1 hoặc 10-intersection.
2. **Nén vector vì chỉ cách đó scale tới hàng tỉ.** Theo bài, 32 byte mỗi vector đã là nhiều khi phải index 1 tỉ vector. Index khai bằng một chuỗi ghép các thành phần; trên Deep1B (1 tỉ descriptor ảnh) với giới hạn 30 GB RAM, chuỗi `OPQ20_80,IMI2x14,PQ20` gồm bước tiền xử lý, cách chia database thành partition, và product quantizer sinh code 20 byte.
3. **Auto-tune tham số lúc search:** Faiss quét không gian tham số, giữ các điểm vận hành tốt nhất (search nhanh nhất cho mỗi mức accuracy). Index lưu ra disk hoặc dùng ngay, thêm/xoá vector xen kẽ với search được.
4. **Bản GPU thay thế trực tiếp bản CPU,** cùng interface, không cần biết CUDA, chạy multi-GPU bằng shard hoặc replicate dữ liệu nên không bị giới hạn bởi memory của một GPU.

## Vì sao
- Trên CPU, khoảng cách chính xác tính bằng nhân ma trận qua BLAS (dependency bắt buộc duy nhất); bài nói brute-force không thể tối ưu nếu thiếu BLAS. Vector lẻ dùng SIMD và popcount, search song song bằng multi-threading.
- Trên GPU, k-selection là bottleneck của các bản trước vì thuật toán CPU như heap selection không hợp GPU. Faiss viết k-selection cho k ≤ 1024 giữ toàn bộ state trong register: một lượt qua dữ liệu, đạt tới 55% bandwidth memory đỉnh của GPU, và ghép được vào kernel khác. Encode vector bằng float16 cho thêm tốc độ mà gần như không mất accuracy. Theo bài, các hằng số overhead trong implementation thật sự có ảnh hưởng.
- Kết quả (theo Facebook, 2017):
  - Deep1B, một thread: 1-recall@1 40% với dưới 2 ms mỗi vector (500 QPS trên một core), hoặc 30% trong 0,5 ms. Paper CVPR 2016 giới thiệu Deep1B cần 20 ms cho 45%. Phần mở bài nói search ở quy mô tỉ vector nhanh khoảng 8,5 lần so với state-of-the-art được báo cáo trước đó.
  - Faiss GPU thường nhanh 5–10 lần bản Faiss CPU trên một GPU, trên 20 lần với P100.
  - k-NN graph (k = 10) trên Deep1B, theo bài là cái đầu tiên trên 1 tỉ vector nhiều chiều: 10-intersection 0,65 trong dưới 12 giờ trên bốn Titan X, hoặc 0,8 trên tám P100.
- Cái giá: search xấp xỉ đổi một phần accuracy lấy tốc độ, kết quả lệch khỏi brute-force (bài cho là chấp nhận được khi hai kết quả đầu đổi chỗ). Ở quy mô khoảng 1 triệu vector, nmslib nhanh hơn Faiss nhưng tốn storage hơn nhiều.

## Bài học cho SWE
- Khi so các index vector thì cố định memory rồi vẽ đường speed theo accuracy, với brute-force làm chuẩn (vì theo bài, search nhanh hơn nhiều bậc được nếu chịu lệch một chút khỏi kết quả brute-force, nên tốc độ chỉ có nghĩa khi đi kèm accuracy).
- Khi dữ liệu lên tới hàng tỉ vector thì chọn phương pháp nén vector và giữ index trong RAM (vì theo bài, chỉ các phương pháp nén scale tới quy mô đó, còn disk chậm hơn nhiều bậc kể cả SSD).
- Khi port search sang GPU thì viết lại bước mà thuật toán CPU quen dùng không hợp GPU (vì heap selection cho k-selection là bottleneck của các bản GPU trước).

## Liên quan
- [[vector-search-va-index-ann]]
- [[meta-2015-collaborative-filtering-giraph]] · [[meta-2023-instagram-explore]] · [[meta-2026-silvertorch-index-as-model]]
