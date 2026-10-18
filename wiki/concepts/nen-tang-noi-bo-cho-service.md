---
type: concept
name: Nền tảng nội bộ cho service (đường ray chung)
sources: [twitter-2013-tweets-per-second, uber-2015-soa, grab-2018-grab-kit, segment-2018-goodbye-microservices, shopify-2020-monolith-state, uber-2020-doma, netflix-2011-bai-hoc-aws-outage, segment-2017-dynamodb-trieu-do, grab-2019-bulkhead-fallback, github-2021-cai-thien-deploy, twitter-2022-exabyte-len-gcp, allegro-2015-tien-hoa-kien-truc, uber-2016-bai-hoc-2000-ky-su, atlassian-2019-multi-region-latency-thap, hotstar-2020-ec2-sang-container, airbnb-2020-test-pipeline-soa, pinterest-2020-scale-cache, soundcloud-2021-domain-gateway, monzo-2022-argo-rollouts, cloudflare-2024-migrate-dns-db, soundcloud-2021-bff, soundcloud-2021-value-added-services, atlassian-2019-jira-event-driven, reddit-2020-chuyen-sang-kubernetes, eleme-2020-giao-dich-phan-5, uber-2025-compute-len-kubernetes, openai-2018-kubernetes-2500-node, openai-2021-kubernetes-7500-node, stripe-2026-tu-sua-fleet-database, yelp-2021-kafka-on-paasta-phan-1, yelp-2022-kafka-on-paasta-phan-2, flyio-2022-fly-postgres, monzo-2024-queue-tren-kafka, monzo-2020-autoscaling, doximity-2022-ruby-kafka, notion-2026-dlq-explorer, quora-2013-distributed-cron, soundcloud-2016-lessons-in-resilience, yelp-2020-cassandra-kubernetes-operator, grammarly-2021-aws-nhieu-region, railway-2022-logs-v2, yahoo-2015-bookkeeper, achievers-2022-service-mesh-phan-1, uber-2026-hybrid-core-allocation, line-2026-flava-dbaas, coinbase-2026-temporal-cloud, monzo-2022-scaling-on-call, monzo-2022-deploy-100-lan-ngay, tinder-2022-api-gateway, medium-2018-microservice-architecture, booking-2019-reliability-va-product-team, gojek-2020-nang-cap-kubernetes-gke, mercari-2022-embedded-sre, railway-2023-horizontal-scaling, spotify-2021-kubernetes-cho-developer, amazon-2014-apollo-deployment, mercari-2022-gioi-thieu-embedded-sre, slack-2023-migrate-imdsv2, notion-2026-spark-kubernetes-chi-phi]
---
# Nền tảng nội bộ cho service (đường ray chung)

## Bài toán
Tách hệ thống thành nhiều phần (service, hoặc component trong một monolith) giải được bài toán tổ chức. Nhưng nếu mỗi team tự làm RPC, retry, log, metric, contract theo cách riêng, thì ta chỉ đổi một kiểu hỗn loạn lấy một kiểu khác. Câu hỏi: **cần xây gì chung**, và xây lúc nào?

## Diễn tiến theo thời gian
- **2010→2013 · Twitter:** khi tách monolith Ruby sang JVM, mỗi team làm concurrency và networking một kiểu, dẫn tới retry storm và không có back-pressure. Họ xây:
  - **Finagle + Futures:** thư viện client/server chung có pool kết nối, failover, load balancing;
  - **Viz** (metric) và **Zipkin** (tracing) tích hợp sẵn trong Finagle;
  - **Decider** để bật/tắt tính năng runtime, thay cho phối hợp deploy giữa các team.

  [[twitter-2013-tweets-per-second]]
