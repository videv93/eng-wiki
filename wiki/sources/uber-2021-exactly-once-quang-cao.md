---
type: "source"
company: "Uber"
year: 2021
year_note: "Năm theo queue; bản trích không có ngày đăng."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.uber.com/us/en/blog/real-time-exactly-once-ad-event-processing/"
tags: "Flink, Kafka, Pinot, Exactly-once, Checkpoint, Upsert"
concepts: ["giao-dich-phan-tan", "stream-processing", "idempotency-va-dedup"]
fulltext: true
---
# Đếm click quảng cáo đúng một lần qua Flink, Kafka và Pinot (Uber, 2021)

**[[uber]] · 2021 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://www.uber.com/us/en/blog/real-time-exactly-once-ad-event-processing/)

> Số liệu là theo Uber, 2021.

## Bối cảnh
Quảng cáo trên Uber Eats sinh event hiển thị và click. Mất event là mất doanh thu, đếm thừa là tính tiền sai cho khách. Hệ ngân sách cũng cần số gần real-time để không tiêu quá. Năm 2021 hệ xử lý hàng trăm triệu event mỗi tuần.

## Đường đi của event
1. **Aggregation** (Flink) đọc event thô từ Kafka, bỏ event hỏng và event trùng, lưu event sạch vào Docstore có TTL.
2. Nó gom theo quảng cáo và theo phút, gắn cho mỗi kết quả một **record UUID**.
3. Mỗi phút kết quả được ghi sang Kafka ở trạng thái chưa commit. Tới checkpoint, 2 phút một lần, Flink commit bằng 2PC.
4. **Attribution** ghép đơn hàng với quảng cáo đã lưu trong Docstore.
5. **Union & Load** gộp kết quả của hai region rồi đưa vào Pinot và Hive.

## Vì sao cần cả hai lớp bảo vệ
Transaction chỉ bao được đoạn Flink và Kafka: offset đọc nằm trong checkpoint cùng với message đã commit, và consumer chỉ đọc message đã commit. Flink chết giữa chừng thì phần chưa commit bị bỏ qua, rồi tính lại.

Ra ngoài Kafka thì không còn transaction. Từ đó trở đi dựa vào record UUID: dịch vụ ngân sách dùng làm idempotency key, Hive dùng để dedup, Pinot dùng để upsert. Upsert là tính năng Uber đóng góp vào Pinot.

UUID ngẫu nhiên vẫn dùng được, vì nó chỉ có hiệu lực khi message đã commit; bản tính lại thay cho bản chưa ai đọc.

## Cái giá
- Latency bị chặn dưới bởi chu kỳ checkpoint. Uber rút từ mặc định 10 phút xuống **2 phút**.
- Aggregation dừng thì cả chuỗi trễ theo, và quảng cáo có thể tiêu quá ngân sách. Lúc viết bài việc này chưa giải xong.
- Pinot ở hai region không replicate cho nhau, nên phải có thêm job gộp.

## Bài học cho SWE
- Khi cần exactly-once từ đầu tới cuối thì xác định transaction dừng ở đâu, và phát một key ổn định ở đúng điểm đó (vì kho phía sau chỉ còn cách dedup).
- Khi chọn chu kỳ checkpoint thì coi nó là latency của sản phẩm (vì người đọc chỉ thấy dữ liệu đã commit).

## Liên quan
- [[idempotency-va-dedup]]
- [[giao-dich-phan-tan]] · [[stream-processing]]
- [[jepsen-2022-redpanda-21-10-1]] (kiểm exactly-once của giao thức Kafka)
