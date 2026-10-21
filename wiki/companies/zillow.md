---
type: "company"
name: "Zillow"
years: "2012–2026"
sources: 35
---
# Zillow

## Mạch tiến hoá
Zillow cho thấy một công ty dữ liệu đi từ ứng dụng web có cache tự làm sang nền tảng dữ liệu, ML và thí nghiệm dùng chung. Năm 2012 các sản phẩm mới đã chạy trên AWS: nền tảng website cho môi giới trên WordPress dùng Varnish xoá theo domain, Memcached và consistent hashing chia khách vào DB [[zillow-2012-wordpress-scaling]]; biểu đồ đi từ Flash sang Dojo rồi sang vẽ phía server thành PNG vì JS quá nặng trên mobile [[zillow-2012-paparazzi-charts]]. Năm 2015 pipeline ảnh (3 triệu ảnh/ngày) rời NAS và hàng đợi chung trong data center sang S3, CloudFront và một hàng đợi SQS cho mỗi feed để hết head-of-line blocking [[zillow-2015-image-processing-aws]]. Cùng năm là các công cụ quan sát: xếp hạng lỗi theo tương quan với một chỉ số trải nghiệm thay vì theo số lượng [[zillow-2015-splunk-xep-hang-loi]], performance budget bắt được trang nặng lên 13 MB do một bucket A/B lỗi [[zillow-2015-performance-budget]], và tối ưu trang chủ theo mốc ảnh hero [[zillow-2015-homepage-performance]].

Front-end tách dần khỏi monolith Java: tài nguyên tĩnh ra repo static-all năm 2012, rồi repo đó tách thành 60 bundle theo tính năng năm 2016–2017 khi hơn 30 team cùng sửa [[zillow-2017-tach-repo-static-all]], có ngưỡng kích thước bundle trong CI [[zillow-2017-webpack-bundle-size]]; HotPads viết lại thành app React isomorphic gọi API như app mobile (2014–2016) [[zillow-2016-hotpads-isomorphic-react]]. Về sau là GraphQL ghép schema theo tính năng cho chat của Rental Manager [[zillow-2019-federated-graphql]], Kotlin Multiplatform cho query dùng chung iOS/Android [[zillow-2023-kmm-graphql]] và server-driven UI ở StreetEasy [[zillow-2024-koios-server-driven-ui]].

Dữ liệu là mạch chính. Năm 2016 Zestimate chuyển sang nghĩ theo event stream: producer tự viết lấy phần thay đổi mỗi giây, đẩy qua Kinesis Firehose vào data lake S3 [[zillow-2016-streaming-data]]. ETL chuyển sang Airflow (2016–2017) [[zillow-2017-airflow]] và EMR autoscale bằng Spot trên S3 [[zillow-2017-emr-autoscaling-spot]]; pipeline clickstream đi qua bốn phiên bản từ C#/Redshift tới Spark/Parquet, chạy song song với Redshift [[zillow-2018-clickstream-pipeline]]. Năm 2018, index tìm kiếm lệch DB vì job phát trước commit, tìm ra bằng event logging có ngữ cảnh [[zillow-2018-event-logging-race-condition]]. Năm 2020 Data Streaming Platform thay việc kéo từ DB bằng Sqoop và các team tự ghi S3 [[zillow-2020-data-streaming-platform]], event analytics được kiểm qua chính nền tảng đó [[zillow-2020-test-clickstream-analytics]], và Zillow lập team Streaming Platform để chuyển từ Kinesis sang Kafka, theo tác giả vì schema registry và khả năng tìm thấy dữ liệu chứ không phải throughput [[zillow-2020-pitch-kafka]]. Luminaire trở thành dịch vụ phát hiện bất thường và chất lượng dữ liệu chung [[zillow-2021-luminaire]]. Đến 2023, Streamz (Kafka + Flink + bảng lake, hơn 2 tỷ event/ngày), ZGCP (Kubernetes) và ZACS (Spark trên Kubernetes có quota theo team) là nền cho nền tảng thí nghiệm ZEXP, giúp số thí nghiệm gấp 3 [[zillow-2023-ha-tang-experimentation]]; StreetEasy dựng certified dataset bằng dbt [[zillow-2024-streeteasy-certified-datasets]]; khoảng 100 service Go dùng thư viện consumer zkafka, chọn thư viện thay vì service proxy [[zillow-2024-zkafka]].

