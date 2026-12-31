---
type: "source"
company: "Shopify"
year: 2019
year_note: "Dự án bắt đầu đầu 2019, theo nội dung bài."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://shopify.engineering/shopify-manages-petabyte-scale-mysql-backup-restore"
tags: "MySQL, Persistent Disk snapshot, RTO, Kubernetes CronJob"
concepts: ["backup-va-restore", "chi-phi-ha-tang"]
fulltext: true
---
# Backup MySQL bằng snapshot đĩa: RTO từ hơn 6 giờ xuống dưới 30 phút (Shopify, 2019)

**[[shopify]] · 2019 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://shopify.engineering/shopify-manages-petabyte-scale-mysql-backup-restore)

> Số liệu là theo Shopify, 2019.

## Bối cảnh
Shopify backup MySQL cỡ petabyte ở ba region bằng XtraBackup, ghi ra file trên object storage. Restore một shard mất hơn 6 giờ. Backup cũng là cách dựng replica mới, nên restore chậm còn cản việc thêm bớt replica.

## Thay đổi chính
Chuyển sang snapshot của Persistent Disk. Bản đầu chép toàn bộ, các bản sau chỉ chép phần đổi: khoảng 20 phút cho bản đầu của một đĩa nhiều TB, dưới 10 phút cho các bản sau.

1. CronJob trên Kubernetes chạy mỗi 15 phút, chọn replica rồi gọi API snapshot. Job không gắn với máy MySQL nào nên khỏi lo máy đó chết.
2. Một job khác xoá bản thừa: giữ hai bản mới nhất mỗi shard, cộng bản ngày và tuần.
3. Restore là tạo đĩa từ snapshot, gắn vào VM, để InnoDB tự phục hồi như sau khi mất điện.

RTO thường dưới 30 phút, tính cả lúc đuổi kịp replication.

## Kiểm chứng
Snapshot không tự kiểm tra gì. Mỗi ngày Shopify dựng lại hai bản mỗi shard, mỗi region, tổng hơn một petabyte, rồi hỏi: MySQL khởi động được không, replication nối tiếp được không, có trang InnoDB nào hỏng không.

## Cái giá
- Snapshot đắt hơn lưu file; quên xoá là tốn hàng nghìn đô mỗi ngày.
- Snapshot chỉ sống trong một cloud. Bản gửi sang nhà cung cấp khác phải dựng đĩa, nén, mã hoá rồi chép riêng.

## Bài học cho SWE
- Khi backup còn dùng để dựng replica thì tối ưu thời gian restore trước (vì nó quyết định cả RTO lẫn tốc độ scale).
- Khi dùng snapshot của cloud thì tự thêm bước kiểm tra và một bản ở nơi khác (vì snapshot không làm hai việc đó).

## Liên quan
- [[backup-va-restore]] · [[chi-phi-ha-tang]]
- [[uber-2024-myrocks-differential-backup]] (giữ XtraBackup, bỏ phần trùng)
