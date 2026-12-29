---
type: "source"
company: "Meta"
year: 2014
year_note: "Ngày đăng 2014-06-05 (trong URL). Lúc viết HydraBase đang thử nghiệm, chưa chạy production. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 60)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2014/06/05/core-infra/hydrabase-the-evolution-of-hbase-facebook/"
tags: "HBase, HydraBase, Raft, Quorum, Region server, Witness, Failover, WAL"
concepts: ["failover-va-replica", "do-tin-cay-va-multi-region", "consensus-va-consistency"]
fulltext: true
---
# HydraBase – The evolution of HBase@Facebook (2014)

**[[meta]] · 2014 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2014/06/05/core-infra/hydrabase-the-evolution-of-hbase-facebook/)

> Lúc viết, HydraBase đang được thử, kế hoạch triển khai dần; con số độ sẵn sàng là mục tiêu theo Facebook.

## Bối cảnh
- Messages chạy trên HBase từ 2010 (throughput ghi cao, đọc ngẫu nhiên latency thấp, strong consistency), sau đó HBase lan sang monitoring, search indexing, phân tích stream. Trong HBase mỗi region chỉ do một region server phục vụ; server chết thì phải tách và replay WAL rồi mới chuyển region, nên failover lâu. Chạy primary-secondary với asynchronous replication thì phải failover cả cluster, downtime tính bằng phút và có thể mất dữ liệu.

## Thay đổi chính
- **Mỗi region do một quorum region server phục vụ**, dùng Raft; quorum 2F+1 chịu được F lỗi. Leader nhận đọc và ghi; WAL ghi sync, chỉ cần đa số xong.
- **Active và witness:** thành viên active ghi HDFS, flush và compaction; witness chỉ nhân bản WAL nhưng có thể lên làm leader. Ví dụ ba data center, quorum năm: leader chết thì witness cùng data center lên; mất cả data center thì active ở data center khác lên.
- Tách replication logic khỏi replication vật lý: năm bản logic mà dung lượng chỉ ngang primary-secondary; failover theo từng region và không cần tách log.

## Vì sao
- Theo Facebook, chạy qua nhiều data center có thể nâng HBase từ 99,99% lên 99,999% (dưới năm phút downtime mỗi năm).

## Bài học cho SWE
- Witness giữ log cho quorum mà không tốn một bản dữ liệu đầy đủ.

## Liên quan
- [[consensus-va-consistency]]
- [[failover-va-replica]] · [[do-tin-cay-va-multi-region]]
- [[meta-2011-messages-back-end]] · [[meta-2023-mysql-raft]]
