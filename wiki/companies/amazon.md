---
type: "company"
name: "Amazon"
years: "2014–2021"
sources: 2
---
# Amazon

## Mạch tiến hoá
Nguồn đầu tiên là về deploy: khi chuyển sang service-oriented architecture với các team nhỏ tự chủ, deploy thành nút cổ chai, và Amazon dựng Apollo làm dịch vụ deploy dùng chung cho cả fleet nhiều data center (rolling update, chia đều theo data center, tự dừng khi số máy lỗi vượt ngưỡng). Theo bài của Werner Vogels năm 2014, Apollo chạy 50 triệu lần deploy trong 12 tháng, hơn một lần mỗi giây [[amazon-2014-apollo-deployment]]. Nguồn thứ hai (2021) kể hệ forecast nhu cầu đi từ chuỗi thời gian vá bằng một thành phần cho mỗi ngoại lệ tới một model hợp nhất, mỗi bước chỉ được thay khi bản mới thắng bản đang chạy trên đúng metric quyết định [[amazon-2021-lich-su-forecast]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2008 | 4. Điều chỉnh | Forecast nhu cầu: chuỗi thời gian vá theo ngoại lệ → random forest chung (SQRF) → neural network trên quantile loss → MQ-RNN/CNN → MQTransformer 2020 (bài 2021). | [[amazon-2021-lich-su-forecast]] |
| 2014 | 3. Quy mô lớn | Apollo: dịch vụ deploy chung sau khi chuyển sang SOA; rolling update, ngưỡng tự dừng, 50 triệu deploy/12 tháng (năm Apollo ra đời không nêu). | [[amazon-2014-apollo-deployment]] |

## Concept liên quan
- [[deploy-va-release-an-toan]]
- [[nen-tang-ml]]
- [[nen-tang-noi-bo-cho-service]]
