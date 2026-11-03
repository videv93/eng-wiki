---
type: "source"
company: "Meta"
year: 2012
year_note: "Ngày đăng 2012-06-13 (trong URL); Avatarnode bắt đầu làm khoảng hai năm trước đó. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 63)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2012/06/13/core-infra/under-the-hood-hadoop-distributed-filesystem-reliability-with-namenode-and-avatarnode/"
tags: "HDFS, Namenode, Avatarnode, Single point of failure, Hot standby, ZooKeeper, Manual failover, Data Warehouse"
concepts: ["failover-va-replica", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Under the Hood: HDFS reliability with Namenode and Avatarnode (2012)

**[[meta]] · 2012 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2012/06/13/core-infra/under-the-hood-hadoop-distributed-filesystem-reliability-with-namenode-and-avatarnode/)

> Số liệu là "theo Facebook", năm 2012. Warehouse chạy trên HDFS này: [[meta-2011-migrate-hadoop-30-pb]].

## Bối cảnh
- Cluster HDFS lớn nhất của Facebook có hơn 100 PB. Mọi thao tác metadata đi qua một Namenode; Datanode replicate block nên mất một Datanode không sao, nhưng Namenode down thì HDFS down.
- Facebook thống kê incident của Data Warehouse: HDFS gây 41%, nhưng một Namenode HA chỉ tránh được khoảng 10% downtime ngoài kế hoạch. Lợi ích chính là bảo trì: Facebook ước tính HA bỏ được 50% downtime có kế hoạch.

## Thay đổi chính
- **Bọc code Namenode sẵn có bằng ZooKeeper thay vì viết lại:** Avatarnode có hai node, Primary và Standby, đổi vai cho nhau được; failover và failback là hot nhưng làm tay.
1. ZooKeeper giữ hostname của Primary hiện tại.
2. Datanode (đã sửa) gửi block report cho cả Primary và Standby, nên Standby luôn có bản đồ block mới.
3. HDFS client (đã sửa) hỏi ZooKeeper trước mỗi transaction, và hỏi lại khi transaction lỗi giữa chừng, nên một lần ghi vẫn xong dù failover xảy ra giữa lúc ghi.
- Avatarnode chạy production trên các cluster warehouse lớn nhất, open source trong hadoop-20.

## Vì sao
- Standby nhận block report trực tiếp từ Datanode nên không phải dựng lại bản đồ block khi lên làm Primary. Client và Datanode không cần biết trước node nào là Primary, vì cả hai tra ZooKeeper.
- Bài không nêu thời gian failover, và failover vẫn làm tay; tự động hoá mới chỉ là hướng làm tiếp.

## Bài học cho SWE
- Khi phần lớn downtime đến từ bảo trì có kế hoạch thì đo riêng phần đó trước khi làm HA, vì đó có thể là lợi ích chính (ở đây 50% so với 10%).

## Liên quan
- [[failover-va-replica]] · [[pipeline-du-lieu-va-analytics]]
- [[meta-2009-hive]] · [[meta-2014-hydrabase]]
