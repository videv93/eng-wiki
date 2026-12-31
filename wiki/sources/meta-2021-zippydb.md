---
type: "source"
company: "Meta"
year: 2021
year_note: "Ngày đăng 2021-08-06 (trong URL); ZippyDB triển khai lần đầu năm 2013. Bài ngoài sheet."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2021/08/06/core-infra/zippydb/"
tags: "ZippyDB, RocksDB, Data Shuttle, Multi-Paxos, Shard Manager, μshard, Akkio, Tunable consistency, Optimistic concurrency, Conditional write"
concepts: ["chon-database-theo-workload", "sharding-va-tach-database", "multi-tenancy-va-co-lap-tenant", "key-value-store"]
fulltext: true
---
# How we built a general purpose key-value store for Facebook with ZippyDB (2021)

**[[meta]] · 2021 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2021/08/06/core-infra/zippydb/)

> Nhận định ghi "theo Facebook". Cách "đứng trên Shard Manager và ZooKeeper" cũng xuất hiện trong [[meta-2025-tien-hoa-ha-tang]].

## Bối cảnh
- ZippyDB là key-value store **strong consistency, phân tán địa lý** lớn nhất ở Facebook (từ 2013): metadata cho distributed filesystem, đếm sự kiện, dữ liệu sản phẩm. Trước đó nhiều team dùng RocksDB trực tiếp và mỗi team tự giải lại bài toán consistency, fault tolerance, replication, capacity.

## Thay đổi chính
- **Tái dùng tối đa:** viết thư viện replication tên **Data Shuttle**, ghép với RocksDB làm storage, đặt trên Shard Manager (gán shard, cân tải) và dịch vụ cấu hình dựa ZooKeeper.
- **Tier và shard:** một tier trải trên nhiều region; phần lớn use case nằm ở tier "wildcard" đa tenant (dùng phần cứng tốt hơn, ít vận hành), tier riêng chỉ khi cần cô lập. Mỗi shard replicate nhiều region; một nhóm replica ở "global scope" dùng **Multi-Paxos** sync, số còn lại là follower nhận bất đồng bộ để có nhiều bản đọc gần. Có thể gợi ý vùng đặt replica (stickiness).
- **μshard:** use case chia key space thành μshard (micro-shard); shard vật lý 50–100 GB chứa hàng chục nghìn μshard nên reshard trong suốt với client. Hai kiểu ánh xạ: compact (tĩnh, chỉ đổi khi shard quá lớn hay nóng) và Akkio (đặt μshard gần nơi truy cập).
- **Leader theo epoch:** Shard Manager chỉ định leader, leader giữ lease suốt epoch; lỗi thì nâng epoch và gán leader mới. Đây là lựa chọn đơn giản ban đầu; kế hoạch là phát hiện lỗi ngay trong Data Shuttle để bầu lại nhanh hơn.
- **Consistency chỉnh theo từng request:** ghi mặc định phải vào log Paxos của đa số replica; có chế độ fast-acknowledge (độ bền thấp hơn). Đọc có eventual (thực chất là bounded staleness, chặn replica trễ quá ngưỡng), read-your-writes (client giữ sequence number) và strong (đọc ở primary nhờ lease).
- **Transaction:** serializable mặc định trong một shard, dùng optimistic concurrency (client gửi read set, write set và snapshot, primary kiểm xung đột); conditional write là server-side transaction cho các điều kiện đơn giản.

## Vì sao
- Theo bài, lý do chính khiến được dùng rộng là linh hoạt: mỗi use case chọn đánh đổi giữa độ bền, consistency, availability và latency, thay vì một mức cố định.

## Bài học cho SWE
- Dựng store dùng chung từ thành phần có sẵn (engine, shard manager, replication library) thay vì viết mới từ đầu.
- Lớp μshard giữa key và shard vật lý làm reshard không động đến client; để consistency là tuỳ chọn trên từng request.

## Liên quan
- [[key-value-store]]
- [[chon-database-theo-workload]] · [[sharding-va-tach-database]] · [[multi-tenancy-va-co-lap-tenant]]
- [[meta-2020-shard-manager]] · [[meta-2019-delos]] · [[meta-2013-tao]]
