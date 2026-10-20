---
type: "source"
company: "Bumble"
year: 2021
year_note: "Ngày đăng 11/11/2021 hiện trên trang (bản Wayback của Medium). Phần 1 của series hai phần; phần 2 (5/2022, phân tích embedding) bỏ vì thuần ML."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://medium.com/bumble-tech/multilingual-message-content-moderation-at-scale-ddd0da1e23ed"
tags: "Content moderation, Rude Message Detector, XLM-RoBERTa, multilingual, fine-tuning, offline validation, TensorFlow serving, tokenizer trong graph, dynamic batching, GPU, rollback model"
concepts: ["nen-tang-ml"]
fulltext: false
read_via: webfetch
---
# Multilingual message content moderation at scale (Part 1)

**[[bumble]] · 2021 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://medium.com/bumble-tech/multilingual-message-content-moderation-at-scale-ddd0da1e23ed)

> Phần 1 (model, kiểm định, hạ tầng production) của series hai phần; phần 2 chỉ phân tích embedding nên không ingest. Wiki chỉ tóm tắt ngắn phần mô hình, tập trung vào đường đưa model lên production. Đọc qua bản Wayback bằng WebFetch; `raw/` chỉ là placeholder.

## Bối cảnh
- Bumble Inc. (Badoo, Bumble) ra mắt Rude Message Detector trên Badoo: khi người nhận được một tin có thể gây tổn thương, app hỏi lại họ ngay bằng pop-up. Dịch vụ phục vụ 150 nước, 50 ngôn ngữ, nên phải đa ngôn ngữ "tự nhiên", không cần biết trước ngôn ngữ của tin (bớt được một bước nhận diện ngôn ngữ trong pipeline).

## Thay đổi chính
- **Model (tóm tắt):** fine-tune XLM-RoBERTa (khoảng 270 triệu tham số, 100 ngôn ngữ, không có embedding ngôn ngữ ở input) thành phân loại đa nhãn ba lớp; dữ liệu hơn 3 triệu tin, hơn 15 ngôn ngữ, mỗi tin được nhiều người kiểm duyệt gán nhãn.
- **Thêm ngôn ngữ từng bước:** bắt đầu từ tiếng Anh và Bồ Đào Nha, thêm dần hằng tuần, mỗi lần theo dõi lại hiệu năng các ngôn ngữ cũ.
- **Kiểm định offline trước mỗi bản:** mẫu traffic thật dùng để theo dõi tỉ lệ dự đoán dương nhưng không đo được chất lượng vì tin độc rất hiếm; họ dựng quy trình kiểm định trên TensorBoard so với các bản lịch sử và đang chạy, với một tập metric nhỏ gắn với KPI integrity phải đạt mới cho lên.
- **Hạ tầng:** dùng bộ service nội bộ sẵn có cho model TensorFlow. Tokenizer (biến thể SentencePiece) phải viết lại thành một layer trong graph TensorFlow để chạy chung với model. Engine chạy trên nhiều node GPU ở hai zone, gom lô động; thêm bớt node theo tải. Log chung cho mọi hệ ML cho phép so hiệu năng ở production và **rollback** bản model không đạt.

## Vì sao
- Theo Bumble, người kiểm duyệt bất đồng ở một ca thì không thể đòi model tự tin; nhiều người gán nhãn cho cùng tin vừa giữ chất lượng dữ liệu vừa cho mốc thực tế.

## Bài học cho SWE
- Với lớp hiếm, traffic thật đo được phân phối đầu ra chứ không đo được độ đúng; cần tập kiểm định riêng làm cổng phát hành.
- Tiền xử lý đặt trong cùng artifact với model thì phục vụ và huấn luyện không lệch nhau.

## Liên quan
- [[bumble-2019-test-cho-hang-tram-phien-ban-client]] · [[bumble-2020-error-tracking-client]] · [[paypal-2021-ml-model-ci-cd-shadow]]
- [[nen-tang-ml]]
