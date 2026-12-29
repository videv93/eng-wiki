---
type: "source"
company: "Shopify"
year: 2021
year_note: "Ngày trong metadata: 2021-12-10."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://shopify.engineering/bfcm-live-map-2021-apache-flink-redesign"
tags: "Flink, Redis, Kafka, BFCM, Load test"
concepts: ["stream-processing"]
fulltext: true
---
# Live map ngày BFCM: đặt Flink phía trước để hệ cũ chỉ còn xử lý 1% (Shopify, 2021)

**[[shopify]] · 2021 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://shopify.engineering/bfcm-live-map-2021-apache-flink-redesign)

> Số liệu là theo Shopify, 2021.

## Bối cảnh
Live map vẽ đơn hàng của mọi shop theo thời gian thực trong dịp Black Friday. Bản 2020 dùng Cricket, một service streaming có state tự viết bằng Go: đọc Kafka, tính số liệu, đẩy sang trình duyệt qua Redis.

Năm 2021 có hơn 1,7 triệu shop, năm trước hơn 1 triệu, lại thêm hai số liệu mới. Còn vài tuần, team không kịp viết lại và test kỹ, nên phải sửa trên hệ đang có.

## Thay đổi chính
1. Flink đọc topic checkout, bỏ event và field không cần.
2. Cricket chỉ còn nhận **1%** số event, và vẫn tính các số liệu cũ.
3. Flink tính số liệu mới, Cricket chỉ chuyển tiếp.
4. Job Flink chạy ở nhiều region, vừa chia tải vừa active-active. Cricket lo dedup.
5. Các số liệu mới có thêm bản batch bằng Spark, để phòng khi Flink hỏng.

Load test cho thấy Flink chịu được 1 triệu event mỗi giây. Đỉnh thật là khoảng 50.000 mỗi giây.

## Kết quả
Job Flink chạy suốt BFCM với uptime 100%, không backpressure, không ai phải can thiệp. Bản Spark không cần dùng tới.

## Chỗ hỏng: đoạn cuối
Load test đã chỉ ra Redis sẽ là bottleneck khi số message và số connection tăng. Nó vẫn hỏng đúng ở đó: Cricket giờ tạo số liệu nhanh hơn, còn số liệu mới chiếm nhiều bộ nhớ Redis. CPU của máy phục vụ tăng cao, một số người thấy các đường cong trên bản đồ biến mất. Team xoá bớt state thừa trong Redis và xử lý xong trong hai giờ.

Hai đặc điểm của dữ liệu cho thấy queue ở đó là thừa: mất vài đường cong không sao, và các con số chỉ cần **giá trị mới nhất**. Hướng cho năm sau là Flink ghi snapshot định kỳ vào một kho, web tier nạp vào cache rồi trả cho trình duyệt.

## Cái giá
Hệ có thêm một layer mà chưa bỏ được layer cũ, nên phải lo backpressure ở ba chỗ: trong Flink, trong Cricket, và giữa Cricket với web.

## Bài học cho SWE
- Khi không kịp thay hệ cũ thì đặt bộ lọc phía trước (vì giảm tải đầu vào ít rủi ro hơn viết lại).
- Khi làm nhanh một đoạn của pipeline thì load test cả đoạn sau nó (vì tải sẽ dồn tới đó).

## Liên quan
- [[stream-processing]]
- [[shopify-2026-redis-sang-mysql]] · [[pinterest-2021-ads-streaming-ha]] (cũng chạy nhiều pipeline song song)
