---
type: "source"
company: "Uber"
year: 2025
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày. Prototype trong bài làm năm 2024."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.uber.com/us/en/blog/powering-billion-scale-vector-search-with-opensearch/"
tags: "OpenSearch, HNSW, FAISS, Spark, Blue/green"
concepts: ["vector-search-va-index-ann", "ha-tang-tim-kiem"]
fulltext: true
---
# Tinh chỉnh OpenSearch cho 1,5 tỉ vector: index từ 12,5 xuống 2,5 giờ (Uber, 2025)

**[[uber]] · 2025 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.uber.com/us/en/blog/powering-billion-scale-vector-search-with-opensearch/)

> Số liệu là theo Uber, 2025, đo trên một prototype làm năm 2024.

## Bối cảnh
Uber khởi đầu với HNSW của Lucene. Nó chỉ có một thuật toán và không dùng được GPU, nên họ xét Milvus và OpenSearch rồi chọn OpenSearch vì có nhiều thuật toán ANN và tích hợp FAISS. Prototype chứa hơn 1,5 tỉ item, mỗi vector gần 400 chiều, nạp theo batch từ Hive qua Spark.

## Index nhanh hơn
Ở cấu hình mặc định, CPU dùng chưa tới một nửa, còn tổng I/O vượt cả kích thước index vì refresh và flush liên tục sinh ra segment nhỏ rồi phải merge.
1. Tăng core, executor và partition của Spark, thêm thread dựng đồ thị.
2. Tắt refresh mỗi giây, tăng ngưỡng flush lên 1.024 MB và sync theo chu kỳ 120 giây.
3. Nới chính sách merge để merge ít lần hơn.
4. Tắt `_source` và `doc_values`: index từ 11 TB xuống 4 TB.

## Query nhanh hơn
P99 ở 2.000 QPS từ 250 ms xuống dưới 120 ms, mục tiêu thường đặt là 100 ms.
- **Shard bằng số node** là tốt nhất: ít hơn thì thiếu song song, nhiều hơn thì tốn công gộp.
- **Thêm replica** giúp tránh node chậm nhất, vì mỗi query đi qua mọi shard.
- **Đồ thị phải nằm trọn trong RAM.** Khi không vừa, query mất hàng chục giây vì đọc đĩa.
- **Tìm song song nhiều segment** phản tác dụng ở đây: QPS bão hoà tụt từ 10.000 xuống 7.000 mà P99 không hơn.

## Dựng index mới khi đang phục vụ
Dựng hàng tỉ vector trên cùng cluster làm query chậm, nên họ dựng trên cluster khác rồi chuyển traffic kiểu blue/green.

## Cái giá
Cập nhật vẫn theo batch, chưa có realtime. Bài không nêu recall hay chi phí của cluster thứ hai.

## Bài học cho SWE
- Khi nạp dữ liệu hàng loạt thì nới refresh, flush và merge trước khi thêm máy (vì mặc định dành cho ghi liên tục, tạo nhiều segment nhỏ).
- Khi tính cỡ cluster HNSW thì lấy RAM chứa đồ thị làm điều kiện cứng (vì khi đồ thị không vừa RAM, query mất hàng chục giây).

## Liên quan
- [[vector-search-va-index-ann]] · [[ha-tang-tim-kiem]]
- [[uber-2026-delivery-search-platform]] (search Uber Eats ở production) · [[elastic-2026-gpu-vector-indexing-cuvs]]
