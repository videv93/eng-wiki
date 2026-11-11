---
type: deep-dive
is_premium: true
format: "Bài học xuyên migration + lộ trình đọc"
written: 2026-11-11
stage: "4. Điều chỉnh"
difficulty: "Khó"
concepts: [migration-khong-downtime, failover-va-replica, chon-database-theo-workload, tu-dong-hoa-van-hanh, cache-va-invalidation, quan-ly-fleet-va-migrate-code]
sources: [meta-2008-scaling-out-virginia, meta-2011-mysql-backup-xtrabackup, meta-2011-messages-back-end, meta-2013-tao, meta-2013-flashcache, meta-2013-mysql-pool-scanner, meta-2013-rocksdb, meta-2014-hydrabase, meta-2014-mysql-gtid, meta-2016-myrocks, meta-2017-innodb-sang-myrocks, meta-2018-messenger-storage, meta-2021-mysql-8, meta-2021-zippydb, meta-2023-mysql-raft, uber-2016-postgres-sang-mysql]
---
# Giữ MySQL, thay mọi thứ bên dưới: 15 năm MySQL ở Facebook và Meta (2008–2023)

> **Deep-dive (nội dung trả phí).** Đây là bài tổng hợp của wiki, không phải bản dịch hay tóm tắt một bài nào. Mọi chi tiết về Facebook/Meta lấy từ trang source tương ứng (mỗi trang có link bài gốc); phần chia giai đoạn, năm mẫu lặp lại, bảng đánh đổi, câu hỏi tự kiểm và lộ trình đọc là của wiki. Tên công ty theo thời điểm bài: "Facebook" cho bài trước 28/10/2021, "Meta" từ đó. Số liệu kèm năm và là "theo Facebook" hoặc "theo Meta".

## Vì sao cần một trang riêng

Wiki đã có 12 trang source về MySQL ở Facebook/Meta, rải ở sáu concept: [[migration-khong-downtime]], [[failover-va-replica]], [[chon-database-theo-workload]], [[tu-dong-hoa-van-hanh]], [[cache-va-invalidation]], [[quan-ly-fleet-va-migrate-code]]. Mỗi concept chỉ thấy một lát cắt. Đọc liền theo năm thì thấy một chuyện khác hẳn: **một công ty có thừa tiền và người để viết database riêng lại chọn giữ MySQL suốt 15 năm**, và thay dần storage engine, phần cứng, cách backup, cách failover, thậm chí cả control plane, trong khi ứng dụng gần như không phải đổi.

Trang này không kể lại từng bài. Nó gom các bài theo **cách Facebook đổi một hệ đang chạy mà không dừng nó**, chỉ ra cái giá, và đưa câu hỏi để một đội nhỏ hơn tự áp vào database của mình.

## 1. Dòng thời gian một trang

*Chia giai đoạn là của wiki.* Cột "giữ nguyên" là thứ ứng dụng phía trên vẫn thấy như cũ sau thay đổi.

| Năm | Thay đổi | Giữ nguyên | Trang |
|---|---|---|---|
| 2008 | Region thứ hai (Virginia) chỉ đọc; secondary MySQL nhận replication từ California; xoá cache đi theo replication stream (`MEMCACHE_DIRTY`) | Một nơi nhận ghi, mô hình web/memcache/MySQL | [[meta-2008-scaling-out-virginia]] |
| 2009–2013 | TAO đứng trước MySQL: hàng trăm nghìn shard, mỗi shard một MySQL database (2013) | MySQL là storage bền | [[meta-2013-tao]] |
| 2010–2013 | Flashcache: flash đứng trước disk ở kernel, MySQL không biết | Storage engine InnoDB | [[meta-2013-flashcache]] |
| 2011 | Backup từ mysqldump sang physical backup (XtraBackup), full hằng tuần, incremental hằng ngày | Database và replication | [[meta-2011-mysql-backup-xtrabackup]] |
| 2013 | MySQL Pool Scanner tự copy, replace, promote instance, hàng trăm tới hàng nghìn lần mỗi ngày | Replica set: một primary, nhiều secondary | [[meta-2013-mysql-pool-scanner]] |
| 2014 | Bật GTID trên mọi instance production trong vài tháng, bằng bản MySQL tự sửa; promote trong 30 giây khi có semi-sync | Từng replica set vẫn phục vụ trong lúc chuyển | [[meta-2014-mysql-gtid]] |
| 2016–2017 | MyRocks (RocksDB làm storage engine) thay InnoDB cho UDB; storage UDB giảm khoảng một nửa | SQL, replication, tool quản trị | [[meta-2016-myrocks]], [[meta-2017-innodb-sang-myrocks]] |
| 2018 | Messenger rời HBase (dùng từ 2010) sang MyRocks trên flash; storage giảm 90%, read latency thấp hơn 50 lần | API của storage service Messenger | [[meta-2018-messenger-storage]] |
| 2021 | Lên MySQL 8.0, bỏ qua 5.7; xem xét hơn 2.300 patch, port khoảng 1.500 | Mỗi replica set lùi được từng bước | [[meta-2021-mysql-8]] |
| 2023 | MySQL Raft: control plane vào trong mysqld; failover khoảng 2 giây so với 20–40 giây của semisync | Write latency tương đương semisync | [[meta-2023-mysql-raft]] |

