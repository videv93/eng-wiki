---
type: "source"
company: "Cloudflare"
year: 2024
year_note: "Ngày trong metadata: 22/10/2024."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://blog.cloudflare.com/building-vectorize-a-distributed-vector-database-on-cloudflare-developer-platform/"
tags: "Vector database, IVF, Product quantization, WAL, Object storage"
concepts: ["vector-search-va-index-ann"]
fulltext: true
---
# Vectorize: vector database đặt trên object storage, đổi phiên bản bằng một lần ghi (Cloudflare, 2024)

**[[cloudflare]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://blog.cloudflare.com/building-vectorize-a-distributed-vector-database-on-cloudflare-developer-platform/)

> Mô tả và số liệu là theo Cloudflare, 2024, nói về sản phẩm của chính họ.

## Bối cảnh
Vectorize chạy ở mọi data center của Cloudflare, nhưng dữ liệu index nằm trên R2 và được đọc qua cache. Server nào nhận query cũng xử lý được. Bài toán là tìm nhanh khi phải đọc từ xa, và ghi an toàn khi mỗi lần cập nhật chạm hàng nghìn file.

## Đọc
1. Vector được chia theo centroid kiểu **IVF**, mỗi centroid một file. Query chỉ đọc các file gần nhất.
2. Vector nén bằng **product quantization**, vì một triệu vector 1.536 chiều nguyên bản nặng khoảng 6 GB.
3. Lượt đầu cho độ chính xác khoảng 80%. Lượt hai chấm lại các kết quả đầu bằng vector gốc, lên trên 95%.
4. Filter metadata có index riêng: danh sách giá trị đã sắp, chia khối, trỏ tới ID vector. Biết ID nào khớp thì tính được cần quét bao nhiêu centroid, nên query có filter thường nhanh hơn.

## Ghi
1. Payload lưu vào R2, còn WAL trong Durable Object chỉ giữ con trỏ. Mỗi index có một Durable Object.
2. WAL gom tối đa 200.000 vector hoặc 1.000 khối thành một batch, giao qua queue cho **đúng một** executor.
3. Executor ghi các file phiên bản mới vào R2. Chưa ai thấy chúng.
4. Executor xin commit. WAL ghi đè **root manifest**, và phiên bản mới hiện ra cùng lúc vì PUT của R2 là atomic.

Executor bị treo thì WAL giao cho cái khác; cái cũ quay lại sẽ bị từ chối commit. File của nó cũng không đè được lên phiên bản đã commit.

## Train lại centroid
Một trainer dựng generation mới từ snapshot cố định, trong khi index cũ vẫn nhận ghi. Lúc chuyển, WAL ngừng hiện ghi mới trên bản cũ, cho bản mới đuổi kịp rồi mới đổi, để người đọc không thấy dữ liệu lùi về quá khứ.

## Cái giá
Ghi xong chưa đọc thấy ngay. Trần mỗi index là 5 triệu vector, gấp 25 lần bản beta, và Cloudflare thừa nhận có khách thấy thiếu. Latency phụ thuộc nhiều vào cache.

## Bài học cho SWE
- Khi một cập nhật chạm nhiều file thì ghi file mới bất biến rồi đổi một con trỏ (vì người đọc luôn thấy một phiên bản trọn vẹn, và file bất biến cache được lâu).
- Khi giao việc nặng cho worker có thể treo thì giữ quyền commit ở coordinator (vì worker cũ quay lại sẽ không phá được kết quả).

## Liên quan
- [[vector-search-va-index-ann]]
- [[cockroach-2025-cspann-vector-index]] (cũng tránh đồ thị lớn trong RAM) · [[notion-2026-hai-nam-vector-search]] (người dùng vector DB trên object storage)
