---
type: "company"
name: "Achievers"
years: "2022–2022"
sources: 2
---
# Achievers

## Mạch tiến hoá
Để mở rộng sang nhiều region với data residency và có failover giữa các cụm GKE, Achievers chuyển từ Kong sang Istio làm cả gateway lẫn service mesh (migration xong cuối 2020) và gặp một loạt vấn đề do sidecar [[achievers-2022-service-mesh-phan-1]]. Phần 2 của series (2022) kể bước tiếp theo khi engineer bắt đầu tự sở hữu service: SRE sinh sẵn dashboard và alert mặc định từ metric Istio, đặt SLO cùng product owner và dùng cùng metric cho canary tự rollback [[achievers-2022-observability-phan-2]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 2. Tăng trưởng | Bắt đầu dùng Kubernetes với Kong làm API gateway. | [[achievers-2022-service-mesh-phan-1]] |
| 2020 | 3. Quy mô lớn | Istio multi-cluster thay Kong: locality failover, mTLS; sửa thứ tự sidecar, ngưỡng HPA, 503 do SIGTERM. | [[achievers-2022-service-mesh-phan-1]] |
| 2022 | 3. Quy mô lớn | Observability cho developer: dashboard và alert mặc định theo golden signals, chỉ gửi metric chọn lọc lên New Relic, SLO với product owner, canary tự rollback. | [[achievers-2022-observability-phan-2]] |

## Concept liên quan
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[mo-hinh-to-chuc-sre]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
