---
type: "source"
company: "Expedia"
year: 2018
year_note: "Ngày đăng 2018-12-13 (ghi trong bài); toàn văn lấy từ bản Wayback 2026 của Medium."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://medium.com/expedia-group-tech/dynamodb-data-modeling-c4b02729ac08"
tags: "DynamoDB, Partition key, Hot partition, Global tables, Capacity mode"
concepts: ["mo-hinh-hoa-du-lieu", "hot-partition-va-thundering-herd", "chon-database-theo-workload"]
fulltext: true
---
# DynamoDB: data modeling bắt đầu từ access pattern (Expedia, 2018)

**[[expedia]] · 2018 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://medium.com/expedia-group-tech/dynamodb-data-modeling-c4b02729ac08)

> Bài hướng dẫn của Expedia, 2018, phần 3 của một series. Bảng và con số tải là ví dụ minh hoạ; giới hạn và giá của DynamoDB là của năm 2018.

## Bối cảnh
DynamoDB chia bảng thành partition theo hash của partition key, và throughput đặt ở mức bảng được chia đều cho các partition. Vì vậy key quyết định cả latency lẫn chi phí.

## Thay đổi chính
- **Liệt kê query trước, chọn key sau:** mục tiêu là mỗi request chỉ chạm một partition. Ví dụ bảng khách sạn–địa danh: cần "mọi địa danh quanh một khách sạn" thì partition theo `Hotel_ID`; partition theo địa danh sẽ thành scatter-gather.
- **Tránh key có cardinality thấp,** vì ít giá trị thì tải dồn vào ít partition.
- **Write sharding cho hot key:** thêm hậu tố ngẫu nhiên, hoặc hậu tố tính được từ thứ đang query.
- **Dọn dữ liệu cũ** bằng TTL hoặc chuyển sang S3: dữ liệu không dùng vẫn chiếm storage và giữ phần throughput của partition chứa nó.

## Vì sao
Dữ liệu chia đều không có nghĩa là tải chia đều. Ví dụ của bài: bảng 6.000 RCU có hai partition, mỗi bên được 3.000. Một partition nhận 3.500 read/giây sẽ bị throttle dù cả bảng chưa dùng hết. Adaptive capacity không cứu được, vì trần mỗi partition là 3.000 RCU, và khi chưa chạm trần thì nó cũng mất 5–30 phút mới có tác dụng.

## Cái giá
- Write sharding khiến việc đọc mọi item của một key phải hỏi nhiều partition rồi gộp lại.
- Global tables ghi đắt hơn nhiều lần: trong ví dụ ba region, một lần ghi cần cấp 6 rWCU thay cho 1 WCU.
- On-demand có thể đắt gần 7 lần provisioned khi ghi, và vẫn throttle nếu key chọn sai.

## Bài học cho SWE
- Khi dùng key-value store thì viết danh sách query trước khi vẽ bảng (vì đổi partition key về sau là dựng lại bảng).
- Khi một hot key chủ yếu vì ghi, hoặc vì đọc từng item, thì thêm hậu tố; đừng làm vậy nếu hay phải đọc cả nhóm (vì mỗi lần đọc thành scatter-gather).

## Liên quan
- [[mo-hinh-hoa-du-lieu]] · [[hot-partition-va-thundering-herd]] · [[chon-database-theo-workload]]
- [[expedia-2018-cassandra-sang-dynamodb]] · [[capitalone-2021-dynamodb-resiliency]]
