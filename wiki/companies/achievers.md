---
type: "company"
name: "Achievers"
years: "2022–2022"
sources: 1
---
# Achievers

## Mạch tiến hoá
Để mở rộng sang nhiều region với data residency và có failover giữa các cụm GKE, Achievers chuyển từ Kong sang Istio làm cả gateway lẫn service mesh (migration xong cuối 2020) và gặp một loạt vấn đề do sidecar [[achievers-2022-service-mesh-phan-1]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 2. Tăng trưởng | Bắt đầu dùng Kubernetes với Kong làm API gateway. | [[achievers-2022-service-mesh-phan-1]] |
| 2020 | 3. Quy mô lớn | Istio multi-cluster thay Kong: locality failover, mTLS; sửa thứ tự sidecar, ngưỡng HPA, 503 do SIGTERM. | [[achievers-2022-service-mesh-phan-1]] |

## Concept liên quan
- [[do-tin-cay-va-multi-region]]
- [[nen-tang-noi-bo-cho-service]]
