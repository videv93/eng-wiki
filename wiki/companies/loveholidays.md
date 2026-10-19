---
type: "company"
name: "Loveholidays"
years: "2021–2021"
sources: 2
---
# Loveholidays

## Mạch tiến hoá
Nguồn duy nhất của Loveholidays trong wiki (2021): với văn hoá "you build it, you run it", team Platform cấp sẵn rule alert Prometheus chung, còn việc định tuyến tới đúng team dựa vào nhãn `team` gắn trên resource Kubernetes và được kéo vào alert bằng `kube_*_labels` [[loveholidays-2021-alert-routing-theo-team]]. Cũng năm 2021, log CDN được đưa vào Loki cho chẩn đoán thời gian thực thay vì ELK dùng chung, còn BigQuery giữ cho phân tích dài hạn [[loveholidays-2021-log-fastly-loki]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2021 | 3. Quy mô lớn | Định tuyến alert theo nhãn team trên resource (kube_*_labels + group_right); hơn 1 triệu time series, 10 TB Prometheus. | [[loveholidays-2021-alert-routing-theo-team]] |
| 2021 | 2. Tăng trưởng | Log Fastly hơn 30 GB/ngày: BigQuery cho dài hạn, Fluent Bit → Loki cho thời gian thực, dưới 1 USD/ngày. | [[loveholidays-2021-log-fastly-loki]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[xu-ly-su-co-va-on-call]]
