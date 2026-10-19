---
type: "company"
name: "CapitalOne"
years: "2017–2021"
sources: 3
---
# CapitalOne

## Mạch tiến hoá
Bài khái niệm (2020) của CapitalOne về active-active shared-nothing ở tầng DB: khác với HA, đòi ứng dụng chịu được xung đột ghi và hỏng dữ liệu âm thầm, nên hợp với cache hay session state hơn là system of record [[capitalone-2020-active-active-shared-nothing]]. Một team khác chuyển từ PostgreSQL sang DynamoDB Global Tables để bỏ hẳn failover database chéo region [[capitalone-2021-dynamodb-resiliency]]. Sớm hơn, năm 2017, họ bắt đầu rời mainframe bằng cách chuyển phần đọc giao dịch (khoảng 80% tải) sang một kho đọc serverless trên DynamoDB theo CQRS [[capitalone-2017-serverless-transactions]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2017 | 4. Điều chỉnh | Rời mainframe từng phần: phần đọc giao dịch (khoảng 80% tải) sang DynamoDB + Lambda theo CQRS; dữ liệu sắp theo khoá gây hot partition, phải xáo trộn trước khi nạp. | [[capitalone-2017-serverless-transactions]] |
| 2019 | 4. Điều chỉnh | Đánh giá Aurora Global, Aurora Multi-Master, DynamoDB để bỏ failover Postgres 10–15 phút. | [[capitalone-2021-dynamodb-resiliency]] |
| 2020 | 3. Quy mô lớn | Khung chọn active-active hay active/passive cho tầng DB theo loại kho; năm mẫu thiết kế. | [[capitalone-2020-active-active-shared-nothing]] |
| 2021 | 4. Điều chỉnh | Chuyển sang DynamoDB Global Tables qua chế độ hai database; failover giảm 99%. | [[capitalone-2021-dynamodb-resiliency]] |

## Concept liên quan
- [[chon-database-theo-workload]]
- [[failover-va-replica]]
- [[hot-partition-va-thundering-herd]]
- [[migration-khong-downtime]]
