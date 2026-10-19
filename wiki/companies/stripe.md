---
type: "company"
name: "Stripe"
years: "2019–2026"
sources: 8
---
# Stripe

## Mạch tiến hoá
Khoảng 2.000 shard MongoDB với hơn 40 kiểu bố trí; năm 2026 Stripe thay tự sửa dạng plugin bằng tìm đường (BFS rồi Dijkstra) trên state machine của shard, mô phỏng bằng chính code Temporal, giảm 30% số lần gọi người trực [[stripe-2026-tu-sua-fleet-database]]. Năm 2019, họ kể kỹ thuật canonical log line: mỗi request phát một dòng log gom mọi thông tin chính, dùng cho cả điều tra sự cố, analytics và dashboard của khách [[stripe-2019-canonical-log-lines]]. Năm 2025, analytics của Stripe Billing chuyển từ batch tính lại toàn lịch sử sang stream có state, kèm quy trình đổi định nghĩa metric mà vẫn nhất quán [[stripe-2025-realtime-analytics-billing]]. Năm 2026, CI của monorepo Ruby 50 triệu dòng chỉ chạy test từng mở file bị đổi, khoảng 5% bộ test mỗi build [[stripe-2026-selective-test-execution]], và credit trả phí được dựng như một biến thể tài khoản chỉ là logic trên nền tảng dịch chuyển tiền có sẵn [[stripe-2026-stripe-credits]]. Năm 2022, Dashboard chuyển từ Flow sang TypeScript bằng một PR duy nhất được chuẩn bị cả năm [[stripe-2022-migrate-typescript]]. Cũng năm 2026, Stripe mô tả cách kiểm service quyết định tiền bằng replay traffic lịch sử trên Spark: chạy bản cũ và bản mới trên cùng đầu vào, so kết quả [[stripe-2026-test-microservice-bang-spark-phan-1]], với điều kiện tách lõi quyết định khỏi điều phối và biến phụ thuộc thành dữ liệu [[stripe-2026-test-microservice-bang-spark-phan-2]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 3. Quy mô lớn | Canonical log line: một dòng mỗi request mỗi service; schema protobuf, Kafka → S3 → Redshift/Presto, nuôi Developer Dashboard. | [[stripe-2019-canonical-log-lines]] |
| 2022 | 3. Quy mô lớn | Flow → TypeScript cho Dashboard: một PR hơn 3,7 triệu dòng, codemod + ts-expect-error, khoá monorepo ngày Chủ nhật. | [[stripe-2022-migrate-typescript]] |
| 2025 | 3. Quy mô lớn | Analytics Billing: batch trễ 24 giờ → Flink state tăng dần + Pinot engine đa tầng; dưới 15 phút, query dưới 300 ms. | [[stripe-2025-realtime-analytics-billing]] |
| 2026 | 4. Điều chỉnh | Auto-remediation fleet MongoDB: đồ thị trạng thái + bất biến an toàn, BFS → Dijkstra, sửa một phần. | [[stripe-2026-tu-sua-fleet-database]] |
| 2026 | 3. Quy mô lớn | Selective Test Execution: ghi file mỗi test đã mở (LD_PRELOAD), index roaring bitmap; chạy trung bình 5% bộ test của monorepo Ruby 50 triệu dòng. | [[stripe-2026-selective-test-execution]] |
| 2026 | 3. Quy mô lớn | Stripe Fee Credits: financial account chỉ là logic trên nền tảng Money Movement sẵn có, OMT ba pha, chặn rò sang tiền thật ở nền tảng. | [[stripe-2026-stripe-credits]] |
| 2026 | 3. Quy mô lớn | Replay traffic lịch sử bằng Spark để kiểm service ước tính phí mạng thẻ: regression, what-if luật mới, golden dataset trên PR. | [[stripe-2026-test-microservice-bang-spark-phan-1]] |
| 2026 | 3. Quy mô lớn | Harness replay: phụ thuộc thành dataset, lõi quyết định thành thư viện dùng chung, diff giải thích được; dựng lúc migrate. | [[stripe-2026-test-microservice-bang-spark-phan-2]] |

## Concept liên quan
- [[ci-va-build-quy-mo-lon]]
- [[doi-ngon-ngu-va-runtime]]
- [[failover-va-replica]]
- [[giao-dich-phan-tan]]
- [[kiem-thu-do-tin-cay]]
- [[migration-khong-downtime]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[pipeline-du-lieu-va-analytics]]
- [[quan-ly-fleet-va-migrate-code]]
- [[tracing-phan-tan]]
- [[tu-dong-hoa-van-hanh]]
