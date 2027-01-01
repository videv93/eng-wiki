---
type: "company"
name: "Netflix"
years: "2011–2024"
sources: 38
---
# Netflix

## Mạch tiến hoá
Incident hỏng DB năm 2008 dẫn tới 7 năm lên AWS theo hướng cloud-native [[netflix-2016-cloud-migration]]. Bài kiểm tra lớn đầu tiên là incident AWS US-East năm 2011: kiến trúc stateless, nhiều zone, fallback chịu được, nhưng rút khỏi zone phải làm tay. Từ đây xuất hiện ý tưởng Chaos Gorilla và hướng đa region [[netflix-2011-bai-hoc-aws-outage]]. Đa region lại nhân ba dữ liệu cache, nên EVCache chuyển một phần từ RAM sang SSD [[netflix-2018-evcache-ram-sang-ssd]]. Về tổ chức vận hành, năm 2020 Netflix mô tả team CORE: các team tự vận hành service của mình, còn CORE canh KPI kinh doanh, incident commander liên team và postmortem [[netflix-2020-centralized-sre]]. Ở mảng Studio, năm 2020 một app mới đặt ranh giới repository để đổi nguồn dữ liệu từ monolith sang service mới mà không đụng logic [[netflix-2020-hexagonal]]. Năm 2021 một team sản phẩm của Studio chuyển workflow bất đồng bộ lên nền tảng nội bộ Cosmos để có observability sẵn [[netflix-2021-observability-async-workflow]]. Năm 2022 nền tảng Data Mesh mở rộng từ CDC thành đường mặc định để di chuyển và xử lý dữ liệu giữa các hệ [[netflix-2022-data-mesh-platform]]. Ở mảng dữ liệu, ngay từ 2014 data warehouse đã nằm trên S3 tách khỏi compute, nên thêm Presto cho truy vấn tương tác chỉ là dựng thêm một cluster đọc chung dữ liệu [[netflix-2014-presto-tren-aws]]. Năm 2018, công cụ observability của Netflix bỏ việc lưu hết log, chuyển sang lọc trên luồng, và gom trace theo phiên phát thay vì theo request [[netflix-2018-bai-hoc-cong-cu-observability]]. Incident ELB của AWS đêm Giáng sinh 2012 cho thấy thiết kế ba AZ không đỡ được lỗi cấp region [[netflix-2012-su-co-dem-giang-sinh]]; cuối 2013 Netflix chạy active-active giữa hai region ở Mỹ, diễn tập cả cắt network giữa region lẫn dồn toàn bộ traffic sang một region [[netflix-2013-active-active-multi-region]]. Năm 2021, xác thực user và thiết bị được dời ra edge, bên trong chỉ truyền identity có ký (Passport) [[netflix-2021-edge-authentication-passport]]. Năm 2023, nhiều model recommendation và search riêng cho từng use case được gộp thành một model multi-task với một pipeline offline và một API chung, mỗi use case vẫn có môi trường triển khai riêng [[netflix-2023-gop-model-recommendation]]. Với nền tảng encode Cosmos (thiết kế từ 2018), Netflix tự xây priority queue Timestone vì cần đảm bảo một việc một worker và khoá theo project ngay trong queue [[netflix-2022-timestone-priority-queue]]. Trước khi xong migration, Netflix đã thêm autoscale dự đoán Scryer (2013) vì instance khởi động quá chậm cho autoscale phản ứng [[netflix-2013-scryer-predictive-autoscaling]]. Mảnh cuối rời data center là billing (xong 4/1/2016), chuyển theo ba hồi với Oracle bị tách thành Cassandra và MySQL [[netflix-2016-billing-migration-phan-1]] [[netflix-2016-billing-migration-phan-2]] [[netflix-2016-billing-migration-phan-3]]. Cùng năm, quy trình nội dung nhiều ngày chuyển từ choreography pub/sub sang orchestrator Conductor [[netflix-2016-conductor-orchestrator]]. Ở data layer và edge sau khi lên cloud: kho lịch sử xem trên Cassandra đi từ wide row + cache tới tách dữ liệu sống/nén rồi shard theo loại và tuổi (2012–2018) [[netflix-2018-time-series-storage-phan-1]] [[netflix-2018-time-series-storage-phan-2]]; load balancer của Zuul chuyển sang choice-of-2 với utilization do server tự báo (2018) [[netflix-2018-edge-load-balancing]]; DBLog đưa CDC kèm dump không khoá bảng vào nền tảng sync Delta [[netflix-2019-dblog-cdc]]; và mảng Studio chuyển API gộp tập trung sang GraphQL Federation để đội domain tự sở hữu phần graph của mình [[netflix-2020-graphql-federation]]. RENO kết hợp push và pull để cập nhật mọi thiết bị của member, vì TV tắt phần lớn thời gian [[netflix-2022-rapid-event-notification]]. Metric của Netflix nằm trong Atlas từ 2012, hệ in-memory đặt khôi phục dịch vụ trên giữ đủ dữ liệu [[netflix-2014-atlas]]. Tới 2024, cách chia event theo thời gian trên Cassandra thành một service chung cho mọi team [[netflix-2024-timeseries-abstraction]]. CDN của Netflix từ 2016 xếp hạng nội dung theo từng file thay vì từng phim [[netflix-2017-content-popularity]], còn service counter năm 2024 dựng trên kho event theo thời gian và cộng dồn ở nền [[netflix-2024-distributed-counter]]. Năm 2018, team bảo mật công bố cách dùng CloudTrail để phát hiện credential bị lấy cắp [[netflix-2018-phat-hien-lo-credential-aws]]. Năm 2018, Keystone đã chạy hàng nghìn job streaming theo kiểu khai báo rồi tự đối chiếu [[netflix-2018-keystone]]. Năm 2020, hệ tracing của Edgar đổi kho và lọc trace để giữ đủ đường streaming với chi phí thấp hơn [[netflix-2020-edgar-tracing]]. Tháng 10/2012, Netflix rút được một zone hỏng trong 20 phút nhờ đã diễn tập [[netflix-2012-su-co-aws-thang-10]]. Năm 2011, Netflix dựng một cluster Cassandra 288 instance chỉ để thử cả database lẫn automation của mình [[netflix-2011-benchmark-cassandra]]. Năm 2019, MezzFS cho các worker encode đọc file hàng trăm GB trên S3 mà chỉ tải phần cần [[netflix-2019-mezzfs]]. Năm 2019, Netflix gom lineage từ nhiều engine về một graph, để biết một thay đổi ảnh hưởng tới ai [[netflix-2019-data-lineage]]. Năm 2020, Netflix ghép flow log của AWS với chủ của từng IP để nhìn được network [[netflix-2020-vpc-flow-logs]]. Từ trước đó, năm 2012, Netflix API đã bọc mọi lời gọi dependency để một service chậm không kéo sập tất cả [[netflix-2012-fault-tolerance]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2008 | 2. Tăng trưởng | Hỏng DB, 3 ngày không gửi được DVD; quyết định lên AWS. | [[netflix-2016-cloud-migration]] |
| 2011 | 3. Quy mô lớn | Incident AWS US-East: sống sót nhờ stateless, nhiều zone, fallback, N+1; rút zone bằng tay; ý tưởng Chaos Gorilla, đa region. | [[netflix-2011-bai-hoc-aws-outage]] |
| 2011 | 2. Tăng trưởng | Benchmark Cassandra 288 instance trên AWS, 1,1 triệu lượt ghi mỗi giây. | [[netflix-2011-benchmark-cassandra]] |
| 2012 | 3. Quy mô lớn | Đêm Giáng sinh: dữ liệu trạng thái ELB của AWS bị xoá nhầm, streaming trên TV ở châu Mỹ gián đoạn khoảng 7 giờ; chịu được mất AZ nhưng chưa chịu được lỗi cấp region. | [[netflix-2012-su-co-dem-giang-sinh]] |
| 2012→2018 | 3. Quy mô lớn | Lịch sử xem trên Cassandra: wide row + EVCache → LiveVH/CompressedVH + chunk; dữ liệu −6x, latency đọc −5x (bài 1/2018). | [[netflix-2018-time-series-storage-phan-1]] |
| 2012→2014 | 3. Quy mô lớn | Atlas: metric nhiều chiều trong RAM, cluster chia theo tuổi, hơn 1,2 tỉ time series. | [[netflix-2014-atlas]] |
| 2012 | 2. Tăng trưởng | EBS suy giảm ở một zone của AWS; rút traffic khỏi zone trong 20 phút. | [[netflix-2012-su-co-aws-thang-10]] |
| 2012 | 3. Quy mô lớn | Bọc mọi dependency bằng pool riêng, timeout, circuit breaker và fallback. | [[netflix-2012-fault-tolerance]] |
| 2013 | 3. Quy mô lớn | Active-active us-east-1 + us-west-2: stateless, không gọi xuyên region, DNS hai lớp, Zuul chặn traffic nhầm region và đặt trần, Cassandra đa region, EVCache invalidate qua SQS, Chaos Kong. | [[netflix-2013-active-active-multi-region]] |
| 2013 | 3. Quy mô lớn | Scryer: autoscale dự đoán theo mẫu traffic ngày/tuần (instance lên mất 10–45 phút), Amazon Auto Scaling phản ứng làm lưới an toàn. | [[netflix-2013-scryer-predictive-autoscaling]] |
| 2014 | 3. Quy mô lớn | Presto trên DW 10 PB ở S3: khoảng 250 worker, 2.500 query/ngày làm việc, cluster cách ly đọc chung S3; Hive/Pig vẫn cho production; đóng góp S3 và Parquet ngược lên upstream. | [[netflix-2014-presto-tren-aws]] |
| 2015 | 3. Quy mô lớn | Mọi service phục vụ khách hàng đã trên cloud; còn billing và dữ liệu cá nhân. | [[netflix-2016-cloud-migration]] |
| 2016 | 3. Quy mô lớn | 1/2016: tắt data center cuối cùng của streaming; mở thêm 130 quốc gia; gần bốn số 9. | [[netflix-2016-cloud-migration]] |
| 2016 | 4. Điều chỉnh | Billing rời data center (xong 4/1/2016) theo ba hồi: nước mới trên cloud, chuyển ứng dụng, cuối cùng Oracle → Cassandra + MySQL trên EC2. | [[netflix-2016-billing-migration-phan-1]] |
| 2016 | 4. Điều chỉnh | Billing phần 2: Cassandra một column family theo khách, migrate từng nước bằng tắt API ghi + comparator, Mỹ cuối cùng. | [[netflix-2016-billing-migration-phan-2]] |
| 2016 | 4. Điều chỉnh | Billing phần 3: Oracle 10 TB → MySQL trên EC2 (synchronous DRBD, replica đa region) bằng GoldenGate hai chiều để rollback được. | [[netflix-2016-billing-migration-phan-3]] |
| 2016 | 3. Quy mô lớn | Conductor: orchestrator workflow (JSON DSL, Decider, worker tự poll) thay choreography pub/sub; 2,6 triệu flow năm đầu. | [[netflix-2016-conductor-orchestrator]] |
| 2016→2018 | 3. Quy mô lớn | Preview và mở 130 nước: shard cluster theo loại dữ liệu rồi theo tuổi (Recent/Past/Historical), TTL, chỉ lưu thay đổi (bài 11/2018). | [[netflix-2018-time-series-storage-phan-2]] |
| 2016→2017 | 3. Quy mô lớn | Open Connect đặt và nhân bản nội dung theo độ phổ biến của từng file, cùng hiệu quả với 50% dung lượng. | [[netflix-2017-content-popularity]] |
| 2018 | 3. Quy mô lớn | EVCache (hàng PB, 3 region) chuyển một phần từ RAM sang SSD: Moneta (RocksDB) rồi memcached extstore. | [[netflix-2018-evcache-ram-sang-ssd]] |
| 2018 | 3. Quy mô lớn | Công cụ observability: lọc log trên luồng bằng Mantis, trace gom theo playback session + analyzer, kho theo cách đọc (Elasticsearch → Cassandra khi ghi tăng, Hive cho dữ liệu cũ). | [[netflix-2018-bai-hoc-cong-cu-observability]] |
| 2018 | 3. Quy mô lớn | Timestone: priority queue linearizable trên Redis bền, exclusive queue cho việc không song song; 30.000 dequeue/giây năm 2022 (bài 9/2022). | [[netflix-2022-timestone-priority-queue]] |
| 2018 | 3. Quy mô lớn | Load balancer edge Zuul: choice-of-2 + utilization server báo qua header, probation, warmup; lỗi giảm nhiều bậc. | [[netflix-2018-edge-load-balancing]] |
| 2018 | 3. Quy mô lớn | DBLog: CDC + dump theo chunk xen kẽ log bằng watermark, không khoá bảng; nền của Delta từ 2018 (bài 12/2019). | [[netflix-2019-dblog-cdc]] |
| 2018 | 3. Quy mô lớn | Phát hiện credential EC2 bị dùng ngoài máy gốc, chỉ bằng CloudTrail. | [[netflix-2018-phat-hien-lo-credential-aws]] |
| 2018 | 3. Quy mô lớn | Keystone: khai báo trạng thái mong muốn cho hàng nghìn job streaming, mỗi job một cluster Flink. | [[netflix-2018-keystone]] |
| 2019→2020 | 3. Quy mô lớn | Studio Edge: GraphQL Federation, Domain Graph Service, schema registry, gateway query plan; 70 DGS (bài 11/2020). | [[netflix-2020-graphql-federation]] |
| 2019 | 3. Quy mô lớn | MezzFS mount object S3 thành file, tự chọn cỡ buffer theo kiểu đọc. | [[netflix-2019-mezzfs]] |
| 2019 | 3. Quy mô lớn | Data lineage gom từ nhiều engine về một graph. | [[netflix-2019-data-lineage]] |
| 2020 | 3. Quy mô lớn | CORE: SRE trung tâm không sở hữu service, trực alert trên KPI kinh doanh, làm Incident Manager. | [[netflix-2020-centralized-sre]] |
| 2020 | 4. Điều chỉnh | App Studio dùng kiến trúc lục giác để sống cạnh monolith đang bị tách; đổi nguồn đọc sang service mới bằng một dòng cấu hình trong 2 giờ. | [[netflix-2020-hexagonal]] |
| 2020 | 3. Quy mô lớn | Edgar: 100% trace đường streaming, Elasticsearch → Cassandra trên EBS, tail sampling. | [[netflix-2020-edgar-tracing]] |
| 2020 | 3. Quy mô lớn | Ghép VPC Flow Logs với chủ của từng IP để thấy phụ thuộc giữa app. | [[netflix-2020-vpc-flow-logs]] |
| 2021 | 3. Quy mô lớn | Prodicle Distribution chuyển workflow bất đồng bộ (watermark) lên nền tảng Cosmos có cổng quan sát Nirvana (1–4/2021). | [[netflix-2021-observability-async-workflow]] |
| 2021 | 3. Quy mô lớn | Xác thực dời ra edge (Zuul + EAS); bên trong truyền Passport có HMAC; CPU mỗi request của API −30%. | [[netflix-2021-edge-authentication-passport]] |
| 2022 | 3. Quy mô lớn | Data Mesh: từ CDC cho Studio thành nền tảng di chuyển/xử lý dữ liệu chung (connector, Flink processor, Kafka, schema Avro bắt buộc). | [[netflix-2022-data-mesh-platform]] |
| 2022 | 3. Quy mô lớn | RENO báo thay đổi tới thiết bị: push kết hợp pull, queue và cluster theo priority, khoảng 150.000 event/giây lúc đỉnh. | [[netflix-2022-rapid-event-notification]] |
| 2023 | 4. Điều chỉnh | Gộp nhiều model recommendation/search thành một model multi-task; cùng model triển khai ở nhiều môi trường theo use case sau một API chung. | [[netflix-2023-gop-model-recommendation]] |
| 2024 | 3. Quy mô lớn | TimeSeries Abstraction: một bảng Cassandra mỗi khoảng thời gian, xoá bằng drop bảng; gần 15 triệu event/giây lúc đỉnh. | [[netflix-2024-timeseries-abstraction]] |
| 2024 | 4. Điều chỉnh | Counter dùng chung: loại rẻ trên cache, loại bền ghi từng event rồi cộng ở nền; 75.000 request/giây. | [[netflix-2024-distributed-counter]] |

## Concept liên quan
- [[api-design-va-graphql]]
- [[api-gateway-va-bff]]
- [[audit-log-va-compliance]]
- [[bao-mat-ha-tang-va-secret]]
- [[batching-va-round-trip]]
- [[cache-va-invalidation]]
- [[cdc-va-lakehouse]]
- [[cdn-va-edge]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[cloud-migration]]
- [[counter-va-aggregation-gan-dung]]
- [[data-placement-va-locality]]
- [[data-quality-va-catalog]]
- [[data-retention-va-xoa-du-lieu]]
- [[dns-va-network]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[failover-va-replica]]
- [[giao-dich-phan-tan]]
- [[hot-partition-va-thundering-herd]]
- [[job-queue-va-workflow]]
- [[key-value-store]]
- [[kiem-thu-do-tin-cay]]
- [[load-shedding-va-backpressure]]
- [[load-test-va-capacity]]
- [[migration-khong-downtime]]
- [[mo-hinh-to-chuc-sre]]
- [[monolith-va-microservices]]
- [[nen-tang-ml]]
- [[nen-tang-noi-bo-cho-service]]
- [[notification-platform]]
- [[object-storage-va-file-system]]
- [[observability-va-monitoring]]
- [[olap-va-query-engine]]
- [[pipeline-du-lieu-va-analytics]]
- [[realtime-va-fan-out]]
- [[sharding-va-tach-database]]
- [[stream-processing]]
- [[su-co-va-postmortem]]
- [[tach-compute-va-storage]]
- [[time-series-storage]]
- [[timeout-va-tail-latency]]
- [[tracing-phan-tan]]
- [[tu-dong-hoa-van-hanh]]
- [[xac-thuc-va-phan-quyen]]
- [[xu-ly-su-co-va-on-call]]
