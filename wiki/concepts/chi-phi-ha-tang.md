---
type: concept
name: Chi phí hạ tầng và build vs buy
sources: [dropbox-2016-magic-pocket, netflix-2016-cloud-migration, dropbox-2017-backbone-network, grab-2017-aws, segment-2017-dynamodb-trieu-do, netflix-2018-evcache-ram-sang-ssd, dropbox-2022-magic-pocket-bo-ssd-cache, grab-2022-orders-oltp-olap, twitter-2022-exabyte-len-gcp, dropbox-2023-smr-storage, stackoverflow-2023-teams-len-azure, grab-2025-counter-service-rust, gocardless-2017-incident-postgres, pinterest-2018-kien-truc-feed, hotstar-2019-traffic-song-than, hotstar-2020-ec2-sang-container, pinterest-2020-scale-cache, allegro-2016-chuyen-data-center-dc5, etsy-2024-du-bao-chi-phi-cloud, expedia-2018-cassandra-sang-dynamodb, zig-2024-aws-sang-tu-host, render-2025-song-sot-su-co-aws, zalando-2026-chuyen-sang-flink, zerodha-2021-scale-bang-le-thuong, allegro-2023-3tb-xuong-100gb, atlassian-2026-streamhub-kinesis-sang-kafka, monzo-2020-autoscaling, trivago-2026-kafka-consumer-chi-phi, yelp-2021-failover-strategy, dream11-2021-scale-in-scale-out, trivago-2026-keda-kafka-sinks, hotstar-2018-ec2-spot, zig-2025-first-outage, uber-2026-hybrid-core-allocation, dream11-2022-oneclick-blue-green, stackoverflow-2009-architecture, quora-2018-ec2-reserved-instances, uber-2025-arm-bootstrapping, uber-2025-arm-multi-architecture, miro-2020-prometheus-ha, expedia-2020-hpa, cockroach-2026-pebble-value-separation, alibaba-2026-rocketmq-ha, fastly-2026-gini-edge-capacity, clickhouse-2025-observability-100pb, notion-2026-spark-kubernetes-chi-phi, grab-2026-data-lake-iceberg, dream11-2021-graphql-at-scale, gitlab-2019-elasticsearch-phan-1, tinder-2019-elasticsearch-plugins-phan-2, instacart-2023-item-availability-ml, render-2026-workflows-data-pipeline, warpstream-2025-robinhood-logging, scylladb-2026-storage-io-pitfalls, bytedance-2024-kitex-performance, scylladb-2026-bigger-instances-khong-scale, scylladb-2026-ghi-xuong-dia-xfs, linkedin-2015-real-time-distributed-tracing]
---
# Chi phí hạ tầng và build vs buy

## Bài toán
Khi còn nhỏ, chi phí hạ tầng là chuyện phụ và cloud là lựa chọn hiển nhiên. Khi lớn lên, hoá đơn có thể chiếm phần lớn giá vốn. Hai câu hỏi xuất hiện: **tối ưu chi phí trên nền đang có thế nào**, và **khi nào nên tự xây (hoặc rời cloud, hoặc lên cloud)**.

