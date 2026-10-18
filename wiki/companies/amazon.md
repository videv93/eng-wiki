---
type: "company"
name: "Amazon"
years: "2014–2014"
sources: 1
---
# Amazon

## Mạch tiến hoá
Hiện mới có một nguồn, về deploy: khi chuyển sang service-oriented architecture với các team nhỏ tự chủ, deploy thành nút cổ chai, và Amazon dựng Apollo làm dịch vụ deploy dùng chung cho cả fleet nhiều data center (rolling update, chia đều theo data center, tự dừng khi số máy lỗi vượt ngưỡng). Theo bài của Werner Vogels năm 2014, Apollo chạy 50 triệu lần deploy trong 12 tháng, hơn một lần mỗi giây [[amazon-2014-apollo-deployment]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2014 | 3. Quy mô lớn | Apollo: dịch vụ deploy chung sau khi chuyển sang SOA; rolling update, ngưỡng tự dừng, 50 triệu deploy/12 tháng (năm Apollo ra đời không nêu). | [[amazon-2014-apollo-deployment]] |

## Concept liên quan
- [[deploy-va-release-an-toan]]
- [[nen-tang-noi-bo-cho-service]]