ML đi từ từng dự án sang nền tảng. Model cho Floor Plan chạy SageMaker Batch Transform (2020) [[zillow-2020-sagemaker-floor-plan]], cùng năm việc ghép panorama 3D chuyển từ cloud lên điện thoại vì chi phí và độ trễ [[zillow-2020-on-device-stitching]]. Năm 2021 Neural Zestimate thay hàng nghìn mô hình theo vùng bằng một mô hình toàn quốc [[zillow-2023-neural-zestimate]]; năm 2022 nền tảng AI cho người làm model tự deploy service trên Knative/KServe [[zillow-2022-ml-model-serving]], và gợi ý chuyển sang realtime trên Elasticsearch [[zillow-2022-elasticsearch-real-time-recs]]. Sau đó là personalization dạng nền tảng: contextual bandit Next Best Action (2024) [[zillow-2024-next-best-action]], "user memory" batch + gần realtime (2025) [[zillow-2025-user-memory]], và mô hình nền tảng hành vi người dùng dạng transformer, phục vụ trên CPU từ 8 s xuống 300 ms (2026) [[zillow-2026-foundation-user-behavior-model]]. Ứng dụng LLM đi kèm guardrail Fair Housing chạy trước và sau model [[zillow-2024-fair-housing-guardrail-llm]]; SkyTour đưa 3D Gaussian Splatting thành pipeline Metaflow trên Kubernetes [[zillow-2026-skytour-reconstruction]]. Mảng tuân thủ khác: quét cookie tự động theo tuỳ chọn người dùng [[zillow-2019-cookie-checker]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2012 | 2. Tăng trưởng | Website cho môi giới trên WordPress tự host: Varnish gán theo site và xoá cả domain, Memcached, DB chia theo consistent hashing, file đặt tên theo hash nội dung. | [[zillow-2012-wordpress-scaling]] |
| 2012 | 2. Tăng trưởng | Biểu đồ Flash → Dojo (200 KB JS) → vẽ phía server thành PNG + lớp tương tác 20 KB; tương tác +7%. | [[zillow-2012-paparazzi-charts]] |
| 2012→2017 | 3. Quy mô lớn | Tĩnh tách khỏi monolith thành repo static-all (2012) → 60 bundle theo tính năng khi hơn 30 team cùng sửa; build 30 → 8 phút. | [[zillow-2017-tach-repo-static-all]] |
| 2014→2016 | 2. Tăng trưởng | HotPads: JSP + jQuery → React isomorphic trên Node.js gọi API như app mobile; page view mỗi session +50%. | [[zillow-2016-hotpads-isomorphic-react]] |
| 2015 | 2. Tăng trưởng | Ảnh: NAS + scale lúc request + một hàng đợi → S3/CloudFront, SQS mỗi feed, downloader giới hạn theo nguồn, render trước kích thước; 3 triệu ảnh/ngày. | [[zillow-2015-image-processing-aws]] |
| 2015 | 3. Quy mô lớn | 4 triệu lỗi/ngày, 20.000 loại: xếp hạng theo tương quan với chỉ số trải nghiệm Factor X thay vì theo số lượng. | [[zillow-2015-splunk-xep-hang-loi]] |
| 2015 | 2. Tăng trưởng | Performance budget (SpeedCurve) + RUM trong Splunk bắt trang mobile nặng lên 13,2 MB do bucket control A/B lỗi. | [[zillow-2015-performance-budget]] |
| 2015 | 2. Tăng trưởng | Trang chủ: đo theo mốc ảnh hero, style inline, ưu tiên tải ảnh, tải phần dưới bất đồng bộ; nhanh hơn 67%. | [[zillow-2015-homepage-performance]] |
| 2016 | 2. Tăng trưởng | Từ bảng SQL Server sang event stream: Kinesis Firehose → S3 data lake, delta có checkpoint trong DynamoDB. | [[zillow-2016-streaming-data]] |
| 2016→2017 | 3. Quy mô lớn | Ngưỡng kích thước bundle trong CI bắt hai bản React; fail build khi dependency trùng version. | [[zillow-2017-webpack-bundle-size]] |
| 2016→2017 | 2. Tăng trưởng | ETL tự lên lịch → Airflow trên ECS, job nặng sang EMR, CI/CD cho DAG; khoảng 30 pipeline (2017). | [[zillow-2017-airflow]] |
| 2017 | 2. Tăng trưởng | EMR autoscale + Spot trên S3 data lake: 0,125 USD/giờ so với 0,18 của reserved 3 năm. | [[zillow-2017-emr-autoscaling-spot]] |
| 2017→2018 | 3. Quy mô lớn | Clickstream (gần 1 tỷ event/ngày) qua 4 phiên bản: C#/Redshift → đa luồng → Hadoop → Spark/Parquet trên S3 + Airflow; vài giờ → 30 phút; chạy song song Redshift. | [[zillow-2018-clickstream-pipeline]] |
| 2018 | 2. Tăng trưởng | Index Elasticsearch lệch DB: event logging có ngữ cảnh + job đối chiếu tìm ra job chạy trước commit và đọc replica trễ. | [[zillow-2018-event-logging-race-condition]] |
| 2019 | 2. Tăng trưởng | Chat trong Rental Manager: websocket + server GraphQL ghép schema theo tính năng. | [[zillow-2019-federated-graphql]] |
| 2019 | 2. Tăng trưởng | Cookie Checker: Lambda + Selenium quét trang, so whitelist, báo cookie không tôn trọng tuỳ chọn người dùng. | [[zillow-2019-cookie-checker]] |
| 2020 | 3. Quy mô lớn | Data Streaming Platform: REST API trước Kinesis, kiểm schema, tự lưu Hive, catalog; thay Sqoop và các team tự ghi S3. | [[zillow-2020-data-streaming-platform]] |
| 2020 | 3. Quy mô lớn | Ghép panorama 3D Home từ cloud lên iPhone: 540 frame trong vài trăm MB bộ nhớ, ghép tiếp sau khi bị ngắt. | [[zillow-2020-on-device-stitching]] |
| 2020 | 3. Quy mô lớn | Lập team Streaming Platform: Kinesis → Kafka, Terraform provider, metadata bắt buộc, theo tác giả vì khả năng tìm thấy dữ liệu. | [[zillow-2020-pitch-kafka]] |
| 2020 | 3. Quy mô lớn | Floor Plan model trên SageMaker Batch Transform (CPU), Step Functions + Lambda; đắt hơn EC2 khoảng 40%. | [[zillow-2020-sagemaker-floor-plan]] |
| 2020 | 3. Quy mô lớn | Event analytics kiểm qua Kafka của Data Streaming Platform: Selenium theo người dùng + test schema 5 phút một lần. | [[zillow-2020-test-clickstream-analytics]] |
| 2020→2023 | 3. Quy mô lớn | ZEXP (lập giữa 2020): mua gán bucket, tự xây phân tích; ZGCP, ZACS (YuniKorn quota theo team), Streamz 2 tỷ event/ngày; thí nghiệm gấp 3 (bài 2023). | [[zillow-2023-ha-tang-experimentation]] |
| 2021 | 3. Quy mô lớn | Luminaire: phát hiện bất thường chuỗi thời gian dùng chung, tự cấu hình và tự giám sát. | [[zillow-2021-luminaire]] |
| 2021→2023 | 4. Điều chỉnh | Neural Zestimate (6/2021): hàng nghìn mô hình theo vùng → một mô hình toàn quốc; sai số −15% (bài 2023). | [[zillow-2023-neural-zestimate]] |
| 2022 | 3. Quy mô lớn | Nền tảng serving ML: online flow cùng cú pháp Metaflow, backend Knative + KServe (autoscale theo concurrency, activator, queue-proxy); latency −20–40% theo Zillow. | [[zillow-2022-ml-model-serving]] |
| 2022 | 3. Quy mô lớn | Gợi ý realtime trên Elasticsearch: doc values thay _source (p99 −25,6%), refresh interval dài hơn cho query cache. | [[zillow-2022-elasticsearch-real-time-recs]] |
| 2023 | 3. Quy mô lớn | Premier Agent: query GraphQL dùng chung iOS/Android bằng Kotlin Multiplatform. | [[zillow-2023-kmm-graphql]] |
| 2024 | 4. Điều chỉnh | Guardrail Fair Housing cho LLM: stop list + classifier BERT trước và sau model. | [[zillow-2024-fair-housing-guardrail-llm]] |
| 2024 | 3. Quy mô lớn | StreetEasy Koios: server-driven UI theo JSON, sửa luồng không phát hành app. | [[zillow-2024-koios-server-driven-ui]] |
| 2024 | 3. Quy mô lớn | StreetEasy: dbt + certified dataset; đọc A/B chỉ còn group by. | [[zillow-2024-streeteasy-certified-datasets]] |
| 2024 | 3. Quy mô lớn | Next Best Action: contextual bandit thay A/B tuần tự; tính sẵn quyết định theo batch. | [[zillow-2024-next-best-action]] |
| 2024 | 3. Quy mô lớn | zkafka (khoảng 100 service, 1.500 topic): commit theo vạch thấp, virtual partition theo key, dead letter/retry bằng cấu hình. | [[zillow-2024-zkafka]] |
| 2025 | 3. Quy mô lớn | User memory: profile dài hạn batch hằng ngày + trạng thái ngắn hạn cập nhật trong vài giây. | [[zillow-2025-user-memory]] |
| 2026 | 3. Quy mô lớn | SkyTour: video drone → SfM (COLMAP) → 3D Gaussian Splatting, workflow Metaflow trên Kubernetes. | [[zillow-2026-skytour-reconstruction]] |
| 2026 | 3. Quy mô lớn | Mô hình nền tảng hành vi (decoder-only, token theo thuộc tính); inference CPU 8 s → 300 ms nhờ KV cache. | [[zillow-2026-foundation-user-behavior-model]] |

## Concept liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[batching-va-round-trip]]
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[ci-va-build-quy-mo-lon]]
- [[event-driven-va-message-queue]]
- [[ha-tang-llm-inference]]
- [[ha-tang-tim-kiem]]
- [[kien-truc-frontend]]
- [[load-shedding-va-backpressure]]
- [[migration-khong-downtime]]
- [[monolith-va-microservices]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-ml]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[pipeline-du-lieu-va-analytics]]
- [[realtime-va-fan-out]]
- [[sharding-va-tach-database]]
- [[stream-processing]]
- [[tach-compute-va-storage]]
- [[thu-nghiem-ab-va-experimentation]]
