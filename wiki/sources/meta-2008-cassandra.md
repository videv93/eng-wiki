---
type: "source"
company: "Meta"
year: 2008
year_note: "Ngày đăng 2008-08-25 (trong URL); bài nói việc viết Cassandra bắt đầu khoảng một năm trước. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 62)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2008/08/25/core-infra/cassandra-a-structured-storage-system-on-a-p2p-network/"
tags: "Cassandra, Inbox Search, Column family, Consistent hashing, Order-preserving hash, Gossip, Accrual failure detector, Eventual consistency"
concepts: ["chon-database-theo-workload", "sharding-va-tach-database", "key-value-store"]
fulltext: true
---
# Cassandra – A structured storage system on a P2P Network (2008)

**[[meta]] · 2008 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2008/08/25/core-infra/cassandra-a-structured-storage-system-on-a-p2p-network/)

> Số liệu là "theo Facebook", năm 2008.

## Bối cảnh
- Inbox Search cần lưu reverse index cho tin nhắn của user. Với lượng dữ liệu, tốc độ tăng và SLA chặt, theo Facebook storage truyền thống không đáp ứng được; cần hệ scale dần, rẻ, dùng lại được cho bài toán cùng dạng.

## Thay đổi chính
- **Cassandra:** storage phân tán cho dữ liệu có cấu trúc, chạy trên hàng trăm server thường, không có single point of failure. Không có mô hình quan hệ đầy đủ.
- **Data model:** mỗi row có key dạng string; một table gồm vài column family cố định khi khởi động cluster; trong đó có column (tên, giá trị, timestamp do client đặt) hoặc supercolumn (nhóm column), số lượng thay đổi theo từng key.
- **Phân tán:** consistent hashing với hash giữ thứ tự để sau này scan theo range; membership bằng gossip, phát hiện node chết bằng accrual failure detector.
- **Replication:** sao chép giữa các data center; eventual consistency, đọc ở replica gần nhất và sửa dữ liệu lệch ở nền. Thêm node thì node tự nạp dữ liệu.

## Vì sao
- Lỗi phần cứng là chuyện thường ở quy mô hàng trăm node, nên cách giữ state khi có lỗi quyết định độ tin cậy. Năm 2008 cluster Inbox Search có hơn 600 core, hơn 120 TB đĩa, đạt SLA.

## Bài học cho SWE
- Chấp nhận eventual consistency để đọc từ replica gần và scale bằng cách thêm node.
- Chọn hàm hash theo nhu cầu sau này: Facebook chọn hash giữ thứ tự để còn scan theo range.

## Liên quan
- [[key-value-store]]
- [[chon-database-theo-workload]] · [[sharding-va-tach-database]]
- [[meta-2011-messages-back-end]] · [[meta-2014-hydrabase]]
