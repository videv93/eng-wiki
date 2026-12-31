---
type: "source"
company: "Dropbox"
year: 2024
year_note: "Năm lấy từ danh sách nguồn; bài nhắc mốc 8/2024 đã xong và đầu 2025 là sắp tới."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://dropbox.tech/machine-learning/selecting-model-semantic-search-dropbox-ai"
tags: "Embedding, MTEB, Quantization, Nautilus, Search"
concepts: ["vector-search-va-index-ann", "ha-tang-tim-kiem"]
fulltext: true
---
# Chọn embedding model cho nghìn tỉ tài liệu: trần 4 KB mỗi tài liệu quyết định phần còn lại (Dropbox, 2024)

**[[dropbox]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://dropbox.tech/machine-learning/selecting-model-semantic-search-dropbox-ai)

> Số liệu là theo Dropbox, 2024.

## Bối cảnh
Nautilus tìm theo từ khoá, nên "employment contract" không ra "job agreement", và query phải cùng ngôn ngữ với tài liệu. Dropbox muốn thêm semantic search cho kho hơn một nghìn tỉ tài liệu. Embedding của query nằm trên critical path, nên model phải vừa nhanh vừa tốt.

## Đánh giá
1. Lấy benchmark mở MTEB, sửa để gọi được model chạy trong hạ tầng của mình.
2. Tạo bộ dữ liệu từ log search đã ẩn danh, xoá sau 30 ngày. Lý do: dữ liệu công khai khi đó chủ yếu là tiếng Anh và tài liệu không có tên file.
3. Thêm tiếng Tây Ban Nha, Pháp, Đức, Nhật, Hàn.
4. So 11 model. `multilingual-e5-large` thắng ở bốn trong năm ngôn ngữ được công bố; riêng tiếng Đức thì bản `base` nhỉnh hơn.

## Ép vào ngân sách
Storage chỉ cho 4 KB metadata mỗi tài liệu.
- **Giảm precision** xuống 8 bit: khoảng 1 KB mỗi vector, chất lượng gần như không đổi. Trước khi đổi, vector được scale để giá trị lớn nhất bằng 1, và hệ số scale lưu riêng.
- **Giảm số chiều** làm chất lượng kém đi nên không dùng.
- **Hai vector mỗi tài liệu:** một cho đường dẫn và tên file, một cho 512 token đầu.

## Kết quả
Số phiên search rỗng giảm gần 17%, tỉ lệ phiên thành công tăng 2%. Tính năng mở cho gói Pro và Essential tháng 8/2024.

## Cái giá
Nội dung sau 512 token đầu không được tìm theo nghĩa. Bài không nêu latency, chi phí hay loại index vector.

## Bài học cho SWE
- Khi chọn embedding model thì chấm trên query và tài liệu của mình (vì bảng xếp hạng công khai có thể khác ngôn ngữ và thiếu tín hiệu như tên file).
- Khi storage là trần cứng thì thử giảm precision trước khi giảm số chiều (vì ở đây cách đầu gần như không mất chất lượng, cách sau thì có).

## Liên quan
- [[vector-search-va-index-ann]] · [[ha-tang-tim-kiem]]
- [[dropbox-2021-image-search]] (cùng nằm trên Nautilus) · [[instacart-2022-embeddings-search]]