Đối chiếu ở cùng công ty: Messages 2010–2011 chọn HBase ([[meta-2011-messages-back-end]]), HBase có Raft từ 2014 ([[meta-2014-hydrabase]]), và ZippyDB 2021 dựng key-value store riêng trên RocksDB với Multi-Paxos ([[meta-2021-zippydb]]). Tức là Facebook không "chỉ biết MySQL". Họ có làm hệ khác, rồi đến 2018 lại đưa Messenger về MySQL (MyRocks).

## 2. Năm mẫu lặp lại

*Tổng hợp của wiki từ các trang trên.* Không bài nào của Facebook/Meta tự đặt ra năm mẫu này; chúng là cách wiki đọc chuỗi bài.

### 2a. Thay phần bên dưới, giữ interface phía trên

Ba lần thay lớn nhất đều chèn vào chỗ mà ứng dụng không nhìn thấy:

1. **Kernel (2010):** Flashcache là một target device mapper, nên InnoDB vẫn nghĩ nó đang đọc disk. Facebook có xét thêm L2 cache vào InnoDB rồi bỏ ([[meta-2013-flashcache]]).
2. **Storage engine (2016):** RocksDB một mình không có replication và SQL, nên Facebook gắn nó vào MySQL thay vì dùng thẳng ([[meta-2016-myrocks]]).
3. **Replication protocol (2023):** Raft chạy dưới dạng plugin trong mysqld và dùng chính binlog làm replicated log ([[meta-2023-mysql-raft]]).

Lý do giữ MySQL được bài 2016 nói rõ: backup, failover, đổi schema đã tự động hoá sẵn quanh MySQL ([[meta-2016-myrocks]]). Nói cách khác, thứ đắt nhất không phải là engine mà là toàn bộ công cụ vận hành đã xây quanh nó.

### 2b. Replica set là đơn vị migrate, replication logic là cây cầu

GTID 2014, MyRocks 2017 và MySQL 8.0 năm 2021 đi cùng một khuôn. *Gộp bước là của wiki:*

1. Secondary mới (bản sửa, engine mới hay version mới) được thêm vào replica set, nhận dữ liệu qua replication.
2. Secondary mới bắt đầu phục vụ đọc.
3. Secondary mới được phép promote lên primary.
4. Bản cũ ngừng phục vụ đọc rồi bị xoá.

Khuôn này chạy được vì replication của MySQL là logic: InnoDB và MyRocks replicate được cho nhau theo cả hai chiều ([[meta-2017-innodb-sang-myrocks]]), replica có GTID nhận được từ primary chưa có GTID sau khi Facebook sửa MySQL ([[meta-2014-mysql-gtid]]). Mỗi replica set đi độc lập, lùi được từng bước, và cả nhóm được đẩy tiếp bằng một dòng config ([[meta-2021-mysql-8]]). Messenger 2018 dùng cùng ý ở mức tài khoản: mỗi tài khoản có state machine riêng và revert riêng ([[meta-2018-messenger-storage]]).

### 2c. Tin bằng so sánh, không tin bằng benchmark

Trước khi một engine hay version mới nhận traffic thật, Facebook so nó với bản cũ trên dữ liệu thật: checksum toàn index và giữa hai instance tại cùng vị trí GTID, rồi shadow query replay SELECT lên cả hai và so kết quả ([[meta-2016-myrocks]], [[meta-2017-innodb-sang-myrocks]]). MySQL 8.0 dùng shadow testing để bắt collation mặc định mới làm lệch replication, từ khoá mới (`groups`, `rank`), deadlock của `insert … on duplicate key` ([[meta-2021-mysql-8]]). MySQL Raft chạy hàng nghìn failover giả lập trước mỗi release và kiểm consistency hằng đêm ([[meta-2023-mysql-raft]]). GTID thì đếm trước trên production: bộ đếm tìm ra khoảng 20 câu lệnh không tương thích trong hàng nghìn workload ([[meta-2014-mysql-gtid]]).