- **2011 · Netflix:** đã có Chaos Monkey và load balancer tầng giữa tự viết (cân bằng theo instance, không theo zone). Bài học từ sự cố AWS: công cụ cấu hình chỉ đổi được từng phần nhỏ, nên rút khỏi zone phải nhờ từng team làm tay. Cần thao tác hàng loạt "một nút bấm". [[netflix-2011-bai-hoc-aws-outage]]
- **2013→2021 · SoundCloud:** vài chục BFF dùng chung một **thư viện edge** (rate limit, xác thực, cache control), bản mới được rollout bán tự động tới mọi BFF trong vài giờ; BFF bảo trì theo **inner source** với Core team duyệt. [[soundcloud-2021-bff]]
- **2013 · Quora:** cron phân tán dùng chung: worker cài một package, giữ job trong bảng trung tâm, mỗi job chạy trong process con riêng. [[quora-2013-distributed-cron]]
- **2014 · Amazon:** các team tự viết automation deploy riêng, lặp lại công sức và khó làm đúng trên fleet nhiều data center; Amazon dựng **Apollo** làm dịch vụ deploy dùng chung (sau này thành nền cho AWS CodeDeploy). [[amazon-2014-apollo-deployment]]
- **2015 · Uber:** hơn 500 service với contract lỏng; một kỹ sư gọi đó là "API monolith phân tán". Họ chọn **Thrift** làm IDL (contract chặt, sinh client đa ngôn ngữ), phát hành client qua pip/npm, và viết thư viện chịu lỗi theo mẫu Hystrix/Finagle. [[uber-2015-soa]]
- **~2015 · Allegro:** có team kỹ thuật lo event bus, discovery, thư viện chung; bài học là phần kỹ thuật dùng chung (job nền, cache) phải có chủ sở hữu rõ. [[allegro-2015-tien-hoa-kien-truc]]
- **2015 · Yahoo:** log nhân bản (BookKeeper) thành dịch vụ dùng chung cho WAL của file system và queue messaging đa tenant. [[yahoo-2015-bookkeeper]]
- **2016 · Uber (qua HighScalability):** những thứ ước gì làm sớm: truyền context xuyên ngôn ngữ, tracing, log có cấu trúc kèm back-pressure và "tính tiền" theo lượng log, dashboard chuẩn tự sinh. Nguyên tắc: **chỉ dùng cà rốt, không dùng gậy**. [[uber-2016-bai-hoc-2000-ky-su]]
- **2016 · Ele.me:** cụm RabbitMQ **dùng chung** nhiều nghiệp vụ, cộng client tự đóng gói hiểu sai tham số, làm sập cả cụm. Hệ "đơn hàng ảo" (bảng cơ bản + bảng mở rộng) cho phép nghiệp vụ mới tích hợp trong 2–3 ngày: nguyên mẫu của một PaaS giao dịch. [[eleme-2020-giao-dich-phan-5]]
- **2016 · SoundCloud:** chính sách chịu lỗi (failure accrual, phân loại phản hồi, load balancing phía client) ghép từ module của Finagle vào client HTTP chung. [[soundcloud-2016-lessons-in-resilience]]
- **2017–2018 · Grab:** **Grab-Kit** sinh service Go từ file `.proto`; middleware chuẩn (log, circuit breaker, stats, profiling); dashboard DataDog tự sinh từ `metrics.yaml`. Theo Grab, GrabFood tiết kiệm tới 70% thời gian dựng service. [[grab-2018-grab-kit]]
- **2017 · Segment:** biến tối ưu chi phí thành mặc định: module Terraform (cluster, service, worker, auto-scaling) cho mọi service mới, "cách dễ là cách đúng". [[segment-2017-dynamodb-trieu-do]]
- **2018 · Segment (phản ví dụ):** có thư viện chung nhưng **không có công cụ test/deploy hàng loạt**, nên mỗi service mắc kẹt ở một phiên bản khác nhau và lợi ích của thư viện chung đảo ngược. Họ giải bằng cách gom về một service, một phiên bản cho mỗi dependency, và Traffic Recorder cho test. [[segment-2018-goodbye-microservices]]
- **2018→2021 · OpenAI:** Kubernetes làm nền cho nghiên cứu, từ 2.500 lên một cụm 7.500 node. etcd phải chạy trên SSD cục bộ (bị giới hạn bởi latency chứ không phải IOPS); API server và etcd chạy ngoài cụm; quota theo team bằng taint và admission webhook; gang scheduling; preflight test GPU trước khi node nhận việc. [[openai-2018-kubernetes-2500-node]] [[openai-2021-kubernetes-7500-node]]
- **2018 · Medium:** khi chuyển sang microservice, **tách "xây service" khỏi "chạy service"**: Istio + Envoy cho mạng, gRPC cho giao tiếp, container trên ECS chuyển dần sang Kubernetes, hệ build/deploy BBFD (service chỉ khai cổng và lệnh build/test/start), mỗi service tự có dashboard, alert, log search Datadog đồng nhất. [[medium-2018-microservice-architecture]]
- **2019 · Grab:** load balancing phía client tự xây (CSDP, dùng etcd); Grab-Kit có sẵn fallback trả cache khi service phía dưới không phản hồi. [[grab-2019-bulkhead-fallback]]
- **2019 · Atlassian:** **sidecar client** cho Tenant Context Service (cache dài + invalidate qua SNS, gọi song song nhiều region), vì người làm service biết cách gọi tốt nhất. [[atlassian-2019-multi-region-latency-thap]]
- **2019 · Disney Hotstar:** core image theo ngôn ngữ, thư viện deploy nhận config JSON, logging mặc định; developer chỉ khai tên team. [[hotstar-2020-ec2-sang-container]]
- **2019→2021 · SoundCloud:** VAS là điểm vào chuẩn cho mỗi aggregate (Track, Playlist), gom logic fetch và phân quyền trước đây nằm rải ở các BFF; contract qua IDL (Twinagle). [[soundcloud-2021-value-added-services]]
- **2019 · Atlassian:** tính năng realtime cho Jira chỉ cần một service mỏng ghép các khối nền tảng có sẵn: event bus StreamHub (mỗi consumer một SQS), FPS (pub/sub frontend), Permissions service, ID chuẩn ARI/AVI. Jira và StreamHub không phải sửa gì. [[atlassian-2019-jira-event-driven]]
- **2019 · Booking.com:** mặc định team sản phẩm tự lo độ tin cậy (mức 3), nên team reliability phải làm **tài liệu, công cụ tự động và đào tạo** cho từng mục việc vận hành để team sản phẩm tự làm được. [[booking-2019-reliability-va-product-team]]
- **2020 · Shopify (trong monolith):** "đường ray" cho component: Rails Engines, contract bằng Sorbet, **Packwerk** kiểm tra phụ thuộc tĩnh ngay trong PR. Bài học họ nêu: ép pattern đồng loạt mà không giải bài toán thật thì phản tác dụng. [[shopify-2020-monolith-state]]
- **2020 · Uber:** ở mức ~2.200 service, "đường ray" là cấu trúc: domain, layer, **gateway** làm điểm vào duy nhất, **extension** để mở rộng mà không sửa lõi. [[uber-2020-doma]]
- **2020 · GitHub:** deploy bằng chatops qua một kênh Slack vỡ khi số developer gấp đôi; chuyển sang hệ thống deploy dạng máy trạng thái có UI. Xem [[deploy-va-release-an-toan]]. [[github-2021-cai-thien-deploy]]
- **2020 · Airbnb:** framework mock phụ thuộc bằng fixture YAML cho shallow integration test; pipeline riêng cho mỗi service. [[airbnb-2020-test-pipeline-soa]]
- **2020 · Pinterest:** cache cung cấp như một dịch vụ: **mcrouter sidecar** cạnh mỗi service, cấu hình tập trung (một thay đổi áp lên hàng chục nghìn máy cùng lúc là một rủi ro), observability có sẵn. [[pinterest-2020-scale-cache]]
- **2020 · Reddit:** chuyển từ EC2 ASG + sidecar (Terraform, Puppet) sang Kubernetes nhưng **giữ trừu tượng dev đã quen**: namespace theo service, Deployment tương ứng ASG, sidecar trong pod; manifest sinh bằng Starlark thay helm chart. [[reddit-2020-chuyen-sang-kubernetes]]
- **2020 · Monzo:** autoscaling là việc của nền tảng: ba chế độ (Manual, Vertical mặc định, Horizontal) ghép VPA và HPA, envoy sidecar tự scale trong suốt. Bài học: VPA bật Auto evict hàng nghìn pod không giới hạn (Monzo đóng góp rate limit), cần Pod Disruption Budget, HPA tính trên cả pod nên envoy kích scale. [[monzo-2020-autoscaling]]
- **2020 · Yelp:** Cassandra lên PaaSTA (Kubernetes) bằng operator; spec tối thiểu đã cho cụm cấu hình tốt có TLS, EBS gắn lại được để tách compute khỏi storage. [[yelp-2020-cassandra-kubernetes-operator]]
- **2020 · Gojek:** team Engineering Platform nâng cấp GKE mỗi quý; mặc định của nền tảng quyết định nâng cấp có làm down service không: cụm regional, replica tối thiểu bằng số zone, pod anti-affinity; script báo trạng thái pod kèm **team sở hữu tra từ service registry**. [[gojek-2020-nang-cap-kubernetes-gke]]
- **2021 · SoundCloud:** gateway cho mỗi domain gom phân quyền và query/command (theo tinh thần CQRS) ở một chỗ, bớt logic trùng lặp ở các BFF. [[soundcloud-2021-domain-gateway]]
- **2021→2022 · Yelp:** đưa Kafka từ EC2 + Puppet lên PaaS nội bộ PaaSTA (Kubernetes) bằng operator tự viết và Cruise Control: dùng chung CLI, config và quy trình với service, thời gian dựng cụm mới giảm một nửa. [[yelp-2021-kafka-on-paasta-phan-1]] [[yelp-2022-kafka-on-paasta-phan-2]]
- **2021→2022 · Fly.io:** không làm managed database mà làm "automated database": Postgres là một app chạy trên nền tảng như mọi app khác. Theo Fly.io, phần lớn việc "làm Postgres" thực ra là việc nền tảng (volume, snapshot block device, health check) dùng được cho mọi app. [[flyio-2022-fly-postgres]]
- **2021 · Grammarly:** tài khoản AWS mới (đủ dịch vụ cấu hình sẵn) tạo tự động qua một form trong khoảng 2 giờ bằng Terraform + Go, để migration nhiều region không thành gánh nặng cho developer. [[grammarly-2021-aws-nhieu-region]]
- **2021 · Monzo:** phi tập trung on-call ("On-call 3.0"): alert định tuyến thẳng tới team sở hữu; nền tảng lo monitoring, alerting và định tuyến để team nào cũng trực được. [[monzo-2022-scaling-on-call]]
- **2021→2022 · Mercari:** chuyển monolith PHP từ GCE lên GKE để dùng chung công cụ của microservice; **k8s-kit** (CUE) gói cách sửa lỗi đã biết vào mặc định: một dòng `workloadIdentity: true` sinh luôn initContainer chờ metadata server, team không cần biết lỗi timeout đó. [[mercari-2022-embedded-sre]]
- **2021 · Spotify:** khi team hạ tầng giữ cluster Kubernetes ở nhiều region, người sở hữu service phải đổi nhiều context để xem service của mình; plugin Kubernetes cho Backstage gom trạng thái **theo service** (lỗi, mức gần trần autoscaler, restart) từ mọi cluster vào service catalog. [[spotify-2021-kubernetes-cho-developer]]
- **2022 · Twitter:** từ "mỗi team tự ingest dữ liệu" (~2 tuần mỗi dataset) sang framework cấu hình hoá trên Dataflow/Airflow: hơn 1.000 dataset, mỗi dataset mới chỉ mất 1 giờ. [[twitter-2022-exabyte-len-gcp]]
- **2022 · Monzo:** rollback tự động trở thành mặc định cho mọi service, giữ nguyên CLI và Slack quen thuộc. [[monzo-2022-argo-rollouts]]
- **2022→2024 · Cloudflare:** thay truy cập DB trực tiếp bằng một gRPC API do team DNS sở hữu (rate limit, cache, audit ở một chỗ). Đây là điều kiện để cutover không downtime. [[cloudflare-2024-migrate-dns-db]]
- **2022 · Doximity:** gem nội bộ `dox-messaging` có factory và object cấu hình chung nên thay client Kafka bên dưới (ruby-kafka → rdkafka) mà mọi app giữ nguyên interface. [[doximity-2022-ruby-kafka]]
- **2022 · Railway:** log của hơn 500.000 deployment từ polling Docker mỗi 2 giây sang Vector cục bộ → Vector trung tâm (filesystem cho vài giờ, GCS cho lâu dài) và gRPC stream tới frontend, để Docker daemon chỉ lo giữ deployment chạy. [[railway-2022-logs-v2]]
- **2022 · Achievers:** service mesh Istio thay Kong làm gateway và mesh; sidecar thành một phần của mọi pod nên các mặc định của nền tảng (thứ tự khởi động, ngưỡng autoscaling, xử lý tín hiệu tắt) phải sửa theo. [[achievers-2022-service-mesh-phan-1]]
- **2022 · Monzo:** hơn 2.000 service, hơn 100 deploy/ngày; một review là được deploy, bù bằng **guardrail dựng sẵn** (chặn deploy chưa qua staging, metric và alert mặc định, cảnh báo migration chưa chạy, tier service), CLI có chủ kiến che Kubernetes, công nghệ đồng nhất để guardrail dùng lại được. [[monzo-2022-deploy-100-lan-ngay]]
- **2022 · Tinder:** hơn 500 microservice, mỗi team một API gateway bên thứ ba khác nhau. TAG (trên Spring Cloud Gateway): **framework chung, mỗi team dựng instance riêng bằng cấu hình**; session, auth, quét schema, phát hiện bot là filter chung. [[tinder-2022-api-gateway]]
- **2022 · Mercari:** tách **platform engineering** (công cụ cho team sản phẩm tự đi hết vòng đời, khoảng 80% vấn đề chung) khỏi **SRE** (20% riêng theo service); SRE là khách hàng của team Platform và phản hồi để cải tiến công cụ. [[mercari-2022-gioi-thieu-embedded-sre]]
- **2023 · Railway:** PaaS thêm replica cho service: đổi mô hình dữ liệu từ một deployment sang nhiều **deployment instance**, orchestrator riêng trên Temporal, **control plane mạng theo sự kiện** đẩy IPv6 mới tới proxy và DNS trong vài mili giây; mở mọi thứ qua API để người dùng tự viết autoscaler (theo Railway). [[railway-2023-horizontal-scaling]]
- **2023 · Slack:** team Cloud Foundations cung cấp **module Terraform chuẩn** (AutoScaling group, S3, RDS) cho team service; đổi mặc định bảo mật (IMDSv2) ở một chỗ là mọi team nhận, kèm module danh sách ngoại lệ cho team chưa sẵn sàng. [[slack-2023-migrate-imdsv2]]
- **2024→2025 · Uber:** tầng **Federator** phía trên các cụm Kubernetes: workload gửi vào region chứ không vào cụm, nên chịu được cụm hay zone hỏng, cân tải giữa cụm, và thêm, bớt cụm mà team ứng dụng không phải biết. Họ giữ cả UI quan sát cũ bằng cách nhân bản trạng thái từ etcd sang Cassandra. [[uber-2025-compute-len-kubernetes]]
- **2024 · Monzo:** một client library biến Kafka thành queue cho hơn 400 service và 2.500 topic: bỏ thứ tự để có dead letter riêng mỗi consumer group và xử lý song song trong partition (commit theo watermark, giới hạn "max runaway"); tổ hợp tuỳ chọn sai thì **lỗi biên dịch**. [[monzo-2024-queue-tren-kafka]]
- **2026 · Stripe:** nền tảng tự sửa DB mô phỏng bằng **chính code thực thi** (interface bọc Temporal có bản thật và bản trong bộ nhớ), nên kế hoạch không lệch khỏi thực tế; thêm kiểu bố trí shard mới không cần sửa code. [[stripe-2026-tu-sua-fleet-database]]
- **2026 · Notion:** DLQ Explorer cho kỹ sư giao diện có kiểm soát thay cho quyền S3 trực tiếp: query dead task theo cell, re-enqueue có lý do và vết kiểm toán. [[notion-2026-dlq-explorer]]
- **2026 · Uber:** cấp phát CPU lai (riêng + chia sẻ) làm ở agent trên host; Kubernetes chưa hỗ trợ nên tách code cgroups thành thư viện và bọc thành plugin CRI để giữ hiệu quả khi chuyển sang Kubernetes. [[uber-2026-hybrid-core-allocation]]
- **2026 · LINE (LY Corp):** gộp hai private cloud thành Flava; DBaaS dựng bằng operator trên Kubernetes, tách **infra operator** biểu diễn VM/volume/DNS thành resource để code DBaaS chỉ lo logic database; mọi DBMS chung một UI và quy trình; migration là công cụ tự phục vụ cho developer. [[line-2026-flava-dbaas]]
- **2026 · Coinbase:** một cụm Temporal dùng chung tự host (persistence tự viết) giúp áp dụng nhanh rồi thành nút thắt: latency phụ thuộc hàng xóm, on-call riêng, nâng cấp chậm, blast radius lớn; chuyển hơn 300 namespace sang Temporal Cloud, giữ seam trong **thư viện client dùng chung**. [[coinbase-2026-temporal-cloud]]
- **2026 · Notion:** gom mọi job Spark về một nền Kubernetes chung (EMR on EKS) để tối ưu chi phí một lần cho tất cả; đánh đổi chi phí/độ tin cậy đưa ra cho chủ job dưới dạng vài mức đặt tên thay vì con số. [[notion-2026-spark-kubernetes-chi-phi]]

