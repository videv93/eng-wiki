---
type: "company"
name: "Basecamp"
years: "2019–2023"
sources: 3
---
# Basecamp

## Mạch tiến hoá
Phần mềm quản lý dự án (37signals); hai nguồn đầu trong wiki là báo cáo incident gửi khách. Tháng 3/2019 network incident phía nhà cung cấp cloud làm Basecamp 2 và search của Basecamp 3 offline khoảng 8,5 giờ, vì đường chính, đường dự phòng và đường tạm cùng đi qua nhà cung cấp đó [[basecamp-2019-search-outage]]. Cuối 8/2020, ba incident trong năm ngày ở hai data center on-prem: hai đường network "độc lập" chung một điểm ở nhà mạng, Redis liên DC rơi vào vòng resync, hardware load balancer crash và router không theo kịp failover; họ tính chuyển sang software load balancer [[basecamp-2020-ba-su-co-mot-tuan]]. Đầu 2023, 37signals đưa ba ứng dụng cũ từ EKS về data center của mình, và viết mrsk để deploy [[basecamp-2023-roi-cloud]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 3. Quy mô lớn | Network incident nhà cung cấp cloud: Basecamp 2 và search Basecamp 3 offline khoảng 8,5 giờ; mọi đường dự phòng cùng nhà cung cấp. | [[basecamp-2019-search-outage]] |
| 2020 | 3. Quy mô lớn | Ba incident trong 5 ngày: phụ thuộc ẩn giữa hai nhà mạng, Redis vượt replication buffer, hardware LB crash + router không đồng bộ; kế hoạch thay LB phần cứng bằng phần mềm. | [[basecamp-2020-ba-su-co-mot-tuan]] |
| 2023 | 4. Điều chỉnh | Ba ứng dụng cũ rời Kubernetes trên cloud về máy riêng, deploy bằng mrsk. | [[basecamp-2023-roi-cloud]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[cloud-migration]]
- [[do-tin-cay-va-multi-region]]
- [[failover-va-replica]]
- [[migration-khong-downtime]]
- [[su-co-va-postmortem]]