### 2d. Kế hoạch chính thức không đủ thì sửa phần mềm, và trả nợ sau

Tài liệu GTID bảo tắt cả replica set cùng lúc; Facebook sửa MySQL để không phải làm vậy và báo 12 bug lên upstream ([[meta-2014-mysql-gtid]]). Năm 2008, họ sửa cả grammar của MySQL để câu query mang theo key memcache cần xoá ([[meta-2008-scaling-out-virginia]]). Cái giá đến muộn: tới 2021 nhánh 5.6 có hơn 1.700 patch tuỳ biến, và lên 8.0 mất vài năm port ([[meta-2021-mysql-8]]).

### 2e. Logic điều phối dời dần vào trong database

*Nhận định của wiki.* Đọc theo năm, câu hỏi "ai quyết định cái gì xảy ra tiếp" cứ dời từ ngoài vào trong MySQL:

| Năm | Quyết định | Nằm ở đâu | Trang |
|---|---|---|---|
| 2008 | Khi nào xoá cache ở region phụ | Trong replication stream, secondary tự xoá | [[meta-2008-scaling-out-virginia]] |
| 2013 | Copy, replace, promote instance nào | Controller không state ngoài MySQL, state nằm trong một repository chung | [[meta-2013-mysql-pool-scanner]] |
| 2014 | Replica đã chạy tới đâu | Trong server (GTID auto-positioning), không còn ở operator | [[meta-2014-mysql-gtid]] |
| 2023 | Ai là leader, ai là thành viên | Trong mysqld (Raft), automation chỉ khởi tạo và giám sát | [[meta-2023-mysql-raft]] |

Lý do Meta nêu năm 2023: các daemon Python làm failover bằng lock, fencing và service discovery khó làm nguyên tử, càng nhiều corner case càng phức tạp ([[meta-2023-mysql-raft]]).

## 3. Cái giá và đánh đổi

*Bảng là tổng hợp của wiki; mỗi dòng lấy từ trang được dẫn.*

| Quyết định | Được gì | Trả gì | Trang |
|---|---|---|---|
| Fork và vá MySQL thay vì chờ upstream | Rollout GTID không downtime; tính năng riêng | Hơn 1.700 patch phải port khi lên 8.0 | [[meta-2014-mysql-gtid]], [[meta-2021-mysql-8]] |
| Bỏ qua 5.7 để không làm chậm MyRocks | MyRocks vào UDB sớm | Không nâng tại chỗ được, phải dump/restore; instance lớn mất nhiều ngày; không có deprecation warning | [[meta-2021-mysql-8]] |
| MyRocks thay InnoDB | Storage UDB giảm khoảng một nửa | Thiếu foreign key, online DDL, phát hiện deadlock (2016); không có gap lock nên phải sửa query và chuyển sang row-based binlog | [[meta-2016-myrocks]] |
| Flashcache dưới InnoDB | Hit rate 60% lên 80%, thao tác disk giảm gần một nửa | Mỗi cache miss là một lần ghi flash; capacity planning khó hơn | [[meta-2013-flashcache]] |
| Raft với quorum 2/3 trong region | Commit latency thấp, failover khoảng 2 giây | Hai node hỏng là vỡ quorum; cần đổi thành viên nhanh và công cụ cứu quorum thủ công | [[meta-2023-mysql-raft]] |
| Region phụ chỉ đọc (2008) | Đơn giản, read-your-writes bằng cookie 20 giây | Mọi lần ghi vẫn về một nơi | [[meta-2008-scaling-out-virginia]] |

Một quy luật wiki thấy trong bảng: **cái giá thường xuất hiện ở lần migration sau, không phải lần này**. Patch của 2014 trả ở 2021; bỏ qua 5.7 năm 2016 trả ở 2021. Khi chấm một quyết định database, hỏi thêm "lần nâng version kế tiếp sẽ khó hơn bao nhiêu".

## 4. Câu hỏi tự kiểm cho đội của bạn

*Câu hỏi của wiki, rút từ các trang trên; không phải quy trình của Facebook/Meta.* Phần lớn đội không có 1.700 patch, nhưng có cùng dạng bài toán ở quy mô nhỏ.

