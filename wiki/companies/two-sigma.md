---
type: "company"
name: "Two Sigma"
years: "2016–2025"
sources: 5
---
# Two Sigma

## Mạch tiến hoá
Quỹ đầu tư định lượng; blog nghiêng về nền tảng cho researcher. Khoảng 2015, scheduler Cook đưa công bằng và preemption vào một cluster compute dùng chung để job interactive của researcher không phải chờ batch qua đêm [[twosigma-2016-cook-scheduler]]. Giữa 2017 họ ghép Kafka, Logstash, Elasticsearch để đo từng query trên một nền tảng dữ liệu nghiên cứu tới 50.000 query/giây [[twosigma-2019-metrics-system]]; năm 2018 mở mã nguồn Flint, thư viện chuỗi thời gian trên Spark với asof join [[twosigma-2018-flint]]. Năm 2021, migration hạ tầng chuyển từ project manager và bảng tính sang ADMIRE, nơi phạm vi là code và ticket là tự động [[twosigma-2021-admire-migrations]]. Năm 2025, theo Two Sigma, dữ liệu từ hàng nghìn nguồn được quản lý như code: BigQuery, dbt, Terraform, version để replay [[twosigma-2025-data-as-code]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2015 | 3. Quy mô lớn | Cook: scheduler công bằng (Cumulative Resource Share) + preemption cho job interactive và batch; replay trace 7 ngày, utilization giảm dưới 2% (bài 11/2016). | [[twosigma-2016-cook-scheduler]] |
| 2017 | 2. Tăng trưởng | Usage metric từng query (tới 50.000 query/giây/node): Kafka làm bộ đệm, Logstash, Elasticsearch/Kibana, Marathon (bài 1/2019). | [[twosigma-2019-metrics-system]] |
| 2018 | 2. Tăng trưởng | Flint mã nguồn mở: thư viện chuỗi thời gian cho PySpark (asof join có hướng, cycle, summarizer theo cửa sổ). | [[twosigma-2018-flint]] |
| 2021 | 3. Quy mô lớn | ADMIRE: migration định nghĩa bằng code, ticket Jira tự mở/đóng cho từng host, service tra chủ sở hữu, dashboard; project manager thành đại sứ. | [[twosigma-2021-admire-migrations]] |
| 2025 | 4. Điều chỉnh | (Bài tổng quan) Data as code: snapshot DB → BigQuery + dbt, Terraform, version dataset để replay, giám sát chất lượng tự động, data contract. | [[twosigma-2025-data-as-code]] |

## Concept liên quan
- [[event-driven-va-message-queue]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-noi-bo-cho-service]]
- [[nghien-cuu-dinh-luong-va-backtest]]
- [[observability-va-monitoring]]
- [[pipeline-du-lieu-va-analytics]]
- [[quan-ly-fleet-va-migrate-code]]