## Diễn tiến theo thời gian
- **2008→2016 · Netflix:** lên AWS vì độ tin cậy và tốc độ mở rộng. Chi phí trên mỗi lượt bắt đầu xem thấp hơn data center, nhưng theo Netflix đó là lợi ích phụ. [[netflix-2016-cloud-migration]]
- **2009 · Stack Overflow:** 16 triệu page view/tháng trên hai web server và một DB server 48 GB RAM; **scale up** thay vì scale out. Theo Jeff Atwood, "phần cứng rẻ, lập trình viên đắt"; theo Joel Spolsky, đạt hiệu năng như site cỡ tương tự với khoảng 1/10 phần cứng (qua lời kể của HighScalability). License Microsoft sẽ đắt khi phải scale ra hàng chục core. [[stackoverflow-2009-architecture]]
- **2012→2017 · Grab:** dùng AWS từ ngày đầu. Theo Grab, dưới 10 kỹ sư vận hành mọi dịch vụ, mức dùng AWS tăng 200 lần trong 4 năm. Đây là phía "buy" ở giai đoạn tăng trưởng. [[grab-2017-aws]]
- **2013→2016 · Dropbox:** ở ~500 PB, kéo nội dung file từ S3 về Magic Pocket vì hiệu năng và unit economics; vẫn dùng AWS ở nơi hợp lý. [[dropbox-2016-magic-pocket]]
- **2013→2015 · Allegro:** không lên cloud mà đổi sang DC colocation mới rẻ hơn: chi phí điện giảm 71%, colocation giảm 45%; nhân dịp chuẩn hoá mạng (L3VPN MPLS), load balancer Active–Active, một hypervisor. [[allegro-2016-chuyen-data-center-dc5]]
- **2015→2017 · Dropbox:** cái giá kèm theo của việc tự xây: phải dựng backbone, edge, thuê dark fiber, tái kiến trúc mạng 2 tầng, lên 100G. [[dropbox-2017-backbone-network]]
- **2015 · LinkedIn:** call graph từ tracing tính chi phí mỗi trang = tổng (số lần gọi × latency) các service nó chạm, và capacity cần thêm cho mọi service phía sau khi một trang dự kiến tăng lượt xem. [[linkedin-2015-real-time-distributed-tracing]]
- **2016→2017 · Segment:** AWS chiếm 2/3 giá vốn. Ba tháng đọc hoá đơn từng dòng giảm >1 triệu USD/năm:
  - hot shard DynamoDB (~300K USD);
  - bin packing (~240K USD);
  - auto-scaling (~60K USD);
  - phần đuôi dài (~400K USD).

  Họ biến tối ưu thành mặc định bằng module Terraform. [[segment-2017-dynamodb-trieu-do]]
