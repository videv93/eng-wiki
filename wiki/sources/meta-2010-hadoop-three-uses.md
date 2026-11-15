---
type: "source"
company: "Meta"
year: 2010
year_note: "Ngày đăng 2010-12-10 (trong URL), lúc open source hai nhánh Hadoop 0.20 chạy production. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 69, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2010/12/10/core-infra/looking-at-the-code-behind-our-three-uses-of-apache-hadoop/"
tags: "Hadoop, HDFS, AvatarNode, HDFS-RAID, XOR parity, Append, sync, HBase, Scribe, Data warehouse"
concepts: ["pipeline-du-lieu-va-analytics", "failover-va-replica"]
fulltext: true
---
# Looking at the code behind our three uses of Apache Hadoop (2010)

**[[meta]] · 2010 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2010/12/10/core-infra/looking-at-the-code-behind-our-three-uses-of-apache-hadoop/)

> Theo Facebook, cuối 2010. Chi tiết: [[meta-2012-hdfs-avatarnode]], [[meta-2014-hdfs-raid]].

## Bối cảnh
- Facebook open source các nhánh Hadoop 0.20 chạy production, cho ba loại hệ thống:
  - **Warehouse** (batch): cluster lớn nhất khoảng 3.000 máy, 30 PB, scan 2 PB/ngày. Nghẽn chính là dung lượng disk, rồi CPU giờ cao điểm.
  - **Realtime** (latency thấp): Messages trên HBase; Scribe stream click log vào Hadoop. Mỗi cluster khoảng trăm node.
  - **Lưu backup MySQL** trung hạn.

## Thay đổi chính
- **NameNode:** sửa lock model để scale tới 30 PB.
- **AvatarNode:** bọc NameNode, một primary một hot standby qua ZooKeeper; đổi vai để deploy không downtime, failover vài giây.
- **HDFS-RAID** (warehouse): parity block thay bớt bản sao, giữ xác suất mất dữ liệu; XOR tiết kiệm khoảng 5 PB raw.
- **Append** (realtime): thêm interface sync xuống storage bền. HBase trước đó có thể mất dữ liệu vì HDFS thiếu API sync.

## Vì sao
- Ba bản sao cho 30 PB rất đắt; HBase cần sync bền để lưu index trên HDFS; NameNode là điểm đơn. Bài không nêu cái giá của HDFS-RAID khi phải dựng lại block. Việc còn dở: một data center giới hạn kích thước cluster (HighTide), scheduler theo tài nguyên, snapshot HDFS.

## Bài học cho SWE
- Khi một hệ thống phục vụ cả batch lẫn realtime, tách nhánh hoặc cluster theo yêu cầu, vì bản vá cho loại này có thể không hợp loại kia.

## Liên quan
- [[pipeline-du-lieu-va-analytics]] · [[failover-va-replica]]
- [[meta-2012-hdfs-avatarnode]] · [[meta-2014-hdfs-raid]] · [[meta-2011-messages-back-end]] · [[meta-2011-migrate-hadoop-30-pb]]
