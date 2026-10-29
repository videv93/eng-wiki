---
type: "source"
company: "Alibaba"
year: 2025
year_note: "Bài không hiện ngày; năm theo sheet, khớp bản Wayback sớm nhất 2025-06-03 và các bài liền kề trong series (2025-04 → 2025-05)."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://www.alibabacloud.com/blog/technical-secrets-of-polardb-high-availability---smooth-switchover_602268"
tags: "PolarDB, Shared storage, Failover, Lease, I/O fence, X-Paxos, RPO, RTO, Multi-zone, GDN"
concepts: ["failover-va-replica", "do-tin-cay-va-multi-region"]
fulltext: true
---
# Technical Secrets of PolarDB: High Availability - Smooth Switchover

**[[alibaba]] · 2025 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://www.alibabacloud.com/blog/technical-secrets-of-polardb-high-availability---smooth-switchover_602268)

> Bài của nhà cung cấp (Alibaba Cloud), phần 4 của series về PolarDB lập kỷ lục TPC-C. Mọi nhận định về hiệu quả là theo Alibaba. Cùng họ sản phẩm với [[alibaba-2026-polardb-x-ha]] (bản phân tán).

## Bối cảnh
- Bài test TPC-C có phần kiểm tra **high availability**: fault injection node, mất network, đo throughput, latency, RTO, RPO.
- Khác MySQL primary/secondary truyền thống (replicate binlog, mỗi bên một bản dữ liệu), PolarDB for MySQL dùng **storage chia sẻ**: primary (RW) và read-only (RO) trong cùng zone đọc chung một bản dữ liệu, nên dự phòng không tốn thêm storage.

## Thay đổi chính
- **VotingDisk:** distributed lock dựa trên **lease** cài bằng thao tác đọc/ghi nguyên tử của storage chia sẻ (PolarStore), không cần ZooKeeper hay Redis, cũng không cần bỏ phiếu đa số kiểu Paxos. Primary gia hạn lease; RO hot standby thử lấy lock định kỳ (trylock) để phát hiện lỗi và lên thay; RO khác chỉ theo dõi topo. **I/O fence** của storage giới hạn quyền ghi theo phạm vi khoá, nên **không thể có hai primary**. Theo Alibaba: phát hiện lỗi chính xác hơn dò qua network (tránh failover nhầm do chậm), xác định trạng thái cluster trong 1–5 giây, **RPO = 0** vì dùng chung storage.
- **Hot standby thật sự:** RO dự phòng giữ sẵn trong bộ nhớ buffer pool, undo, redo, binlog của primary, nên lúc chuyển không phải đọc lại từ storage.
- **Không đứt kết nối:** proxy giữ trạng thái session cho kết nối rảnh; với giao dịch đang chạy, ngữ cảnh giao dịch được sync sang RO, proxy khôi phục ngữ cảnh trên primary mới để **giao dịch chạy tiếp**. Thử với sysbench 32 luồng: chỉ có query chậm hơn 1 giây lúc chuyển, không mất kết nối.
- Bản multi-master (Limitless): mỗi primary có lease riêng; có thể không cần RO, primary còn sống nhận shard của primary hỏng (hiệu năng giảm khi tải cao).
- **Nhiều zone trong một region:** bốn mức từ async chỉ storage (phải dựng compute khi chuyển) đến **ba node (primary, secondary, log) sync mạnh bằng X-Paxos trên redo vật lý**, RTO dưới 15 giây, không mất dữ liệu. **Nhiều region (GDN):** sync bằng redo log thay vì binlog, đọc tại region gần, chuyển region bằng tay; GDN 2.0 cho ghi gần theo database/bảng/partition.

## Bài học cho SWE
- Khi storage đã chia sẻ và có thao tác nguyên tử, **lease + fence trên chính storage** thay được dịch vụ đồng thuận riêng để chọn primary ([[failover-va-replica]]).
- Failover "mượt" gồm ba lớp: phát hiện đúng, bên hot standby sẵn, và proxy layer giữ phiên/giao dịch; thiếu lớp cuối thì ứng dụng vẫn thấy lỗi.
- Mỗi mức DR nhiều zone/region là một điểm khác nhau trên trục chi phí – RPO – RTO ([[do-tin-cay-va-multi-region]]).

## Liên quan
- [[alibaba-2026-polardb-x-ha]] · [[alibaba-2021-multi-active-dr]]
- [[failover-va-replica]] · [[do-tin-cay-va-multi-region]]
