---
type: "company"
name: "CapitalOne"
years: "2017–2021"
sources: 6
---
# CapitalOne

## Mạch tiến hoá
Bài khái niệm (2020) của CapitalOne về active-active shared-nothing ở DB layer: khác với HA, đòi ứng dụng chịu được xung đột ghi và hỏng dữ liệu âm thầm, nên hợp với cache hay session state hơn là system of record [[capitalone-2020-active-active-shared-nothing]]. Một team khác chuyển từ PostgreSQL sang DynamoDB Global Tables để bỏ hẳn failover database chéo region [[capitalone-2021-dynamodb-resiliency]]. Sớm hơn, năm 2017, họ bắt đầu rời mainframe bằng cách chuyển phần đọc giao dịch (khoảng 80% tải) sang một kho đọc serverless trên DynamoDB theo CQRS [[capitalone-2017-serverless-transactions]]. Một enterprise architect của CapitalOne (2020) tổng kết ba bài học khi đưa chaos engineering vào các team [[capitalone-2020-chaos-engineering-enterprise]]. Cũng năm 2020, một đội DevOps/SRE hỗ trợ sáu team bằng module Terraform có chủ kiến mang sẵn mặc định an toàn [[capitalone-2020-terraform-poka-yoke]]. Trước đó, năm 2017 họ kể việc đưa backend mobile lên AWS theo từng phần trăm traffic [[capitalone-2017-mobile-len-aws]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2017 | 4. Điều chỉnh | Rời mainframe từng phần: phần đọc giao dịch (khoảng 80% tải) sang DynamoDB + Lambda theo CQRS; dữ liệu sắp theo khoá gây hot partition, phải xáo trộn trước khi nạp. | [[capitalone-2017-serverless-transactions]] |
| 2017 | 3. Quy mô lớn | Backend mobile lên AWS theo từng nấc traffic, từ 1% tới 50% rồi thêm region. | [[capitalone-2017-mobile-len-aws]] |
| 2019 | 4. Điều chỉnh | Đánh giá Aurora Global, Aurora Multi-Master, DynamoDB để bỏ failover Postgres 10–15 phút. | [[capitalone-2021-dynamodb-resiliency]] |
| 2020 | 3. Quy mô lớn | Khung chọn active-active hay active/passive cho DB layer theo loại kho; năm mẫu thiết kế. | [[capitalone-2020-active-active-shared-nothing]] |
| 2020 | 3. Quy mô lớn | (Bài quan điểm) Ba bài học chaos engineering: cân với SLO, phủ cả môi trường/bảo mật/người/quy trình, cần baseline observability. | [[capitalone-2020-chaos-engineering-enterprise]] |
| 2020 | 3. Quy mô lớn | Terraform theo Infrastructure-Application pattern cho sáu team, hơn 75 microservice: module có chủ kiến, data source, state locking. | [[capitalone-2020-terraform-poka-yoke]] |
| 2021 | 4. Điều chỉnh | Chuyển sang DynamoDB Global Tables qua chế độ hai database; failover giảm 99%. | [[capitalone-2021-dynamodb-resiliency]] |

## Concept liên quan
- [[chon-database-theo-workload]]
- [[cloud-migration]]
- [[failover-va-replica]]
- [[hot-partition-va-thundering-herd]]
- [[kiem-thu-do-tin-cay]]
- [[migration-khong-downtime]]
- [[nen-tang-noi-bo-cho-service]]
