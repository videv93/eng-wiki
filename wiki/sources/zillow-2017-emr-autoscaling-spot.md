---
type: "source"
company: "Zillow"
year: 2017
year_note: "datePublished 2017-10-06 trong bản Wayback (2020). Ngoài sheet; tìm qua Wayback CDX của zillow.com/engineering/ và zillow.com/tech/."
stage: "2. Tăng trưởng"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.zillow.com/tech/save-money-emr-autoscaling-spot/"
tags: "EMR auto scaling, Spot instances, S3 data lake, core vs task nodes, scale-in cooldown, Spark shuffle on local disk, terminate at task completion, Sqoop to Parquet"
concepts: ["chi-phi-ha-tang", "tach-compute-va-storage", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Save Money with EMR Auto Scaling and Spot Instances

**[[zillow]] · 2017 · 2. Tăng trưởng · Độ khó: Dễ** — [bài gốc](https://www.zillow.com/tech/save-money-emr-autoscaling-spot/)

## Bối cảnh
- Hàng trăm job ETL batch (Spark, Hive, Sqoop) mỗi ngày, khối lượng đổi theo giờ; có lúc một mẻ tới **10 TB**.
- Mô hình **S3 data lake**: S3 thay HDFS, dựng cluster ETL/analytics/ML trỏ vào cùng dữ liệu trên S3, tức tách compute khỏi storage.

## Thay đổi chính
- Cluster EMR mặc định: 1 master, 5 core (dùng HDFS cục bộ, chủ yếu cho Sqoop ghi tạm trước khi đổi sang Parquet), task node không cần HDFS.
- Scale out: core theo **HDFS dùng ≥ 80%**; task theo YARN memory còn ≤ 15%, app pending ≥ 2, container pending ≥ 75. Scale in chậm hơn: cooldown **30–60 phút** (5 phút thì cluster vừa bớt node đã thêm lại).
- Dùng **Spot**: giá trung bình **0,125 USD/giờ** so với on-demand 0,40 và reserved 3 năm 0,18 (2017), lại chỉ trả khi cần.
- Lỗi gặp phải: scale down "ở cuối giờ instance" giết node đang giữ **shuffle output của Spark** trên đĩa cục bộ, job crash; đổi sang **terminate khi task xong**.
- Hạn chế: thêm node Spot mất **10–25 phút**, job có thể chờ.

## Vì sao
- Dữ liệu nằm trên S3 nên compute có thể co giãn và dùng máy rẻ, bỏ đi được ([[tach-compute-va-storage]], [[chi-phi-ha-tang]]).

## Bài học cho SWE
- Scale in chậm hơn scale out để tránh dao động.
- Node "stateless" chưa chắc stateless: Spark giữ shuffle trên đĩa cục bộ; scale down phải chờ task xong.
- Autoscale phản ứng chậm vài chục phút; khối lượng biết trước thì nên scale trước.

## Liên quan
- [[zillow-2017-airflow]] · [[zillow-2018-clickstream-pipeline]] · [[hotstar-2018-ec2-spot]]
- [[chi-phi-ha-tang]] · [[tach-compute-va-storage]] · [[pipeline-du-lieu-va-analytics]]