- **2017 · GoCardless:** theo GoCardless, chưa dùng Postgres managed vì ít nhà cung cấp hỗ trợ nâng cấp patch không downtime, và hạ tầng bare-metal sẽ thêm latency tới DB managed (app giả định ≤1ms). Build vs buy phụ thuộc vào phần hạ tầng còn lại. [[gocardless-2017-incident-postgres]]
- **2018 · Netflix:** đa region nhân ba dữ liệu cache. EVCache chuyển một phần từ RAM sang SSD (Moneta, rồi memcached extstore), nên các cụm giờ được scale theo nhu cầu mạng, không theo dung lượng. [[netflix-2018-evcache-ram-sang-ssd]]
- **2018 · Pinterest:** feed sinh sẵn cho mọi user (kể cả người không quay lại) và cho mọi thí nghiệm tốn rất nhiều lưu trữ, nên chuyển sang sinh lúc đọc. Route theo AZ để giảm phí traffic xuyên AZ trên AWS. [[pinterest-2018-kien-truc-feed]]
- **2018→2019 · Disney Hotstar:** EC2 không tối ưu được tài nguyên (không container) và phải giữ dư vì boot chậm; chuyển sang Kubernetes + scale theo request. [[hotstar-2020-ec2-sang-container]]
- **2018→2023 · Dropbox:** 90% ổ là SMR. Lưu thêm 10–20% dữ liệu với giá gần như không đổi; điện năng trên mỗi TB giảm 5–6 lần; phục vụ một exabyte cần ít hơn 5 MW và chỉ 1/3 diện tích rack so với thế hệ 4. [[dropbox-2023-smr-storage]]
- **2018 · Expedia:** với DynamoDB, mỗi đọc làm tròn lên 4 KB, mỗi ghi lên 1 KB, và trả tiền theo dung lượng lưu: **kích thước payload và mẫu truy cập** trở thành biến chi phí. [[expedia-2018-cassandra-sang-dynamodb]]
- **2018 · Disney Hotstar:** EC2 **Spot** cho phần không giữ trạng thái: service stateless trộn Spot và On-Demand (spot fleet đa dạng loại máy, không lưu gì trên root volume, log gửi ra ngoài), task node EMR luôn Spot, máy tạo tải cỡ IPL; tiết kiệm 75–80% so với On-Demand (2018). Phần giữ trạng thái chạy lâu để On-Demand. [[hotstar-2018-ec2-spot]]
- **2018 · Quora:** chiết khấu cam kết (RI) chỉ có giá trị khi khớp mức dùng; dùng convertible RI (giảm ít hơn standard nhưng đổi được loại máy) và **tự động đổi hằng ngày**, chênh dưới 0,6% so với phân bổ lý tưởng. [[quora-2018-ec2-reserved-instances]]
- **2019 · Disney Hotstar:** từ scale trước sự kiện một cách bi quan (rất tốn tiền) sang auto-scaler tự viết với buffer theo thời gian scale-up (~4 phút). Theo Hotstar, IPL 2019 xử lý hơn 2 lần tải với lượng compute ít hơn 10 lần, chủ yếu nhờ tinh chỉnh service. [[hotstar-2019-traffic-song-than]]
- **2019 · GitLab:** index Elasticsearch tốn khoảng **66% dung lượng của chính các repo**, chưa tính replica, là rào cản lớn nhất để bật code search cho GitLab.com; giảm NGram tiết kiệm 7–15%, forcemerge để lấy lại chỗ soft delete làm sụt hiệu năng nên bỏ. [[gitlab-2019-elasticsearch-phan-1]]
- **2019 · Tinder:** thay một `terms` filter lớn bằng bitmap nén xử lý trong hàm chấm điểm: CPU node query/data giảm khoảng 35%/50%, network IO giảm khoảng 50%, cụm có thêm headroom cho tăng trưởng mà không thêm máy. [[tinder-2019-elasticsearch-plugins-phan-2]]
- **2019→2023 · ByteDance:** vài phần trăm CPU ở framework RPC nhân với hàng chục nghìn service là đáng tối ưu: codec từ 3,58% CPU xuống 0,78%; GC tune theo giới hạn bộ nhớ thật; chừa CPU cho sidecar vì container dùng hết quota trong chu kỳ 100 ms thì bị throttle. [[bytedance-2024-kitex-performance]]
- **2020 · Pinterest:** cache phân tán (hơn 150 triệu req/s) là đòn bẩy chi phí, vì giảm dung lượng cần cho các backend đắt; extstore nâng dung lượng mỗi instance từ ~55 GB lên ~1,7 TB với một phần nhỏ chi phí. [[pinterest-2020-scale-cache]]
- **2020→2022 · Dropbox:** bỏ SSD cache khỏi Magic Pocket, throughput ghi tăng 15–20% mà không thêm máy, bớt một linh kiện phải mua và sửa. [[dropbox-2022-magic-pocket-bo-ssd-cache]]
- **2020→2023 · Stack Overflow:** chiều ngược lại. Site public vẫn on-prem, nhưng SaaS Teams lên Azure vì tuân thủ (SOC 2), không muốn kỹ sư phải tới data center, và dễ dựng môi trường. [[stackoverflow-2023-teams-len-azure]]
- **2020→2024 · Etsy:** sau khi lên GCP (2020), team migration thành **team FinOps** dưới Chief Architect. Dự báo theo **chi phí mỗi visit** (tương quan tốt hơn headcount, GMV, doanh thu), dashboard cho từng team nhưng không charge-back. Squad GCS (TTL, Intelligent tiering) đưa dung lượng xuống thấp hơn 2 năm trước. [[etsy-2024-du-bao-chi-phi-cloud]]
- **2020 · Monzo:** right-sizing bằng VPA/HPA: service mới bắt đầu với 3 replica khoảng 10 millicore, VPA tự nâng request khi service làm nhiều hơn; đánh đổi giữa hiệu quả và headroom. [[monzo-2020-autoscaling]]
- **2020 · Miro:** Prometheus nhỏ giữ khoảng 10 ngày trên đĩa nhanh, lưu dài hạn chuyển sang VictoriaMetrics trên **đĩa cloud latency cao, IOPS thấp** vì rẻ hơn nhiều. [[miro-2020-prometheus-ha]]
- **2020 · Expedia:** target CPU của HPA là núm vặn giữa rủi ro và chi phí (80% → 40% cho thêm thời gian gấp ba nhưng cần gấp đôi pod); **maxReplicas** đặt từ số liệu để bot traffic gấp 100 lần không thành hoá đơn gấp 100 lần. [[expedia-2020-hpa]]
- **2020→2021 · Dream11:** tầng GraphQL đắt nhất, không có quả ngọt dễ hái; cộng dồn cải tiến nhỏ có đo (young generation 16→256 MB, Express → Fastify, bỏ curry và immutable trong đường nóng, cache parse/validate query) cùng bớt load balancer. Theo Dream11, IPL 2021 phục vụ 5 triệu người đồng thời với ít hơn 80% instance, chi phí ngày giảm 60%. [[dream11-2021-graphql-at-scale]]
- **2021 · Zerodha:** cực "tự host mọi thứ": tự chạy Postgres, ClickHouse, Kafka, GitLab, CRM, ticket... Ví dụ hệ ticket cho hơn 1.000 người dưới 10.000 USD/năm. Theo Zerodha, vừa rẻ vừa đổi nhanh được theo quy định, tránh hoá đơn SaaS tăng dần. [[zerodha-2021-scale-bang-le-thuong]]
- **2021 · Yelp:** gấp đôi máy cho failover nhưng rải container để mỗi máy dùng khoảng 50%, nên chi phí như nhau; autotune sau đó còn giảm đáng kể chi phí compute nhờ thu nhỏ service cấp dư. [[yelp-2021-failover-strategy]]
- **2021 · Dream11:** scale theo dự báo và theo bậc sự kiện, 100% spot với đường lùi on-demand; theo Dream11 chi phí hạ tầng hằng tháng giảm 50%. [[dream11-2021-scale-in-scale-out]]
- **2022 · Grab:** từ ghi đồng bộ vào hai DB và giữ dữ liệu mãi mãi, chuyển sang tách OLTP/OLAP có retention (3 và 6 tháng), tiết kiệm đáng kể chi phí cloud. [[grab-2022-orders-oltp-olap]]
- **2022 · Twitter:** đưa gần 1 exabyte dữ liệu phân tích lên BigQuery; phần serving vẫn on-prem. Bài không so sánh chi phí. [[twitter-2022-exabyte-len-gcp]]
- **2022 · Dream11:** bỏ nhược điểm chi phí của blue-green bằng cách **hạ stack cũ về 0** ngay sau khi chuyển xong, chấp nhận rollback chậm hơn vì phải dựng lại stack từ metadata. [[dream11-2022-oneclick-blue-green]]
- **2023 · Allegro:** Azure SQL gắn dung lượng với vCore nên 3 TB dữ liệu lịch sử buộc chạy 12 vCore (gần €3.000/tháng). Export ra bacpac (khoảng 100 GB), cất ở tầng archive (khoảng $31/tháng cho 3 TB), xoá rồi shrink; shrink làm index phân mảnh trên 90%, phải rebuild online. Còn khoảng €125/tháng. [[allegro-2023-3tb-xuong-100gb]]
- **2023→2025 · Uber:** đưa máy Arm (Ampere trên OCI) vào đội x86 vì price-performance, đa dạng nguồn phần cứng và phát thải. Chi phí chuyển đổi: build ảnh đa kiến trúc **gấp đôi chi phí build** (hơn 400.000 lượt/tuần), theo Uber kinh tế đơn vị vẫn đáng; đến 2025 gần 20% dung lượng OCI đã sang Arm. [[uber-2025-arm-bootstrapping]] [[uber-2025-arm-multi-architecture]]
- **2023 · Instacart:** chấm điểm còn hàng cho hàng trăm triệu item mỗi 2–4 giờ quá đắt; **lịch phân tầng theo độ nóng** (khoảng 1% item có tín hiệu trong 10 giờ được chấm hằng giờ và real-time, còn lại hằng ngày) giảm khoảng 80% chi phí tính toán mà metric online tốt hơn. [[instacart-2023-item-availability-ml]]
- **2024 · Zig:** chiều ngược với "lên cloud khi lớn lên": S3 + CloudFront → **một máy Hetzner 36 €/tháng**, chấp nhận 99% uptime ("1% cuối chiếm 99% chi phí"), dựa vào chữ ký + mirror cộng đồng. [[zig-2024-aws-sang-tu-host]]
- **2025 · Grab:** viết lại một service Go nhiều traffic bằng Rust: cùng QPS từ 20 xuống 4,5 core; latency không tốt hơn. [[grab-2025-counter-service-rust]]
- **2025 · Render:** build vs buy cũng là chọn **failure domain**: chỉ dùng dịch vụ AWS nền tảng và tự chạy Kubernetes thì tốn công vận hành thường xuyên, nhưng tránh được chuỗi lỗi từ DynamoDB trong sự cố us-east-1. [[render-2025-song-sot-su-co-aws]]
- **2025→2026 · Zalando:** join stream tự viết **không có checkpoint** nên không dám rescale, phải cố định 20 pod. Chuyển sang Flink (checkpoint 3 phút) thì autoscale an toàn, trung bình còn 5 pod; chi phí EC2 từ khoảng 80 xuống khoảng 30 €/ngày. [[zalando-2026-chuyen-sang-flink]]
- **2025 · Zig:** sự cố đầu tiên sau khi tự host: bot tải cùng một tarball hơn một triệu lần trong 36 giờ. Zig chặn bot và **không** chuyển sang hạ tầng tự scale vì theo họ thế là trả tiền nuôi bot; phần sẵn sàng dựa vào mirror cộng đồng. [[zig-2025-first-outage]]
- **2025 · Cockroach Labs:** value separation trong Pebble (v25.4): value từ 256 byte tách ra blob file, compaction chỉ chép handle; theo Cockroach Labs, benchmark value 4 KiB tăng khoảng 47% throughput **trên cùng phần cứng**, có heuristic chặn mất locality và dung lượng thừa (bài nhà cung cấp, đăng 1/2026). [[cockroach-2026-pebble-value-separation]]
- **2025 · ClickHouse:** chi phí của **chính pipeline quan sát**: LogHouse ra đời để thay hoá đơn Datadog; khi lên 100 PB, ước tính cần khoảng 8.000 core nếu giữ OpenTelemetry mà không rơi dữ liệu; đường riêng cho nguồn lớn nhất xử lý gấp 20 lần sự kiện với dưới 10% CPU (theo ClickHouse). [[clickhouse-2025-observability-100pb]]
- **2025 · Robinhood (qua WarpStream):** Kafka cho log trên EBS phải cấp theo đỉnh giờ giao dịch. Chuyển sang Kafka trên object storage với Agent stateless, HPA theo từng AZ, batch lớn hơn để bớt request S3: **−45%** tổng, trong đó hết hẳn phí mạng giữa AZ, compute −36%, storage −13%. [[warpstream-2025-robinhood-logging]]
- **2026 · Atlassian:** Kinesis tính giá theo số shard nên hoá đơn tăng tuyến tính theo traffic, giữ quá 24 giờ và fan-out nâng cao đều tốn thêm; chuyển sang Kafka (MSK) với **Tiered Storage**: 5 phút dữ liệu nóng trên EBS, 7 ngày trên S3. Theo Atlassian, tiered storage giảm chi phí chứ không giảm trách nhiệm vận hành: phần local vẫn cần headroom. [[atlassian-2026-streamhub-kinesis-sang-kafka]]
- **2026 · trivago:** mỗi lần cảnh báo lag lại scale pod lên; một đợt sửa có chủ đích tìm ra ba nút thắt phần mềm và đưa consumer từ 60 xuống 6 pod (giảm 83% chi phí deploy). [[trivago-2026-kafka-consumer-chi-phi]]
- **2026 · trivago:** 50+ sink Kafka × 3 region phần lớn thời gian chỉ poll; dùng KEDA **scale về 0 theo consumer lag**, mức dùng từ khoảng 50 xuống 1–2 replica-giờ/region/ngày. [[trivago-2026-keda-kafka-sinks]]
- **2026 · Uber:** Odin bỏ cấp trọn core cho workload CPU bùng nổ: **core riêng theo mức dùng trung bình + core chia sẻ theo độ lệch**, pool chia sẻ được cấp vượt theo tỉ lệ, `cpu.shares` chia khi tranh chấp (thí nghiệm cho thấy tỉ lệ lệch mạnh khi tranh chấp nặng); scale tại chỗ thay vì dời workload có trạng thái. [[uber-2026-hybrid-core-allocation]]
- **2026 · Alibaba:** HA cho RocketMQ giữ **một replica** (storage cloud tự dự phòng) và chỉ thiết kế lại đường failover, thay vì thêm replica dữ liệu ở tầng ứng dụng; đổi lại phụ thuộc tính năng của storage cloud. [[alibaba-2026-rocketmq-ha]]
- **2026 · Fastly:** capacity planning cho POP bằng mô hình nhỏ: **hệ số Gini** của traffic theo khách → cache hit → CPU → headroom theo kịch bản; theo Fastly sai số khoảng 5%, tốt hơn các mô hình ML lớn (lệch 25%+) vì những ngày quan trọng là ngày hiếm. Dùng cả để **cố ý dồn traffic** cho phần cứng cũ. [[fastly-2026-gini-edge-capacity]]
- **2026 · Notion:** Spark từ EMR với EC2 cố định sang EMR on EKS; Karpenter và scheduler MostAllocated bỏ node rỗi; Spot Instances làm job hỏng vì bin packing dồn nhiều executor của một job lên một máy spot. **Spot Balancer** (admission webhook) giữ tỉ lệ spot/on-demand theo từng job, chọn qua mức có tên như `RELIABILITY_OVER_COST`. Theo Notion, chi phí Spark giảm 60–90%. [[notion-2026-spark-kubernetes-chi-phi]]
- **2026 · Grab:** đổi định dạng bảng cũng là tối ưu chi phí: với Iceberg, một bảng truy vấn nhiều giảm tới 95% chi phí API S3 mỗi ngày (file lớn hơn, bỏ liệt kê object), một dataset khác giảm khoảng nửa tài nguyên cluster (theo Grab). [[grab-2026-data-lake-iceberg]]
- **2026 · Render:** chạy lại cả pipeline dbt nhiều lần mỗi ngày vì không biết dữ liệu nguồn xong chưa là chi phí ẩn; thêm sentinel và rẽ nhánh theo phụ thuộc, cộng hâm nóng cache dashboard, theo Render tiết kiệm 30 nghìn + 70 nghìn USD/năm. [[render-2026-workflows-data-pipeline]]
- **2026 · ScyllaDB:** firmware NVMe trên AWS i7i báo sai sector vật lý (512 byte thay vì 4 KB), nên công cụ đo của họ thấy đĩa kém hơn thật tới 25% IOPS đọc, 42% IOPS ghi, và IO Scheduler dùng đĩa như model rẻ hơn; XFS block 1K trên NVMe 4K gây read-modify-write. Theo ScyllaDB, đây là "một cách tốt để mất tiền": phần cứng đắt chạy dưới khả năng mà không lỗi gì. [[scylladb-2026-storage-io-pitfalls]]
- **2026 · ScyllaDB (phần 1–2):** số đo đĩa thấp làm scheduler bóp request, nên i7i.48xlarge chạy như máy rẻ hơn nhiều; nguyên nhân là một giá trị mặc định `INT_MAX` và một block size XFS do script cài đặt đặt từ trước. Trả tiền cho máy lớn chỉ có lợi khi phần mềm thật sự dùng được nó. [[scylladb-2026-bigger-instances-khong-scale]] [[scylladb-2026-ghi-xuong-dia-xfs]]

