---
type: "source"
company: "Yelp"
year: 2020
year_note: "Ngày trên trang: 2020-11-09."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://engineeringblog.yelp.com/2020/11/minimizing-read-write-mysql-downtime.html"
tags: "MySQL, Orchestrator, ProxySQL, ZooKeeper, Service discovery"
concepts: ["failover-va-replica", "connection-pooling-va-database-proxy"]
fulltext: true
---
# Đổi primary MySQL trong vài giây mà ứng dụng không phải nối lại (Yelp, 2020)

**[[yelp]] · 2020 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineeringblog.yelp.com/2020/11/minimizing-read-write-mysql-downtime.html)

> Theo Yelp, 2020. Bài nói thay primary mất vài giây, không nêu số đo cụ thể hay tần suất failover.

## Bối cảnh
MySQL của Yelp nhận hàng trăm nghìn query mỗi giây. Mỗi cluster có một primary, là single point of failure. Thay primary vì hỏng hay vì nâng cấp đều phải ngừng ghi, có thể mất nhiều phút.

## Luồng đổi primary
1. Nhiều node **Orchestrator** chạy Raft đồng ý rằng primary đã chết. Với bảo trì, on-call tự gọi bước này.
2. Orchestrator đặt máy cũ thành `read_only`, chọn replica, nối lại các replica khác, rồi mở ghi trên máy mới.
3. Hook gửi HTTP tới hai máy để đổi file ghi vai trò trên đĩa.
4. Daemon service discovery thấy vai trò mới và cập nhật ZooKeeper.
5. Một process trên mỗi **ProxySQL** theo dõi ZooKeeper và đổi đường đi ngay, thay vì đợi script chạy vài phút một lần.

## Vì sao nhanh
Ứng dụng chỉ nối tới ProxySQL. ProxySQL lại có sẵn connection tới primary mới, vì máy đó vốn đang là replica. Không bên nào phải mở connection mới; ứng dụng chỉ thấy lệnh ghi lỗi trong lúc chuyển.

## Chống split-brain
- Script nạp cấu hình thấy **hơn một primary** trong ZooKeeper thì từ chối thay đổi và gọi on-call.
- Script cũng không xoá hàng loạt server khi service discovery có vẻ đang hỏng.
- Orchestrator không được phép promote sang data center khác. Yelp muốn việc đó phải có kế hoạch.

## Replica chỉ nhận traffic khi đã sẵn sàng
Mở port chưa đủ. Máy phải restore xong từ backup, replicate kịp, và đã nạp buffer pool lấy từ một máy khác trong cluster.

## Cái giá
Không tự failover chéo data center nghĩa là mất cả data center thì cần người quyết định. Chuỗi báo tin đi qua nhiều thành phần: hook, file trên đĩa, daemon, ZooKeeper, ProxySQL.

## Bài học cho SWE
- Khi cần đổi backend nhanh thì để proxy giữ sẵn connection tới mọi ứng viên (vì khi chuyển không bên nào phải mở connection lại).
- Khi dữ liệu cấu hình trông vô lý thì giữ cấu hình cũ và gọi người (vì split-brain rất khó sửa).

## Liên quan
- [[failover-va-replica]] · [[connection-pooling-va-database-proxy]]
- [[github-2018-mysql-ha]] (cùng orchestrator, báo primary mới qua Consul và HAProxy)
