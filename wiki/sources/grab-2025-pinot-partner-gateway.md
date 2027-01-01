---
type: "source"
company: "Grab"
year: 2025
year_note: "Ngày 23/9/2025 ghi trên trang."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.grab.com/pinot-partnergateway-tech-blog"
tags: "Apache Pinot, Star-tree index, Kafka, Flink"
concepts: ["olap-va-query-engine", "query-planner-va-hieu-nang-truy-van"]
fulltext: true
---
# Query 43 giây xuống 0,2 giây, đổi bằng gấp đôi chỗ chứa (Grab, 2025)

**[[grab]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.grab.com/pinot-partnergateway-tech-blog)

> Số liệu là theo Grab, 2025.

## Bối cảnh
Partner Gateway là cửa để đối tác gọi API của Grab. Đối tác xem biểu đồ mã lỗi và thời gian phản hồi của chính mình, từ một giờ tới 30 ngày. Ba mươi ngày có thể tới 6,8 tỉ dòng.

Grab chọn Apache Pinot, nhưng bản đầu không đạt. Trên bảng hơn 150 GB, query 20–30 ngày quá 10 giây và timeout, trong khi SLA là **300 ms**.

## Dữ liệu vào Pinot
1. Gateway ghi metric vào Kafka bằng Protobuf.
2. Một job Flink thêm vài byte đầu message theo cách Confluent Schema Registry quy định, ghi sang topic khác. Thư viện Go của Grab không dùng registry này, còn bộ giải mã của Pinot thì cần.
3. Pinot đọc topic thứ hai.

## Ba thay đổi
- **Chia Kafka topic theo tên metric,** để một query chỉ chạm các server giữ metric đó.
- **Thêm cột thời gian làm tròn theo giờ,** để gom theo giờ không phải tính lại từ timestamp.
- **Star-tree index** theo thứ tự metric, endpoint, giờ. Nó cộng sẵn các tổ hợp, kể cả dòng "mọi endpoint", nên nhiều query chỉ cần đọc một dòng. Cách hoạt động ở [[linkedin-2019-pinot-star-tree]].

## Kết quả
| Query | Trước | Sau |
|---|---|---|
| Latency theo khoảng thời gian | 43.713 ms | 209 ms |
| Tổng theo tag của một metric | 5.072 ms | 35 ms |

Bài đo cả ba thay đổi cùng lúc, không nói mỗi cái góp bao nhiêu.

## Cái giá
Dữ liệu 30 ngày tăng từ **192 lên 373 GB**. Grab tính ra khoảng 14,48 USD mỗi tháng tiền đĩa, rẻ hơn nuôi một ETL job tính sẵn. Cấu hình của họ cho mỗi lá của cây chỉ giữ một dòng, tức cộng sẵn tới mức chi tiết nhất.

## Bài học cho SWE
- Khi dashboard hỏi đi hỏi lại vài kiểu tổng thì cộng sẵn trong index (vì chỗ chứa thêm rẻ hơn một pipeline riêng).
- Khi chia partition thì chia theo cột query nào cũng lọc (vì server không liên quan sẽ không bị hỏi).

## Liên quan
- [[olap-va-query-engine]]
- [[query-planner-va-hieu-nang-truy-van]]
- [[linkedin-2019-pinot-star-tree]] · [[uber-2024-dem-chuyen-bang-pinot]]
