---
type: "company"
name: "Amazon"
years: "2014–2021"
sources: 5
---
# Amazon

## Mạch tiến hoá
Nguồn đầu tiên là về deploy: khi chuyển sang service-oriented architecture với các team nhỏ tự chủ, deploy thành bottleneck, và Amazon dựng Apollo làm dịch vụ deploy dùng chung cho cả fleet nhiều data center (rolling update, chia đều theo data center, tự dừng khi số máy lỗi vượt ngưỡng). Theo bài của Werner Vogels năm 2014, Apollo chạy 50 triệu lần deploy trong 12 tháng, hơn một lần mỗi giây [[amazon-2014-apollo-deployment]]. Nguồn thứ hai (2021) kể hệ forecast nhu cầu đi từ time series vá bằng một thành phần cho mỗi ngoại lệ tới một model hợp nhất, mỗi bước chỉ được thay khi bản mới thắng bản đang chạy trên đúng metric quyết định [[amazon-2021-lich-su-forecast]]. Về fault isolation, bài khoảng năm 2020 kể Route 53 dùng shuffle sharding để mỗi khách có một tổ hợp server riêng [[amazon-2020-shuffle-sharding-route-53]], và EC2 được thiết kế để mất một AZ hay control plane mà không phải tạo gì mới [[amazon-2020-static-stability-az]]. Bài năm 2019 ghi lại cách Amazon chọn timeout từ tỉ lệ lỗi chấp nhận được, và vì sao retry phải có giới hạn [[amazon-2019-timeout-retry-jitter]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2008 | 4. Điều chỉnh | Forecast nhu cầu: time series vá theo ngoại lệ → random forest chung (SQRF) → neural network trên quantile loss → MQ-RNN/CNN → MQTransformer 2020 (bài 2021). | [[amazon-2021-lich-su-forecast]] |
| 2014 | 3. Quy mô lớn | Apollo: dịch vụ deploy chung sau khi chuyển sang SOA; rolling update, ngưỡng tự dừng, 50 triệu deploy/12 tháng (năm Apollo ra đời không nêu). | [[amazon-2014-apollo-deployment]] |
| 2019 | 3. Quy mô lớn | Cách chọn timeout, retry ở một tầng, jitter. | [[amazon-2019-timeout-retry-jitter]] |
| 2020 | 3. Quy mô lớn | Route 53 cho mỗi domain bốn trong 2.048 name server ảo; DDoS vào một domain không lan sang domain khác. | [[amazon-2020-shuffle-sharding-route-53]] |
| 2020 | 3. Quy mô lớn | Static stability: cấp sẵn công suất cho lúc mất một AZ, data plane chạy tiếp khi control plane hỏng. | [[amazon-2020-static-stability-az]] |

## Concept liên quan
- [[cell-based-va-blast-radius]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[hot-partition-va-thundering-herd]]
- [[idempotency-va-dedup]]
- [[load-shedding-va-backpressure]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-ml]]
- [[nen-tang-noi-bo-cho-service]]
- [[timeout-va-tail-latency]]
