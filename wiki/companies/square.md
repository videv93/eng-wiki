---
type: "company"
name: "Square"
years: "2018–2018"
sources: 1
---
# Square

## Mạch tiến hoá
Công ty thanh toán; nguồn duy nhất trong wiki là bài 11/2018 về Cash App. Cash App bắt đầu từ một thử nghiệm Hack Week trên một MySQL; cuối 2016 đã dùng hết cache, chuyển dữ liệu cũ, replica đọc và phần cứng đắt, nên shard bằng Vitess. Vì giữ tiền của khách, họ không chấp nhận transaction xuyên shard trong đường xử lý tiền và đổi domain model quanh entity group (khách hàng); split đầu tiên khoảng 11/2017 là vertical split dưới một giây downtime [[square-2018-sharding-cash]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2016 | 2. Tăng trưởng | Một MySQL hết cách scale (cache, chuyển dữ liệu lịch sử, replica, phần cứng); chọn Vitess thay vì tự làm. | [[square-2018-sharding-cash]] |
| 2017 | 2. Tăng trưởng | Shard split đầu tiên: vertical split bằng replay binlog + `MigrateServedFrom`, dưới 1 giây downtime; entity group theo khách hàng, không transaction xuyên shard cho tiền. | [[square-2018-sharding-cash]] |

## Concept liên quan
- [[giao-dich-phan-tan]]
- [[migration-khong-downtime]]
- [[sharding-va-tach-database]]
