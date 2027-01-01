---
type: "source"
company: "Netflix"
year: 2019
year_note: "Ngày đăng 2019-03-25 (`datePublished`); toàn văn lấy từ bản Wayback."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://medium.com/netflix-techblog/building-and-scaling-data-lineage-at-netflix-to-improve-data-infrastructure-reliability-and-1a52526a7977"
tags: "Data lineage, Spark, Kafka, Metacat, Graph database"
concepts: ["data-quality-va-catalog", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Lineage cho một công ty không có đường đi chung (Netflix, 2019)

**[[netflix]] · 2019 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://medium.com/netflix-techblog/building-and-scaling-data-lineage-at-netflix-to-improve-data-infrastructure-reliability-and-1a52526a7977)

> Theo Netflix, 2019.

## Bối cảnh
Ở Netflix, mỗi team được tự chọn công cụ dữ liệu. Vì vậy không có một chỗ nào biết bảng này sinh ra từ đâu và ai đang dùng nó.

Ba người cần câu trả lời: người nhìn dashboard muốn biết số liệu từ đâu, engineer sắp đổi schema muốn biết ai bị ảnh hưởng, và engineer lo độ tin cậy của pipeline muốn biết job phía trước có trễ không.

## Thay đổi chính
Lineage được gom từ nhiều nguồn, theo hai kiểu:

- **Pull** là chính: đọc log và metadata của từng engine. Với Spark là execution plan, với Snowflake là bảng admin, với ETL là định nghĩa workflow trong scheduler.
- **Push:** tầng vận chuyển dữ liệu, công cụ báo cáo và Presto tự gửi event lineage vào Kafka.

Sau đó:

1. Pipeline gắn thêm metadata về bảng (Metacat) và về job (Genie).
2. Nó đổi mọi thứ về một model chung gồm đỉnh và cạnh: bảng, job, báo cáo và quan hệ giữa chúng.
3. Kết quả nằm ở warehouse để query bằng SQL, và ở graph database sau một REST service.

Service SLA dùng nó để báo sớm khi một job phía trước bị trễ hoặc lỗi. Team chi phí dùng nó để tìm dữ liệu không ai dùng rồi dọn.

## Chỗ khó
- **Execution plan của Spark đổi gần như mỗi lần nâng cấp,** nên phần đọc plan liên tục hỏng bất ngờ.
- Có quan hệ mà không nguồn nào ghi lại. Netflix bù bằng **access log của S3**: ai đọc, ai ghi file nào.
- Mỗi kiểu ingest thêm vào là thêm việc vận hành.

Họ đang chuyển sang gắn đo đạc thẳng vào engine, và mở API để team khác tự gửi lineage. Bài không nêu số bảng, số quan hệ hay độ phủ đạt được.

## Bài học cho SWE
- Khi lấy lineage bằng cách đọc sản phẩm phụ của engine thì tính trước việc nó đổi theo phiên bản (vì plan hay log không phải API ổn định).
- Khi cần lineage đủ tin thì thêm một nguồn ở storage layer (vì nó thấy cả quan hệ mà cách ingest thường bỏ sót).

## Liên quan
- [[data-quality-va-catalog]]
- [[pipeline-du-lieu-va-analytics]]
- [[slack-2021-data-lineage]] · [[meta-2025-data-lineage-privacy-flows]]