1. **Thứ đắt nhất quanh database của bạn là gì?** Nếu là công cụ vận hành (backup, failover, đổi schema) thì đổi engine bên dưới có thể rẻ hơn đổi database ([[meta-2016-myrocks]]).
2. **Có thêm được một replica chạy bản mới vào replica set hiện tại không?** Nếu replication giữa bản cũ và mới không chạy được, bạn không có cách lùi từng bước ([[meta-2017-innodb-sang-myrocks]], [[meta-2021-mysql-8]]).
3. **Có cách so kết quả hai bản trên dữ liệu thật không?** Checksum tại cùng vị trí log và replay query đọc là hai công cụ rẻ nhất ([[meta-2016-myrocks]]).
4. **Bạn đang trễ mấy major version, và mỗi patch riêng đã có lý do "giữ" hay "bỏ" chưa?** ([[meta-2021-mysql-8]])
5. **Fleet có đang dùng chung một replication mode không?** Facebook phải chuẩn hoá row-based replication trước khi đóng được replica set cuối lên 8.0 ([[meta-2021-mysql-8]]).
6. **Failover của bạn mất bao lâu, và quyết định nằm ở script ngoài hay trong database?** Đo con số thật trước khi so với 30 giây (2014) hay 2 giây (2023) ([[meta-2014-mysql-gtid]], [[meta-2023-mysql-raft]]).

Ngoài Meta: Uber năm 2016 nêu chính việc nâng cấp từng replica rồi promote là một lý do chọn MySQL ([[uber-2016-postgres-sang-mysql]]); đọc bài đó như một ý kiến "theo Uber", không phải kết luận chung.

## 5. Lộ trình đọc

Thứ tự gợi ý của wiki. Mỗi bước có một câu hỏi để đọc có chủ đích.

**Chặng 1: MySQL như một phần của hệ lớn hơn (Trung bình)**
1. [[meta-2008-scaling-out-virginia]] (2008, Trung bình): region thứ hai và replication lag. *Hỏi: nếu xoá cache ngay khi ghi ở primary thì cái gì sai?*
2. [[meta-2011-mysql-backup-xtrabackup]] (2011, Trung bình): backup ở quy mô lớn. *Hỏi: vì sao đọc ít page hơn lại chậm hơn?*
3. [[meta-2013-mysql-pool-scanner]] (2013, Trung bình): vận hành hàng nghìn server với một team nhỏ. *Hỏi: decision matrix thay cho đoạn code nào trong hệ của bạn?*
4. [[meta-2013-tao]] (2013, Khó): MySQL chỉ còn là storage bền sau một cache service có API hẹp.

**Chặng 2: thay engine và phần cứng (Khó)**
5. [[meta-2013-flashcache]] (2013, Khó): thay phần cứng mà MySQL không biết. *Hỏi: cache của bạn có set nào gánh phần lớn tải không?*
6. [[meta-2013-rocksdb]] (2013, Khó): engine sẽ thay InnoDB.
7. [[meta-2016-myrocks]] rồi [[meta-2017-innodb-sang-myrocks]] (2016–2017, Khó): đọc liền hai bài, bài đầu là thiết kế, bài sau là bốn bước migrate. *Hỏi: bước nào là bước không lùi được dễ nhất?*
8. [[meta-2018-messenger-storage]] (2018, Khó): cùng đích MyRocks nhưng xuất phát từ HBase, nên (nhận định của wiki) không có replication logic làm cầu. *Hỏi: thứ gì thay cho cây cầu đó?*

**Chặng 3: version và control plane (Khó → Nâng cao)**
9. [[meta-2014-mysql-gtid]] (2014, Nâng cao): sửa phần mềm để có lộ trình nâng cấp không downtime.
10. [[meta-2021-mysql-8]] (2021, Khó): cái giá của patch và của việc bỏ qua một version.
11. [[meta-2023-mysql-raft]] (2023, Nâng cao): đưa control plane vào database. *Hỏi: automation nào của bạn đang tự làm việc của một protocol đồng thuận?*

Đọc đối chiếu: [[meta-2011-messages-back-end]] và [[meta-2014-hydrabase]] (khi Facebook chọn HBase), [[meta-2021-zippydb]] (khi Meta dựng store riêng thay vì MySQL).

## Câu hỏi mở

- Số shard được nêu khác nhau: "hàng nghìn shard" (MPS 2013), "hàng trăm nghìn shard" (TAO 2013), "hàng triệu shard" (MySQL Raft 2023). Các bài có thể đếm ở phạm vi khác nhau; chưa nguồn nào giải thích, nên wiki không ghép chúng thành một đường tăng trưởng.
- Bài 2017 nói migration UDB "không gây incident production", nhưng không nêu số replica set phải lùi về InnoDB giữa chừng. Chưa có nguồn đo tỉ lệ lùi của khuôn 2b.
- Sau 2023, MyRocks có thiếu online DDL và foreign key nữa không? Bài 2016 nêu các thiếu sót này; các trang sau không nhắc lại.

