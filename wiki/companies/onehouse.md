---
type: "company"
name: "Onehouse"
years: "2024–2024"
sources: 1
---
# Onehouse

## Mạch tiến hoá
Nguồn duy nhất của Onehouse trong wiki là bản tóm tắt (2024) talk năm 2023 của Uber về hạ tầng dữ liệu, nên mọi nhận định là theo Uber qua lời kể của Onehouse: kiến trúc Lambda phục vụ bốn loại nhu cầu từ streaming dưới một phút tới batch, Hudi cho xử lý tăng dần, Presto làm lớp truy vấn chung, cluster dự phòng ở region phụ chạy job ưu tiên cao khi mất region [[onehouse-2024-ha-tang-du-lieu-uber]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2023 | 3. Quy mô lớn | Uber (talk 2023): Lambda architecture Kafka/Flink/Pinot + Spark/Hudi/HDFS, Presto trên Pinot, Hive Sync sang region phụ, Alluxio cache, hybrid lên GCS. | [[onehouse-2024-ha-tang-du-lieu-uber]] |

## Concept liên quan
- [[do-tin-cay-va-multi-region]]
- [[pipeline-du-lieu-va-analytics]]
- [[stream-processing]]
