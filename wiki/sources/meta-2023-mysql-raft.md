---
type: "source"
company: "Meta"
year: 2023
year_note: "Ngày đăng 2023-05-16 (trong URL); đang thay dần semisync trên phần lớn fleet. Bài ngoài sheet."
stage: "4. Điều chỉnh"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2023/05/16/data-infrastructure/mysql-raft-meta/"
tags: "MySQL Raft, Semisync replication, kuduraft, FlexiRaft, Logtailer, Promotion, Failover, Quorum Fixer, Single region dynamic"
concepts: ["failover-va-replica", "tu-dong-hoa-van-hanh", "consensus-va-consistency"]
fulltext: true
---
# Building and deploying MySQL Raft at Meta (2023)

**[[meta]] · 2023 · 4. Điều chỉnh · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2023/05/16/data-infrastructure/mysql-raft-meta/)

> Số liệu và nhận định ghi "theo Meta".

## Bối cảnh
- MySQL của Meta là kho đã chia shard rất mạnh (hàng triệu shard, petabyte, hàng nghìn máy trên nhiều region). Replication cũ là **semisync**, chỉ lo data path: primary replicate synchronous tới hai logtailer (replica chỉ chứa log, ngoài failure domain của primary nhưng cùng region) để commit có latency rất thấp.
- Control plane (promotion, failover, đổi thành viên) do các daemon Python làm bằng lock, các bước điều phối, fencing và service discovery. Theo Meta, hệ này phân tán, khó làm nguyên tử, và càng nhiều corner case càng phức tạp.

## Thay đổi chính
- **Đưa control plane vào cùng replicated log với data plane** bằng Raft, nên source of truth về leadership và membership nằm trong mysqld. Theo Meta, đây là đóng góp lớn nhất.
- **Phần mềm:** thư viện Raft **kuduraft** (fork Apache Kudu) cộng plugin MyRaft; thêm **FlexiRaft** (hai quorum giao nhau: data quorum và leader-election quorum), proxying để tiết kiệm bandwidth, nén payload, trừu tượng hoá log, ban primary tạm thời. Binary log được dùng luôn làm replicated log (replica ghi vào binlog thay vì relay log), nên leader mới có thể gửi lịch sử cho thành viên chậm.
- **Topology:** một ring gồm nhiều MySQL ở nhiều region (RTT 10–100 ms); ba region có thể làm primary, mỗi region đó có thêm hai logtailer; các replica còn lại chỉ đọc. Chế độ **single region dynamic** giữ commit trong region: quorum ghi là 2/3 trong vùng của leader, nên latency commit vẫn thấp. Cùng mô hình hai pha giữa engine (InnoDB, MyRocks) và binlog giúp phục hồi crash ở từng điểm.
- **Kết quả (theo Meta):** write latency tương đương semisync; graceful promotion thường khoảng **300 ms**; failover khoảng **2 giây** (heartbeat 500 ms, bầu cử sau ba lần trượt), so với 20–40 giây của semisync, tức giảm downtime khoảng 10 lần.
- **Bài học triển khai:** Raft cho tính đúng đắn nhưng không tự cho availability, vì quorum chỉ 2/3 trong vùng nên hai node hỏng là vỡ quorum; phải chạy đổi thành viên nhanh. Họ bổ sung mock election khi chuyển leader có chủ đích (tránh leader kẹt), chặn RPC từ "zombie member" của ring khác, và công cụ thủ công **Quorum Fixer** (tìm log dài nhất, ép quorum để bầu node đó) cố ý không chạy tự động để còn tìm gốc từng ca mất quorum. Kiểm thử bằng shadow, hàng nghìn failover/election giả lập trước mỗi lần release, kiểm tra consistency hàng đêm; tool enable-raft chuyển từ semisync sang Raft với downtime ngắn.

## Vì sao
- Đưa an toàn vào server (có chứng minh) và để automation chỉ lo khởi tạo và giám sát, thay vì vá mãi một hệ điều phối rải rác.

## Bài học cho SWE
- Khi automation ngoài hệ thống phải giữ an toàn cho data, thử chuyển quyết định đó vào protocol đồng thuận trong chính hệ thống.
- Quorum nhỏ trong vùng đổi lấy latency, nhưng chi phí là availability: cần đổi thành viên nhanh và công cụ cứu quorum có kiểm soát.

## Liên quan
- [[consensus-va-consistency]]
- [[failover-va-replica]] · [[tu-dong-hoa-van-hanh]]
- [[meta-2014-mysql-gtid]] · [[meta-2021-mysql-8]] · [[meta-2017-innodb-sang-myrocks]] · [[meta-2019-delos]]