## Các lựa chọn và đánh đổi
| Thứ được chuẩn hoá | Ví dụ | Lợi ích | Rủi ro |
|---|---|---|---|
| Contract / IDL | Thrift (Uber), proto (Grab), Sorbet (Shopify) | Deploy độc lập, sinh client | Công cụ non cho một số ngôn ngữ (Uber nêu với Python/Node) |
| Thư viện RPC + chịu lỗi | Finagle (Twitter), thư viện resilience (Uber) | Retry/back-pressure nhất quán | Mọi service phụ thuộc một thư viện |
| Observability mặc định | Viz/Zipkin, dashboard Grab-Kit | Có metric mà không phải nhớ thêm | Phải giữ đồng bộ khi metric đổi |
| Feature flag runtime | Decider (Twitter) | Tách deploy khỏi release | Thêm trạng thái phải quản lý |
| Kiểm tra ranh giới tự động | Packwerk, linter của GitHub ([[github-2021-partitioning-mysql]]) | Chặn vi phạm trước khi merge | Cần cả văn hoá, không chỉ công cụ |
| Cấu trúc tổ chức service | Gateway + layer (Uber DOMA) | Migrate phía sau gateway | Thêm một tầng phải duy trì |

## Quy tắc rút ra
1. **Đường ray phải có trước, hoặc cùng lúc, với làn sóng tách.** Twitter và Uber đều xây thư viện chung *trong lúc* tách; Segment thiếu công cụ hàng loạt nên phải quay lại.
2. **Thư viện chung mà không cập nhật hàng loạt được thì còn tệ hơn không có**, vì các phiên bản sẽ trôi lệch nhau (Segment).
3. Contract chặt là điều kiện để deploy độc lập thật sự (Uber 2015).
4. Công cụ **nhanh, tĩnh, nằm trong PR** được dùng; công cụ chậm, nhiễu bị bỏ (Shopify bỏ Wedge chuyển sang Packwerk).
5. Công cụ không thay được việc thuyết phục người dùng: Shopify chuyển từ ép luật sang tăng khả năng và động lực cho developer.
6. **"Chỉ dùng cà rốt, không dùng gậy"** (Uber 2016): làm công cụ dễ tới mức không ai muốn làm cách khác; chỉ ép buộc khi liên quan bảo mật hay tuân thủ.
7. **Sidecar** để đưa client và cache chuẩn vào mọi service bất kể ngôn ngữ (Pinterest mcrouter, Atlassian TCS client).
8. **Microservice đẩy nút cổ chai sang deploy; dịch vụ deploy chung là nền tảng nội bộ đầu tiên đáng làm** (Amazon Apollo, trước 2014). [[amazon-2014-apollo-deployment]]
9. **Module hạ tầng dùng chung là đòn bẩy để đổi mặc định cho mọi team ở một chỗ**, kèm cơ chế ngoại lệ cho team chưa sẵn sàng (Slack 2023); gom workload về một nền tảng trước rồi tối ưu chi phí một lần cho tất cả (Notion 2026). [[slack-2023-migrate-imdsv2]] [[notion-2026-spark-kubernetes-chi-phi]]
10. **Tách làm công cụ chung (platform) khỏi áp dụng vào từng service (SRE)**; xem [[mo-hinh-to-chuc-sre]]. [[mercari-2022-gioi-thieu-embedded-sre]]

## Câu hỏi mở
- Bao nhiêu service hay bao nhiêu team thì nên đầu tư một đội "developer experience" riêng? Các nguồn không nêu ngưỡng.
- Liên hệ: [[monolith-va-microservices]], [[hot-partition-va-thundering-herd]] (retry storm khi thiếu thư viện chung).
- Liên hệ: [[cache-va-invalidation]] (lease/single-flight, invalidate giữa region, cache như một dịch vụ).
- Liên hệ: [[event-driven-va-message-queue]] (Kafka/queue như nền tảng dùng chung: thư viện của Monzo, PaaSTA của Yelp, StreamHub của Atlassian).
- Liên hệ: [[tu-dong-hoa-van-hanh]] (operator, autoscaling, tự sửa fleet như việc của nền tảng).
- Liên hệ: [[xu-ly-su-co-va-on-call]] (nền tảng monitoring và định tuyến alert để mỗi team tự trực, Monzo 2021).
