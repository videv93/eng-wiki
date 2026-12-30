---
type: "company"
name: "Achievers"
years: "2022–2023"
sources: 4
---
# Achievers

## Mạch tiến hoá
Để mở rộng sang nhiều region với data residency và có failover giữa các cluster GKE, Achievers chuyển từ Kong sang Istio làm cả gateway lẫn service mesh (migration xong cuối 2020) và gặp một loạt vấn đề do sidecar [[achievers-2022-service-mesh-phan-1]]. Phần 2 của series (2022) kể bước tiếp theo khi engineer bắt đầu tự sở hữu service: SRE sinh sẵn dashboard và alert mặc định từ metric Istio, đặt SLO cùng product owner và dùng cùng metric cho canary tự rollback [[achievers-2022-observability-phan-2]]. Năm 2023, đội SRE dựng framework load test bằng k6 với ngưỡng suy ra từ SLO [[achievers-2023-load-test-kubernetes-phan-1]], và nhờ nó gỡ một loạt bottleneck nằm ở cấu hình nền tảng (cân tải gRPC, NAT, dải IP pod) để throughput tăng gấp 4, đủ cho một region gánh failover [[achievers-2023-load-test-kubernetes-phan-2]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 2. Tăng trưởng | Bắt đầu dùng Kubernetes với Kong làm API gateway. | [[achievers-2022-service-mesh-phan-1]] |
| 2020 | 3. Quy mô lớn | Istio multi-cluster thay Kong: locality failover, mTLS; sửa thứ tự sidecar, ngưỡng HPA, 503 do SIGTERM. | [[achievers-2022-service-mesh-phan-1]] |
| 2022 | 3. Quy mô lớn | Observability cho developer: dashboard và alert mặc định theo golden signals, chỉ gửi metric chọn lọc lên New Relic, SLO với product owner, canary tự rollback. | [[achievers-2022-observability-phan-2]] |
| 2023 | 3. Quy mô lớn | Framework load test k6 trên cluster Kubernetes riêng, ngưỡng theo SLO (phần 1, 6/2023). | [[achievers-2023-load-test-kubernetes-phan-1]] |
| 2023 | 3. Quy mô lớn | Gỡ bottleneck: Istio LEAST_REQUEST cho gRPC, Cloud NAT của bộ sinh tải, lock trong connector DB, dải IP pod; throughput ×4 (phần 2, 11/2023). | [[achievers-2023-load-test-kubernetes-phan-2]] |

## Concept liên quan
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[load-test-va-capacity]]
- [[mo-hinh-to-chuc-sre]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[service-mesh-va-load-balancing]]
