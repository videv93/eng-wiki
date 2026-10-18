---
type: "company"
name: "Loveholidays"
years: "2021–2021"
sources: 1
---
# Loveholidays

## Mạch tiến hoá
Nguồn duy nhất của Loveholidays trong wiki (2021): với văn hoá "you build it, you run it", team Platform cấp sẵn rule alert Prometheus chung, còn việc định tuyến tới đúng team dựa vào nhãn `team` gắn trên resource Kubernetes và được kéo vào alert bằng `kube_*_labels` [[loveholidays-2021-alert-routing-theo-team]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2021 | 3. Quy mô lớn | Định tuyến alert theo nhãn team trên resource (kube_*_labels + group_right); hơn 1 triệu time series, 10 TB Prometheus. | [[loveholidays-2021-alert-routing-theo-team]] |

## Concept liên quan
- [[nen-tang-noi-bo-cho-service]]
- [[xu-ly-su-co-va-on-call]]
