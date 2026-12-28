---
type: "source"
company: "Airbnb"
year: 2025
year_note: "`article:published_time` 2025-08-11."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://airbnb.tech/infrastructure/achieving-high-availability-with-distributed-database-on-kubernetes-at-airbnb/"
tags: "Kubernetes, Distributed SQL, EBS, Availability zone, Operator, Stale read"
concepts: ["failover-va-replica", "do-tin-cay-va-multi-region"]
fulltext: true
---
# Một database trải trên ba cluster Kubernetes, mỗi zone một cluster (Airbnb, 2025)

**[[airbnb]] · 2025 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://airbnb.tech/infrastructure/achieving-high-availability-with-distributed-database-on-kubernetes-at-airbnb/)

> Số liệu là theo Airbnb, 2025. Bài không nêu tên database.

## Bối cảnh
Kubernetes không biết dữ liệu nằm ở node nào. Thay node mà không để ý điều đó thì database có thể mất quorum. Airbnb chạy một database SQL phân tán trên đó, cluster lớn nhất **3 triệu QPS, 150 storage node, hơn 300 TB**.

## Thay node lần lượt
1. Database tự muốn thay (đổi cấu hình, nâng version): operator kiểm mọi node đang khoẻ rồi mới xoá pod.
2. Hạ tầng muốn thay: một admission hook **từ chối** lệnh evict và gắn annotation lên pod. Operator đọc annotation và xếp vào cùng một hàng với nhóm trên.
3. Node hỏng bất ngờ: không xếp lịch được, nhưng hai nhóm kia bị chặn tới khi thay xong.

Volume EBS gắn lại được vào máy mới, nên node mới chỉ cần bắt kịp phần còn thiếu.

## Vì sao ba cluster
AWS triển khai thay đổi theo từng zone. Mỗi zone một cluster Kubernetes thì lỗi của AWS, Kubernetes hay bản deploy database đều dừng ở một zone. Ở staging, một cấu hình sai từng xoá đột ngột mọi VM một loại trong một cluster; hai phần ba node của query layer vẫn chạy. Họ cấp dư máy để chịu được mất cả một zone.

## Khi EBS chậm
p99 của EBS có lúc lên tới 1 giây. Query đặt timeout đọc rồi retry ở replica khác. Muốn vậy phải cho đọc từ replica, ưu tiên replica gần nhất; cách này bớt cả phí chéo zone. Chấp nhận được dữ liệu cũ thì đọc stale, khỏi hỏi leader.

## Cái giá
Thiết kế phức tạp hơn và phải cấp dư công suất. Availability đạt 99,95%.

## Bài học cho SWE
- Khi chạy database trên Kubernetes thì gom mọi lý do thay node về một nơi xếp lượt (vì hai quy trình đều an toàn vẫn có thể cùng rút node một lúc).

## Liên quan
- [[failover-va-replica]] · [[do-tin-cay-va-multi-region]]
- [[flyio-2022-fly-postgres]] (hướng khác: HA cho Postgres một primary)
