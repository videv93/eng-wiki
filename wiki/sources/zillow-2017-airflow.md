---
type: "source"
company: "Zillow"
year: 2017
year_note: "datePublished 2017-07-14 trong bản Wayback (2020); pipeline Airflow đầu tiên cuối 2016. Ngoài sheet; tìm qua Wayback CDX của zillow.com/engineering/ và zillow.com/tech/."
stage: "2. Tăng trưởng"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.zillow.com/tech/airflow-at-zillow/"
tags: "Apache Airflow, ETL orchestration, ECS, RDS Postgres metadata DB, RabbitMQ, CI/CD for DAGs, local/staging/prod clusters, EMR via SSH operator, Splunk logs"
concepts: ["pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Airflow at Zillow

**[[zillow]] · 2017 · 2. Tăng trưởng · Độ khó: Dễ** — [bài gốc](https://www.zillow.com/tech/airflow-at-zillow/)

## Bối cảnh
- Team Data Science and Engineering (DSE) chạy nhiều ETL; trước đó mỗi job là một service tự lên lịch riêng. Gặp Airflow năm 2016.

## Thay đổi chính
- Cluster Airflow chạy trên **Amazon ECS** (container, tự phục hồi webserver/scheduler/worker), metadata DB Postgres trên RDS, broker **RabbitMQ** (chọn thay Redis/SQS vì ổn định, chống mất dữ liệu), DAG/plugin/log trên S3, email qua SES, log về Splunk.
- Airflow chỉ chạy job nhỏ; job nặng (Spark, Hive) đẩy sang **EMR** qua operator SSH.
- **CI/CD cho DAG:** mỗi push/merge vào repo DAG tự deploy; cập nhật backend bằng một lệnh.
- Ba môi trường là ba cluster riêng: local (dev tự dựng bằng docker, có archetype cookiecutter), staging (giống prod, có kết nối ngoài), prod.
- Tháng 7/2017: khoảng **30 pipeline ETL**.

## Vì sao
- Orchestrator chung thay cho job tự lên lịch: DAG là code, retry/backfill/giám sát có sẵn ([[pipeline-du-lieu-va-analytics]]).

## Bài học cho SWE
- Tách orchestrator (nhẹ) khỏi engine tính toán (EMR) để cluster scheduler không phải lớn theo job.
- DAG cũng là code production: cần CI/CD và môi trường staging.

## Liên quan
- [[zillow-2018-clickstream-pipeline]] · [[zillow-2017-emr-autoscaling-spot]]
- [[pipeline-du-lieu-va-analytics]]
