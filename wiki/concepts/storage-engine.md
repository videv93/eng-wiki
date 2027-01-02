---
type: concept
name: Storage engine và compaction
sources: [meta-2013-rocksdb, yahoo-2015-sherpa-rocksdb, meta-2016-myrocks, yelp-2016-quang-cao-cassandra, meta-2017-innodb-sang-myrocks, indeed-2018-mph-key-value-bat-bien, linkedin-2019-ambry-compaction, quora-2021-hbase-sang-myrocks, uber-2024-myrocks-differential-backup, qdrant-2025-gridstore, cockroach-2026-pebble-value-separation, redpanda-2026-kafka-compaction-lech-replica, scylladb-2026-trie-index, dropbox-2026-compaction-magic-pocket, warpstream-2024-compacted-topic-hai-luot-doc, linkedin-2013-numa-zone-reclaim]
---
# Storage engine và compaction

## Bài toán
Dưới mọi database là một storage engine quyết định byte nằm ở đâu trên đĩa. Sửa tại chỗ (B-tree) thì đọc dễ nhưng ghi ngẫu nhiên và để lại chỗ trống trong page. Ghi nối tiếp rồi dọn sau (LSM, log) thì ghi rẻ và nén tốt, nhưng phải trả bằng **compaction**: đọc lại, ghi lại, và tranh đĩa với request. Câu hỏi thực tế là đang thiếu thứ gì (chỗ, I/O ghi, hay latency đọc), và đổi engine sẽ dời chi phí sang đâu.

## Diễn tiến theo thời gian
- **2013 · Facebook:** RocksDB fork từ LevelDB cho flash: compaction multi-threaded, vì compaction một thread gây write stall và p99 cao; cho chọn đánh đổi giữa read, write và space amplification. [[meta-2013-rocksdb]]
- **2013 · LinkedIn:** GraphDB tạo nhiều file ngắn hạn làm đầy page cache, kernel dọn nhầm dữ liệu đang dùng; sửa bằng cách dùng lại segment. [[linkedin-2013-numa-zone-reclaim]]
- **2015 · Yahoo:** đổi storage của Sherpa sang RocksDB; bloom filter và level 0 trong RAM giảm nửa latency đọc, nhưng lúc compaction phải chỉnh thêm nhiều mới ổn định. [[yahoo-2015-sherpa-rocksdb]]
- **2016 · Facebook:** MyRocks gắn RocksDB vào MySQL để giữ replication và SQL; bỏ được page nén cố định và doublewrite của InnoDB. [[meta-2016-myrocks]]
- **2016 · Yelp:** thêm mỗi ngày một dòng vào cùng partition của Cassandra vẫn là cập nhật; size-tiered compaction để dữ liệu rải khắp đĩa, đổi sang leveled thì đọc nhanh hẳn. [[yelp-2016-quang-cao-cassandra]]
- **2017 · Facebook:** database của social graph còn dư CPU và I/O nhưng hết chỗ; MyRocks dùng khoảng nửa dung lượng của InnoDB nén. [[meta-2017-innodb-sang-myrocks]]
- **2018 · Indeed:** dữ liệu chỉ đổi theo batch thì bỏ hẳn compaction: file bất biến với minimal perfect hash, tối ưu hết mức nhỏ hơn khoảng một bậc độ lớn. [[indeed-2018-mph-key-value-bat-bien]]
- **2019 · LinkedIn:** log một file của Ambry cần chỗ tạm bằng cả partition và phải ngừng ghi khi dọn; chia thành segment thì chỉ cần chỗ tạm bằng một segment. [[linkedin-2019-ambry-compaction]]
- **2021 · Quora:** từ HBase sang MyRocks để p99 đọc đều hơn và gom về một họ công nghệ với MySQL. [[quora-2021-hbase-sang-myrocks]]
- **2024 · Uber:** sau khi sang MyRocks mới lộ ra công cụ backup không hỗ trợ incremental; tận dụng SSTable bất biến để tự làm. [[uber-2024-myrocks-differential-backup]]
- **2024 · WarpStream:** compaction hai lượt trên object storage bằng hai stream song song, mỗi file đúng hai GET. [[warpstream-2024-compacted-topic-hai-luot-doc]]
- **2025 · Qdrant:** bỏ RocksDB vì compaction gây latency nhảy vọt và chỉ cần key nguyên liên tiếp; Gridstore dùng lại block trống qua bitmask thay cho compaction. [[qdrant-2025-gridstore]]
- **2025 · Cockroach Labs:** tách value lớn ra file riêng để compaction chỉ chép handle; throughput tăng khoảng 47% ở benchmark value 4 KiB. [[cockroach-2026-pebble-value-separation]]
- **2026 · Redpanda:** mỗi broker tự compact theo thời gian chờ nên xoá tombstone quá sớm; replica tắt lâu quay lại mang theo dữ liệu đã xoá. [[redpanda-2026-kafka-compaction-lech-replica]]
- **2026 · ScyllaDB:** index của SSTable từ bản tóm tắt nằm cứng trong RAM sang trie có thể bị đẩy khỏi cache; lượng đọc đĩa ở cùng tải còn khoảng 1/7. [[scylladb-2026-trie-index]]
- **2026 · Dropbox:** một kiểu compaction chỉ hợp khi volume gần đầy; mỗi mức đầy cần một chiến lược, và metadata là trần thật. [[dropbox-2026-compaction-magic-pocket]]