## Liên hệ

- Concept: [[migration-khong-downtime]] · [[failover-va-replica]] · [[chon-database-theo-workload]] · [[tu-dong-hoa-van-hanh]] · [[cache-va-invalidation]] · [[quan-ly-fleet-va-migrate-code]]
- Công ty: [[meta]]
- Deep-dive khác: [[tai-do-chinh-he-thong-tao-ra]]

## Nguồn và ghi công

Mọi nguồn là bài engineering blog công khai; wiki chỉ dẫn lại ý chính bằng lời của mình. Đọc bài gốc để có đầy đủ ngữ cảnh.

| Năm | Công ty | Trang wiki | Bài gốc |
|---|---|---|---|
| 2008 | Facebook | [[meta-2008-scaling-out-virginia]] | [Scaling Out](https://engineering.fb.com/2008/08/20/core-infra/scaling-out/) |
| 2011 | Facebook | [[meta-2011-mysql-backup-xtrabackup]] | [Hybrid Incremental MySQL Backups](https://engineering.fb.com/2011/03/01/web/hybrid-incremental-mysql-backups/) |
| 2011 | Facebook | [[meta-2011-messages-back-end]] | [Scaling the Messages Application Back End](https://engineering.fb.com/2011/04/12/core-infra/scaling-the-messages-application-back-end/) |
| 2013 | Facebook | [[meta-2013-tao]] | [TAO: The power of the graph](https://engineering.fb.com/2013/06/25/core-infra/tao-the-power-of-the-graph/) |
| 2013 | Facebook | [[meta-2013-flashcache]] | [Flashcache at Facebook](https://engineering.fb.com/2013/10/09/core-infra/flashcache-at-facebook-from-2010-to-2013-and-beyond/) |
| 2013 | Facebook | [[meta-2013-mysql-pool-scanner]] | [MySQL Pool Scanner (MPS)](https://engineering.fb.com/2013/10/22/core-infra/under-the-hood-mysql-pool-scanner-mps/) |
| 2013 | Facebook | [[meta-2013-rocksdb]] | [Under the Hood: Building and open-sourcing RocksDB](https://engineering.fb.com/2013/11/21/core-infra/under-the-hood-building-and-open-sourcing-rocksdb/) |
| 2014 | Facebook | [[meta-2014-hydrabase]] | [HydraBase: The evolution of HBase@Facebook](https://engineering.fb.com/2014/06/05/core-infra/hydrabase-the-evolution-of-hbase-facebook/) |
| 2014 | Facebook | [[meta-2014-mysql-gtid]] | [Lessons from deploying MySQL GTID at scale](https://engineering.fb.com/2014/09/18/core-infra/lessons-from-deploying-mysql-gtid-at-scale/) |
| 2016 | Facebook | [[meta-2016-myrocks]] | [MyRocks: A space- and write-optimized MySQL database](https://engineering.fb.com/2016/08/31/core-infra/myrocks-a-space-and-write-optimized-mysql-database/) |
| 2017 | Facebook | [[meta-2017-innodb-sang-myrocks]] | [Migrating a database from InnoDB to MyRocks](https://engineering.fb.com/2017/09/25/core-infra/migrating-a-database-from-innodb-to-myrocks/) |
| 2018 | Facebook | [[meta-2018-messenger-storage]] | [Migrating Messenger storage to optimize performance](https://engineering.fb.com/2018/06/26/core-infra/migrating-messenger-storage-to-optimize-performance/) |
| 2021 | Facebook | [[meta-2021-mysql-8]] | [Migrating Facebook to MySQL 8.0](https://engineering.fb.com/2021/07/22/data-infrastructure/mysql/) |
| 2021 | Facebook | [[meta-2021-zippydb]] | [How we built a general purpose key-value store for Facebook with ZippyDB](https://engineering.fb.com/2021/08/06/core-infra/zippydb/) |
| 2023 | Meta | [[meta-2023-mysql-raft]] | [Building and deploying MySQL Raft at Meta](https://engineering.fb.com/2023/05/16/data-infrastructure/mysql-raft-meta/) |
| 2016 | Uber | [[uber-2016-postgres-sang-mysql]] | [Why Uber Engineering Switched from Postgres to MySQL](https://www.uber.com/blog/postgres-to-mysql-migration/) |