## Các lựa chọn và đánh đổi
| Đòn bẩy | Ví dụ | Khi nào hợp | Cái giá |
|---|---|---|---|
| Managed cloud | Grab 2017, Netflix | Đội nhỏ, tăng trưởng nhanh | Hoá đơn tăng tuyến tính theo mức dùng (Segment) |
| Đọc hoá đơn, thu hồi tài nguyên dư | Segment | Bất kỳ lúc nào; nên làm sớm | Tốn công, không có công cụ thần kỳ |
| Auto-scaling + bin packing | Segment | Nhiều service, tải theo giờ trong ngày | Cần nền tảng đúng (ECS + ALB) |
| Tầng lưu trữ rẻ hơn mà vẫn đạt SLA | Netflix (RAM → SSD), Dropbox (SMR) | SLA cho phép (mili giây) | Phải hiểu workload ghi/đọc |
| Retention dữ liệu | Grab 2022 | Dữ liệu cũ ít dùng | Phải có kho phân tích riêng |
| Ngôn ngữ hiệu quả hơn | Grab Rust | Service đơn giản, traffic lớn | Viết lại, đào tạo, mất thư viện nội bộ |
| Tự xây hạ tầng | Dropbox | Quy mô cực lớn, workload đặc thù | Phải tự làm cả chuỗi (mạng, phần cứng, nhà cung cấp) |
| Lên cloud ở quy mô lớn | Stack Overflow Teams, Twitter (phân tích) | Lý do tuân thủ, vận hành, công cụ | Migration nhiều năm |

