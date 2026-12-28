---
type: "company"
name: "Atlassian"
years: "2019–2026"
sources: 8
---
# Atlassian

## Mạch tiến hoá
Atlassian lên AWS năm 2016. Tenant Context Service (ánh xạ tenant → vị trí, gọi nhiều lần trong mỗi request) được tối ưu qua bốn bài học "không có phép màu": DynamoDB, load balancer, cache, client [[atlassian-2019-multi-region-latency-thap]]. Cùng năm 2019, nền tảng nội bộ (event bus StreamHub, pub/sub frontend FPS, ID chuẩn ARI/AVI) cho phép Jira chuyển từ polling mỗi phút sang push realtime chỉ với một service mỏng [[atlassian-2019-jira-event-driven]]. Năm 2026, StreamHub từ khoảng 22 tỷ lên 150 tỷ event/ngày, chuyển từ Kinesis (giá theo shard) sang Kafka trên MSK với Tiered Storage, rồi gia cố sau nhiều incident của dịch vụ managed: headroom theo hottest broker, quota, runbook failover không phụ thuộc control plane [[atlassian-2026-streamhub-kinesis-sang-kafka]]. Cùng năm, events rail giao webhook tới app Forge (hơn 10 tỷ event/tháng, tăng khoảng 18%/tháng) tách matching khỏi delivery bằng queue và dựng công bằng giữa tenant theo nhiều lớp [[atlassian-2026-events-rail-webhook]]. Phía search, hơn 300 cluster OpenSearch (1,7 PB) được đổi shard và mapping online bằng plugin AOSC tự viết, chặn ghi chỉ vài giây [[atlassian-2026-opensearch-aosc]]. Năm 2020 team Kubernetes dựng và phá một cluster thật trên mỗi commit để test hạ tầng, bắt được lỗi đã lọt review [[atlassian-2020-test-infrastructure-as-code]]. Về multi-region, năm 2021 Atlassian cho khách chọn nơi đặt dữ liệu và dời tenant theo cách copy hết rồi mới xoá [[atlassian-2021-data-residency]]. Năm 2020, họ kể cách dời Identity Platform lên AWS, code trước và dữ liệu sau [[atlassian-2020-identity-len-aws]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2016 | 3. Quy mô lớn | "All in" trên AWS; viết lại nhiều service cho stateless. | [[atlassian-2019-multi-region-latency-thap]] |
| 2019 | 3. Quy mô lớn | TCS: CQRS + DynamoDB, cache trên node + SNS, Caffeine, sidecar client gọi song song nhiều region; p99 ~0,7ms. | [[atlassian-2019-multi-region-latency-thap]] |
| 2019 | 3. Quy mô lớn | Jira realtime: JiRT đọc StreamHub, đẩy qua FPS; event chỉ mang ID, client tự refetch có kiểm quyền. | [[atlassian-2019-jira-event-driven]] |
| 2020 | 3. Quy mô lớn | Test infrastructure as code cho hơn 22 cluster Kubernetes: dựng cluster thật mỗi commit, phá bỏ bằng aws-nuke. | [[atlassian-2020-test-infrastructure-as-code]] |
| 2020 | 3. Quy mô lớn | Identity Platform rời data center: business logic đi trước, dữ liệu là pha riêng. | [[atlassian-2020-identity-len-aws]] |
| 2021 | 3. Quy mô lớn | Data residency: mỗi tenant có realm, dời giữa region bằng thêm trước, xoá sau. | [[atlassian-2021-data-residency]] |
| 2026 | 3. Quy mô lớn | StreamHub từ Kinesis sang Kafka (MSK) với Tiered Storage; 150 tỷ event/ngày; quota, quarantine, failover cluster, companion region. | [[atlassian-2026-streamhub-kinesis-sang-kafka]] |
| 2026 | 3. Quy mô lớn | Events rail giao webhook: hơn 10 tỷ event/tháng, matching và delivery tách bằng queue, công bằng bốn lớp. | [[atlassian-2026-events-rail-webhook]] |
| 2026 | 3. Quy mô lớn | AOSC: resharding và đổi mapping OpenSearch online (backfill + changes snapshot + alias), hơn 300 cluster, 1,7 PB. | [[atlassian-2026-opensearch-aosc]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[ci-va-build-quy-mo-lon]]
- [[cloud-migration]]
- [[data-placement-va-locality]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[ha-tang-tim-kiem]]
- [[hot-partition-va-thundering-herd]]
- [[kiem-thu-do-tin-cay]]
- [[load-shedding-va-backpressure]]
- [[migration-khong-downtime]]
- [[monolith-va-microservices]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-noi-bo-cho-service]]
- [[realtime-va-fan-out]]
- [[sharding-va-tach-database]]
- [[webhook-va-event-delivery]]
