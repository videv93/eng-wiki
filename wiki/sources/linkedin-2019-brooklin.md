---
type: "source"
company: "LinkedIn"
year: 2019
year_note: "Năm theo URL (/blog/2019/); Wayback sớm nhất 2019-07-16; bài có ghi 'đã cập nhật'. Brooklin chạy production từ 10/2016 (theo bài). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.linkedin.com/blog/2019/brooklin-open-source"
tags: "Brooklin, streaming bridge, change data capture, Kafka MirrorMaker replacement, multitenancy, datastream REST API, partition-level auto-pause, flushless produce, Databus replacement, Espresso, Oracle, Azure Event Hubs, Kinesis"
concepts: ["event-driven-va-message-queue", "multi-tenancy-va-co-lap-tenant", "pipeline-du-lieu-va-analytics", "cdc-va-lakehouse"]
fulltext: true
---
# Open sourcing Brooklin: Near real-time data streaming at scale

**[[linkedin]] · 2019 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.linkedin.com/blog/2019/brooklin-open-source)

## Bối cảnh
- Bài toán không chỉ là chuyển nhiều dữ liệu, mà là **số loại hệ** nguồn và đích tăng nhanh (Espresso, Oracle, MySQL, Kafka, Azure Event Hubs, Kinesis).
- Mirror Kafka giữa các cluster và data center dùng **Kafka MirrorMaker (KMM)**: mỗi cluster KMM chỉ nối một cặp cluster Kafka nên phải vận hành hàng chục tới hàng trăm cluster KMM; lỗi một partition làm hỏng cả pipeline; lệnh flush sync có thể làm pipeline đứng vài phút.
- CDC dùng Databus.

## Thay đổi chính
- **Brooklin** (production từ **10/2016**): service phân tán chuyển dữ liệu giữa các hệ, mở rộng bằng cách viết consumer/producer mới. Hai nhóm dùng:
  - **Streaming bridge:** giữa cloud (Kinesis, Azure), giữa cluster, giữa data center; có thể áp chính sách toàn công ty tại một chỗ (định dạng vào, mã hoá ra).
  - **CDC:** stream thay đổi từ Oracle, Espresso, MySQL để ứng dụng không phải query DB online; có bootstrap snapshot và giữ ranh giới transaction. **Thay Databus** cho Espresso và Oracle.
- **Thay hoàn toàn KMM:** một cluster Brooklin phục vụ nhiều pipeline (**multitenant**); tạo hoặc sửa pipeline (danh sách topic được mirror) bằng **một HTTP call**, không phải sửa và deploy config tĩnh; pause/resume theo pipeline, topic hoặc partition; endpoint chẩn đoán gom lag và lỗi từng partition cả cluster.
- **Fault isolation:** phát hiện lỗi ở mức partition và **tự pause** partition đó, tự resume sau một khoảng; partition khác chạy tiếp. Chế độ **flushless produce** checkpoint theo partition thay vì gọi flush.
- Kết quả: số cluster mirror **từ hàng trăm xuống khoảng một chục**; hàng nghìn stream, **hơn 2 nghìn tỷ message/ngày**.

## Vì sao
- Một service chuyên chuyển dữ liệu gom độ phức tạp (truy cập, định dạng, bảo mật) về một chỗ để team ứng dụng chỉ lo xử lý dữ liệu.

## Bài học cho SWE
- Công cụ mỗi cặp nguồn-đích một cluster sẽ nổ số cluster; thiết kế multitenant với cấu hình động từ đầu.
- Đơn vị fault isolation nên nhỏ nhất có thể (partition), kèm tự phục hồi cho lỗi tạm thời.

## Liên quan
- [[cdc-va-lakehouse]]
- [[linkedin-2015-kafka-at-scale]] (mô hình local/aggregate với MirrorMaker) · [[linkedin-2013-the-log]] (Databus) · [[linkedin-2015-espresso]] · [[linkedin-2019-authorization-quy-mo]] (CDC Brooklin xoá cache ACL)
- [[event-driven-va-message-queue]] · [[multi-tenancy-va-co-lap-tenant]] · [[pipeline-du-lieu-va-analytics]]
