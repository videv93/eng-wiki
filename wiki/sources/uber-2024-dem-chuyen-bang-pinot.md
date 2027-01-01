---
type: "source"
company: "Uber"
year: 2024
year_note: "Ngày đăng 2024-05-22 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://www.uber.com/us/en/blog/job-counting-at-scale/"
tags: "Apache Pinot, Bloom filter, Segment pruning, Inverted index, Jitter"
concepts: ["counter-va-aggregation-gan-dung", "query-planner-va-hieu-nang-truy-van", "olap-va-query-engine"]
fulltext: true
---
# Uber đếm số chuyến bằng Pinot: index có mà vẫn chậm (Uber, 2024)

**[[uber]] · 2024 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.uber.com/us/en/blog/job-counting-at-scale/)

> Theo Uber, 2024.

## Bối cảnh
Một team của Uber cần biết một người đã đi hay chạy bao nhiêu chuyến, tính tới một thời điểm bất kỳ. Cách cũ là lấy từng trang 50 chuyến cho tới hết. Nó ổn cho tới khi có tài khoản hàng chục nghìn chuyến, và hệ nguồn quyết định **bỏ dữ liệu quá hai năm** khỏi đường online.

Uber chuyển sang Apache Pinot, ghép dữ liệu realtime và offline trong một bảng, khoảng 50 tỉ dòng.

## Sập khi có tải thật
Thử trên 10% dữ liệu đoán đúng dung lượng, nhưng không đoán được tốc độ. Với traffic cỡ production, query vượt giới hạn 10 giây, đĩa và CPU đều đầy.

Lý do nằm ở chỗ inverted index của Pinot tạo **cho từng segment**, không phải cho cả bảng. Muốn dùng index, server vẫn phải mở từng segment trong hàng nghìn cái.

## Thay đổi chính
- Sắp dữ liệu theo tài xế, để các chuyến trong ngày của một người nằm cạnh nhau.
- **Bloom filter** cho mỗi segment, giữ trong RAM, để biết ngay segment nào không chứa người cần tìm. Ở query mẫu, số segment phải xử lý giảm từ 4.829 xuống **48**.
- Tăng từ 4 lên 32 segment mỗi ngày, vì segment hơn 4 GB đọc quá lâu.

## Tải dồn theo nhịp
Rate limiter phía gọi thả request ra mười giây một lần, đợt nào cũng làm Pinot timeout. Thêm jitter ở client là hết.

## "Một chuyến" là gì
Chuyến chia tiền làm một chuyến thành nhiều dòng, nên không đếm thẳng được. Từng trường hợp như huỷ, giao lại tài xế hay khách vãng lai phải có luật riêng.

## Kết quả
p99 khoảng 1 giây, chịu được ít nhất gấp ba tải hiện tại. Uber so với hệ cũ thấy gần như khớp rồi mới chuyển.

## Cái giá
Nhiều segment hơn thì tốn thêm heap và metadata. Bảng số trong bài ghi thời gian của query mẫu lại **tăng** (387 lên 1.740 ms) và bài không giải thích.

## Bài học cho SWE
- Khi dùng index của database phân tán thì hỏi nó thuộc cả bảng hay từng mảnh (vì index từng mảnh vẫn phải chạm mọi mảnh).
- Khi ước lượng capacity từ mẫu thì vẫn test tải ở cỡ thật (vì dung lượng tăng tuyến tính, latency thì không).

## Liên quan
- [[olap-va-query-engine]]
- [[counter-va-aggregation-gan-dung]] · [[query-planner-va-hieu-nang-truy-van]]
- [[cloudflare-2020-bloom-filter-cham]] (khi nào bloom filter không đáng dùng)
