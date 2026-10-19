---
type: "company"
name: "Reddit"
years: "2020–2024"
sources: 2
---
# Reddit

## Mạch tiến hoá
Reddit chuyển service từ EC2 Auto Scaling Group (nhiều bản app mỗi VM + sidecar, Terraform/Puppet) sang Kubernetes, giữ nguyên các trừu tượng dev đã quen; mảng Ads tụt lại và chuyển sau, từng phụ thuộc một [[reddit-2020-chuyen-sang-kubernetes]]. Năm 2024, với hơn 22.000 test trên iOS, họ thay retry bằng một dịch vụ tự nhận diện và cách ly test flaky [[reddit-2024-flaky-tests]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020 | 3. Quy mô lớn | Chuyển sang Kubernetes: namespace theo service, sidecar trong pod, Starlark sinh manifest; chuyển Campaign Management. | [[reddit-2020-chuyen-sang-kubernetes]] |
| 2024 | 3. Quy mô lớn | Flaky Test Quarantine Service cho iOS: ghi từng lần chạy test, tự cách ly qua Bazel và giao ticket; chạy flaky giảm 65,7%. | [[reddit-2024-flaky-tests]] |

## Concept liên quan
- [[ci-va-build-quy-mo-lon]]
- [[migration-khong-downtime]]
- [[nen-tang-noi-bo-cho-service]]
