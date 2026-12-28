---
type: "company"
name: "Reddit"
years: "2017–2024"
sources: 4
---
# Reddit

## Mạch tiến hoá
Reddit chuyển service từ EC2 Auto Scaling Group (nhiều bản app mỗi VM + sidecar, Terraform/Puppet) sang Kubernetes, giữ nguyên các trừu tượng dev đã quen; mảng Ads tụt lại và chuyển sau, từng phụ thuộc một [[reddit-2020-chuyen-sang-kubernetes]]. Năm 2024, với hơn 22.000 test trên iOS, họ thay retry bằng một dịch vụ tự nhận diện và cách ly test flaky [[reddit-2024-flaky-tests]]. Năm 2021, inference ML được tách khỏi một service Python dùng chung thành service riêng trên Kubernetes, mỗi model một pool để lỗi, tài nguyên và dependency không còn chung [[reddit-2021-ml-model-serving]]. Năm 2017, Reddit đếm lượt xem từng bài bằng HyperLogLog, chấp nhận lệch vài phần trăm [[reddit-2017-view-counting]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2017 | 3. Quy mô lớn | Đếm lượt xem gần realtime bằng HyperLogLog trong Redis, lưu xuống Cassandra. | [[reddit-2017-view-counting]] |
| 2020 | 3. Quy mô lớn | Chuyển sang Kubernetes: namespace theo service, sidecar trong pod, Starlark sinh manifest; chuyển Campaign Management. | [[reddit-2020-chuyen-sang-kubernetes]] |
| 2021 | 4. Điều chỉnh | Inference ML tách khỏi service Python Minsky thành Gazette Inference Service (Go, Kubernetes), mỗi model một pool riêng, deploy bằng file cấu hình. | [[reddit-2021-ml-model-serving]] |
| 2024 | 3. Quy mô lớn | Flaky Test Quarantine Service cho iOS: ghi từng lần chạy test, tự cách ly qua Bazel và giao ticket; chạy flaky giảm 65,7%. | [[reddit-2024-flaky-tests]] |

## Concept liên quan
- [[ci-va-build-quy-mo-lon]]
- [[counter-va-aggregation-gan-dung]]
- [[migration-khong-downtime]]
- [[monolith-va-microservices]]
- [[nen-tang-ml]]
- [[nen-tang-noi-bo-cho-service]]
- [[stream-processing]]
