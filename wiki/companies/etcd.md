---
type: "company"
name: "etcd"
years: "2017–2017"
sources: 1
---
# etcd

## Mạch tiến hoá
Nguồn duy nhất của etcd trong wiki là hướng dẫn thiết kế triển khai trên AWS EC2 (đăng 2017, chuyển từ tài liệu cũ). Điểm chính theo etcd: kho đồng thuận mạnh thêm node là thêm độ bền nhưng ghi chậm đi, nên scale dọc chứ không scale ngang; ASG dùng để giữ số node chứ không để co giãn; tối thiểu 3 thành viên trên 2 AZ; EBS bền hơn nhưng chậm và dao động hơn instance store [[etcd-2017-trien-khai-tren-aws]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2017 | 3. Quy mô lớn | Hướng dẫn chạy etcd trên EC2: scale dọc, ASG để tự chữa lành, 3 thành viên/2 AZ, snapshot lên S3, EBS vs instance store. | [[etcd-2017-trien-khai-tren-aws]] |

## Concept liên quan
- [[do-tin-cay-va-multi-region]]
- [[failover-va-replica]]
- [[tach-compute-va-storage]]