## Các lựa chọn và đánh đổi
| Cách tổ chức | Được | Mất | Nguồn |
|---|---|---|---|
| Page sửa tại chỗ (InnoDB) | Đọc dễ đoán, công cụ đầy đủ | Page nén cố định và doublewrite tốn chỗ, tốn ghi | [[meta-2016-myrocks]] |
| LSM (RocksDB, MyRocks) | Nén sát, ghi tuần tự | Compaction tranh I/O; công cụ quanh MySQL thiếu vài thứ | [[meta-2017-innodb-sang-myrocks]] [[uber-2024-myrocks-differential-backup]] |
| LSM tách value lớn | Compaction không chép lại value | Scan mất locality, phải dọn file value riêng | [[cockroach-2026-pebble-value-separation]] |
| Log chia segment | Ghi không ngừng, dọn từng phần | Chỗ thu về chậm hay nhanh tuỳ cỡ segment | [[linkedin-2019-ambry-compaction]] |
| Block cố định và bitmask | Không cần compaction | Chỉ hợp key nguyên liên tiếp | [[qdrant-2025-gridstore]] |
| File bất biến dựng theo batch | Nhỏ nhất, đọc nhanh nhất | Đổi một dòng cũng dựng lại cả bảng | [[indeed-2018-mph-key-value-bat-bien]] |

## Quy tắc rút ra
1. **Xác định đang thiếu gì trước khi đổi engine.** Facebook hết chỗ chứ không hết CPU, nên LSM mới đáng. [[meta-2017-innodb-sang-myrocks]]
2. **Compaction là một workload, cần ngân sách riêng.** Đặt throttle theo từng đĩa, tính cả page cache bị chiếm. [[linkedin-2019-ambry-compaction]] [[yahoo-2015-sherpa-rocksdb]]
3. **File bất biến cho thêm nhiều thứ ngoài tốc độ ghi:** backup dùng lại file, thay nguyên tử qua index, crash thì chạy tiếp. [[uber-2024-myrocks-differential-backup]] [[linkedin-2019-ambry-compaction]]
4. **Đổi engine thì kiểm cả công cụ quanh nó:** backup, lock, checksum, kernel. [[uber-2024-myrocks-differential-backup]] [[meta-2017-innodb-sang-myrocks]]
5. **Xoá dấu vết của một lần xoá là việc của cả cluster,** không phải của từng node. [[redpanda-2026-kafka-compaction-lech-replica]]
6. **Viết engine riêng chỉ khi yêu cầu hẹp hơn hẳn engine chung,** và phải thử crash ngay từ đầu. [[qdrant-2025-gridstore]] [[indeed-2018-mph-key-value-bat-bien]]
7. **Kiểu compaction chọn theo cách ghi thật,** kể cả khi ứng dụng tưởng mình chỉ thêm dòng. [[yelp-2016-quang-cao-cassandra]]

## Câu hỏi mở
- Throttle compaction tự chỉnh theo latency của request: LinkedIn nêu là hướng làm tiếp, chưa có nguồn kể kết quả.
- Qdrant không nêu phân mảnh sau thời gian dài cập nhật, nên chưa rõ dùng lại block trống có thay được compaction mãi không.
- Benchmark của Qdrant, Cockroach Labs và ScyllaDB đều do nhà cung cấp tự đo.
- Liên hệ: [[chon-database-theo-workload]], [[key-value-store]], [[backup-va-restore]], [[compression]], [[time-series-storage]], [[tach-compute-va-storage]].
- Liên hệ: [[object-storage-va-file-system]] (compaction của blob store).
