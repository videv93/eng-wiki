---
type: "source"
company: "Slack"
year: 2021
year_note: "Ngày 17/8/2021 ghi trên trang."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://slack.engineering/data-lineage-at-slack/"
tags: "Data lineage, Airflow, ANTLR, Presto, Pregel, GDPR"
concepts: ["data-quality-va-catalog", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Lineage từ chính câu SQL đã chạy (Slack, 2021)

**[[slack]] · 2021 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://slack.engineering/data-lineage-at-slack/)

> Theo Slack, 2021.

## Bối cảnh
Khi một bảng nguồn bị sai rồi sửa, team dữ liệu phải chạy lại mọi bảng phía sau có dùng cột đó. Ít bảng thì nhớ được; nhiều bảng thì không.

GDPR, có hiệu lực từ 25/5/2018, làm việc này gấp hơn: phải biết dữ liệu cá nhân đã chảy đi đâu để trả lời hoặc xoá theo yêu cầu.

Slack tự xây, vì cần lineage **tới mức cột** và cần dễ gắn vào hệ đang có.

## Thay đổi chính
1. Task Airflow chạy **thành công** thì gửi metadata và câu SQL tới Lineage Service. Task lỗi không gửi, để retry không làm ngập service.
2. Với dashboard, một luồng riêng đọc bảng audit. Dashboard nào có lấy dữ liệu trong 24 giờ qua thì gửi câu SQL của nó.
3. Service phân tích SQL bằng ANTLR, rút ra bảng và cột nào đọc từ đâu, rồi lưu vào MySQL.
4. Job Spark hằng ngày trải phẳng các quan hệ và ghi ra Hive.

**Vì sao phải trải phẳng.** MySQL chỉ giữ quan hệ trực tiếp. Muốn biết mọi thứ phía sau một bảng thì phải query từng bậc. Job Spark dùng Pregel đi hết graph, và ghi thêm số bậc giữa nguồn và đích. Sau đó một câu SQL là đủ.

Vì hầu hết pipeline viết bằng SQL, lineage gần như tự có và không ai phải cập nhật tay.

## Dùng để làm gì
Trong Data Portal có nút báo cho mọi chủ dashboard và bảng phía sau. Slack dùng nhiều khi sắp bỏ một bảng hoặc rút ngắn thời gian giữ dữ liệu.

## Cái giá
Job Spark viết bằng Dataframe không có SQL để phân tích. Một số phải khai lineage bằng tay, và theo Slack cách đó không scale, còn làm người ta mất tin. Họ cũng phải nuôi một bộ unit test lớn cho phần đọc SQL. Bài không nêu số bảng hay tỉ lệ lineage đúng.

## Bài học cho SWE
- Khi cần lineage thì lấy từ câu lệnh đã chạy, không từ tài liệu (vì tài liệu cũ dần rồi gây hại).
- Khi người dùng hay hỏi "mọi thứ phía sau" thì tính sẵn đường đi nhiều bậc (vì đi từng bậc lúc query không scale).

## Liên quan
- [[data-quality-va-catalog]]
- [[pipeline-du-lieu-va-analytics]]
- [[netflix-2019-data-lineage]] · [[meta-2022-static-analysis-sql-queries]] · [[slack-2024-nang-cap-spark-3-emr-6]]
