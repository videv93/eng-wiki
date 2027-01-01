---
type: "company"
name: "Loveholidays"
years: "2021–2021"
sources: 4
---
# Loveholidays

## Mạch tiến hoá
Năm 2021: với văn hoá "you build it, you run it", team Platform cấp sẵn rule alert Prometheus chung, còn việc định tuyến tới đúng team dựa vào nhãn `team` gắn trên resource Kubernetes và được kéo vào alert bằng `kube_*_labels` [[loveholidays-2021-alert-routing-theo-team]]. Cũng năm 2021, log CDN được đưa vào Loki cho chẩn đoán thời gian thực thay vì ELK dùng chung, còn BigQuery giữ cho phân tích dài hạn [[loveholidays-2021-log-fastly-loki]]. Cùng năm, developer tự sở hữu hạ tầng Terraform qua Atlantis, còn tuân thủ được kiểm bằng policy as code chạy trên plan thay vì đội hạ tầng duyệt từng PR [[loveholidays-2021-policy-as-code-atlantis]]. Cũng năm 2021, họ bật HTTP/3 ở CDN và đo cả những metric không tốt lên [[loveholidays-2021-http3]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2021 | 3. Quy mô lớn | Định tuyến alert theo nhãn team trên resource (kube_*_labels + group_right); hơn 1 triệu time series, 10 TB Prometheus. | [[loveholidays-2021-alert-routing-theo-team]] |
| 2021 | 2. Tăng trưởng | Log Fastly hơn 30 GB/ngày: BigQuery cho dài hạn, Fluent Bit → Loki cho thời gian thực, dưới 1 USD/ngày. | [[loveholidays-2021-log-fastly-loki]] |
| 2021 | 3. Quy mô lớn | Hạ tầng self-serve: Terraform qua Atlantis, Workload Identity, policy as code (Regula + Conftest) trên plan. | [[loveholidays-2021-policy-as-code-atlantis]] |
| 2021 | 2. Tăng trưởng | Bật HTTP/3 ở Fastly: TTFB bớt 18%, LCP 1–2%. | [[loveholidays-2021-http3]] |

## Concept liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[cdn-va-edge]]
- [[chi-phi-ha-tang]]
- [[kien-truc-frontend]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[transport-protocol]]
- [[xu-ly-su-co-va-on-call]]
