---
type: "company"
name: "Reddit"
years: "2020–2020"
sources: 1
---
# Reddit

## Mạch tiến hoá
Reddit chuyển service từ EC2 Auto Scaling Group (nhiều bản app mỗi VM + sidecar, Terraform/Puppet) sang Kubernetes, giữ nguyên các trừu tượng dev đã quen; mảng Ads tụt lại và chuyển sau, từng phụ thuộc một [[reddit-2020-chuyen-sang-kubernetes]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020 | 3. Quy mô lớn | Chuyển sang Kubernetes: namespace theo service, sidecar trong pod, Starlark sinh manifest; chuyển Campaign Management. | [[reddit-2020-chuyen-sang-kubernetes]] |

## Concept liên quan
- [[migration-khong-downtime]]
- [[nen-tang-noi-bo-cho-service]]