## Quy tắc rút ra
1. **Chi phí là một trục scale riêng**, nhất là với sản phẩm dạng hạ tầng, nơi chi phí tăng tuyến tính theo mức dùng (Segment).
2. **Build vs buy không có câu trả lời một chiều.** Dropbox rời cloud cho storage, Stack Overflow và Twitter lên cloud cho phần khác. Lý do thường là hiệu năng, tuân thủ, công cụ, không chỉ là tiền.
3. **Tối ưu một lần sẽ trôi lại**; phải đưa vào "đường ray" mặc định (Segment Terraform). Xem [[nen-tang-noi-bo-cho-service]].
4. Đặt SLA trước, rồi chọn tầng rẻ nhất đạt SLA (Netflix SSD).
5. Tự sở hữu phần cứng mở ra những tối ưu không có trên cloud (Dropbox SMR, bỏ SSD), nhưng đổi lại phải tự gánh thêm nhiều thứ (mạng, nhà cung cấp, kiểm thử).
6. **Tốc độ scale-up quyết định chi phí giữ dư** khi traffic có đỉnh dồn dập (Hotstar: ~4 phút scale-up thì phải giữ buffer +2 triệu user).
7. **Cache là đòn bẩy chi phí lớn nhất ở tầng đọc** (Pinterest: hơn 150 triệu req/s phục vụ từ cache, extstore tăng dung lượng ~30 lần mỗi instance).
8. **Scale up có thể rẻ hơn scale out khi tính cả giờ kỹ sư**: "phần cứng rẻ, lập trình viên đắt" (Stack Overflow 2009); nhưng license theo core và single point of failure là cái giá đi kèm.
9. **Chiết khấu cam kết cần được giữ khớp với mức dùng liên tục**, đáng tự động hoá khi số loại máy tăng (Quora 2018).
10. **Đổi phần cứng để giảm chi phí đơn vị có chi phí chuyển đổi thật** (build gấp đôi, sửa dependency, benchmark tải thật); đo bằng kinh tế đơn vị dài hạn (Uber 2025, Arm).
11. **Phân tầng dữ liệu theo độ nóng**: tầng ngắn hạn trên đĩa nhanh, tầng dài hạn trên đĩa/kho rẻ (Miro 2020, VictoriaMetrics); ở mức storage engine, tách value lớn khỏi đường compaction (Cockroach Labs 2025).
12. **Trần tự động (maxReplicas) là trần chi phí**: đặt từ số liệu tải thật, chấp nhận không chịu được đột biến vượt trần (Expedia 2020).
13. **Capacity của hệ có cache phụ thuộc hình dạng tải, không chỉ tổng lượng**; mô hình nhỏ, giải thích được, chạy kịch bản giả định có thể tốt hơn mô hình lớn (Fastly 2026).
14. **Dùng capacity rẻ mà dễ mất (spot) thì giới hạn phần của mỗi job nằm trên nó** theo đúng mức job chịu mất được, vì bin packing làm một lần thu hồi giết nhiều phần của cùng một job (Notion 2026). [[notion-2026-spark-kubernetes-chi-phi]]
15. **Chi phí của chính hệ quan sát và hệ dữ liệu nội bộ cũng là chi phí hạ tầng:** collector log (ClickHouse 2025), chi phí API object storage do file nhỏ và liệt kê thư mục (Grab 2026). [[clickhouse-2025-observability-100pb]] [[grab-2026-data-lake-iceberg]]
16. **Tầng gom dữ liệu đứng trước mọi service nhân mọi phần trăm CPU thành hàng nghìn máy:** đo trước, rồi cộng dồn cải tiến nhỏ (Dream11 2021: ít hơn 80% instance). [[dream11-2021-graphql-at-scale]]
17. Tính lại dữ liệu dẫn xuất theo mức thay đổi (phần nóng thường xuyên, phần đuôi thưa) thay vì đồng loạt. [[instacart-2023-item-availability-ml]]
18. **Phí mạng giữa AZ** có thể là khoản lớn nhất của hệ replicate dữ liệu (Kafka): ghi qua object storage bỏ được khoản đó, cộng compute co giãn theo tải chu kỳ (Robinhood 2025: −45%; Grafana 2025: lý do chọn WarpStream cho đa AZ). [[warpstream-2025-robinhood-logging]] [[warpstream-2025-grafana-labs-kien-truc]]

## Câu hỏi mở
- Ngưỡng quy mô để tự xây có lợi? Chỉ có Dropbox (~500 PB) làm mốc; các nguồn không đưa con số chi phí so sánh trực tiếp cloud và on-prem.
- Chưa có nguồn về FinOps/phân bổ chi phí theo team ở quy mô lớn.
- Liên hệ: [[chon-database-theo-workload]], [[doi-ngon-ngu-va-runtime]], [[pipeline-du-lieu-va-analytics]] (compute batch, lịch tính lại), [[tach-compute-va-storage]] (cấp phát theo đỉnh và phí giữa AZ).
