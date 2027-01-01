---
type: concept
name: Key-value store và wide-column
sources: [meta-2008-cassandra, linkedin-2009-voldemort-phan-1, medium-2015-hotspot-dynamodb, yahoo-2015-sherpa-rocksdb, yelp-2016-quang-cao-cassandra, discord-2017-billions-messages, walmart-2017-scale-cassandra, expedia-2018-cassandra-sang-dynamodb, indeed-2018-mph-key-value-bat-bien, monzo-2019-cassandra-zero-trust, meta-2021-zippydb, wix-2021-3-cach-migrate-db, dropbox-2022-panda, discord-2023-trillions-messages, uber-2023-van-hanh-cassandra, allegro-2024-couchbase-sub-document, airbnb-2026-adaptive-traffic-kv-store, airbnb-2026-mussel-v2, scylladb-2026-trie-index, netflix-2011-benchmark-cassandra, uber-2021-dynamodb-sang-docstore, doordash-2020-feature-store-redis, spotify-2026-random-access-parquet, globalpayments-2025-request-hedging]
---
# Key-value store và wide-column

## Bài toán
Key-value store đổi join, transaction và query tuỳ ý lấy khả năng thêm máy là thêm sức chứa. Thiết kế nằm gần hết ở **partition key**: chọn đúng thì mỗi request chạm một partition, chọn sai thì một node cháy trong khi cả cluster rảnh. Khi đã lớn, câu hỏi chuyển sang vận hành: thay node, repair, compaction, dữ liệu đã xoá sống lại, và cách đổi hệ khi đang chạy.

## Diễn tiến theo thời gian
- **2008 · Facebook:** Cassandra viết cho Inbox Search: column family, eventual consistency, thêm node thì tự nạp dữ liệu. [[meta-2008-cassandra]]
- **2009 · LinkedIn:** Voldemort theo hướng Dynamo; nhận rõ là không thay Hadoop, database quan hệ hay search. [[linkedin-2009-voldemort-phan-1]]
- **2011 · Netflix:** Cassandra tăng tuyến tính từ 48 tới 288 instance, 1,1 triệu lượt ghi mỗi giây ở consistency level ONE. [[netflix-2011-benchmark-cassandra]]
- **2015 · Medium:** DynamoDB chia capacity cho từng partition mà không cho thấy; phải tự ghi access log mới thấy một key ăn hết. [[medium-2015-hotspot-dynamodb]]
- **2015 · Yahoo:** Sherpa chia một tier bền và một tier nhanh, theo việc dữ liệu có nạp lại được từ nguồn khác không. [[yahoo-2015-sherpa-rocksdb]]
- **2016 · Yelp:** dời số liệu quảng cáo sang Cassandra; query cũ hỏi từng chiến dịch nên báo cáo gộp phải đọc hàng nghìn partition. [[yelp-2016-quang-cao-cassandra]]
- **2017 · Discord:** partition gồm channel và một bucket thời gian để giữ dưới 100 MB. [[discord-2017-billions-messages]]
- **2017 · Walmart:** năm cái bẫy của Cassandra, phần lớn do mang thói quen RDBMS sang: partition lệch, ghi lại cả hàng, collection sinh tombstone. [[walmart-2017-scale-cassandra]]
- **2018 · Expedia:** so Cassandra với DynamoDB: một bên cho chỉnh mọi thứ và giao luôn trách nhiệm, một bên cố định replica và tự tách partition. [[expedia-2018-cassandra-sang-dynamodb]]
- **2018 · Indeed:** dữ liệu chỉ đọc thì phát nguyên bảng tới từng máy, khỏi cần cluster. [[indeed-2018-mph-key-value-bat-bien]]
- **2019 · Monzo:** mỗi pod một credential Cassandra ngắn hạn, chỉ mở được keyspace của mình; bcrypt lúc nối lại dồn dập từng làm sập cluster test. [[monzo-2019-cassandra-zero-trust]]
- **2020 · DoorDash:** so năm kho key-value cho đọc theo lô; dùng Redis hash để một lệnh lấy nhiều field. [[doordash-2020-feature-store-redis]]
- **2021 · Facebook:** ZippyDB gom việc replication, consistency và gán shard mà trước đó mỗi team tự làm quanh RocksDB. [[meta-2021-zippydb]]
- **2021 · Wix:** rời Cassandra tự quản sang DynamoDB vì partition theo phòng chat bị lệch và ít người biết vận hành. [[wix-2021-3-cach-migrate-db]]
- **2021 · Uber:** LedgerStore rời DynamoDB sang Docstore: dual read, đổi vai bằng cấu hình, so checksum toàn bộ 250 tỉ bản ghi. [[uber-2021-dynamodb-sang-docstore]]
- **2022 · Dropbox:** Panda đặt trên MySQL đã chia shard, thêm transaction và khả năng dời từng range; API cố ý nghèo để đoán được chi phí. [[dropbox-2022-panda]]
- **2022 · Discord:** 177 node Cassandra còn 72 node ScyllaDB; service trung gian gộp các request đọc trùng nhau. [[discord-2023-trillions-messages]]
- **2023 · Uber:** hàng chục nghìn node; hint mồ côi, lỗi DNS trong Gossip và repair chậm là ba thứ chặn automation. [[uber-2023-van-hanh-cassandra]]
- **2024 · Allegro:** sub-document của Couchbase parse lại JSON cho từng trường, trên một thread mỗi connection; scale thêm instance lại làm nghẽn. [[allegro-2024-couchbase-sub-document]]
- **2025 · Global Payments:** hedging cho lệnh đọc DynamoDB: gửi thêm request ở mốc p80, p99 bớt 29%. [[globalpayments-2025-request-hedging]]
- **2026 · Airbnb:** Mussel v2 đổi từ hash sang chia theo khoảng key, chuyển hơn một petabyte bằng cách cho hai hệ đọc chung một log Kafka. [[airbnb-2026-mussel-v2]]
- **2026 · Airbnb:** quota theo số request không thấy được hot key và lượt quét lớn; tính phí theo tài nguyên thật. [[airbnb-2026-adaptive-traffic-kv-store]]
- **2026 · ScyllaDB:** index dạng trie thay bản tóm tắt nằm cứng trong RAM; lợi nhất khi dữ liệu chỉ vừa một phần cache. [[scylladb-2026-trie-index]]
- **2026 · Spotify:** index ngoài trỏ vào Parquet trong lake, để dữ liệu cũ ít người hỏi khỏi phải chép sang key-value store. [[spotify-2026-random-access-parquet]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Chia theo hash | Tải đều khi key đều | Không đọc được theo khoảng, node lệch khó cứu | [[airbnb-2026-mussel-v2]] |
| Chia theo khoảng key | Scan được, dời từng range | Nạp theo thứ tự dồn một shard; cần chia sẵn | [[airbnb-2026-mussel-v2]] [[dropbox-2022-panda]] |
| Tự vận hành Cassandra | Chỉnh được mọi thứ | Cần đội hiểu sâu, có khi phải sửa cả mã nguồn | [[uber-2023-van-hanh-cassandra]] |
| Dịch vụ managed | Gần như không vận hành | Giới hạn theo partition khó thấy | [[expedia-2018-cassandra-sang-dynamodb]] [[medium-2015-hotspot-dynamodb]] |
| Lớp KV trên engine có sẵn | Có transaction mà giữ engine đã tin | Phải tự viết và kiểm chứng control plane | [[dropbox-2022-panda]] [[meta-2021-zippydb]] |

## Quy tắc rút ra
1. **Viết danh sách query trước, chọn partition key sau,** tính cả query gộp. [[yelp-2016-quang-cao-cassandra]] [[discord-2017-billions-messages]]
2. **Chặn trên kích thước partition** bằng bucket thời gian hoặc shard key phụ. [[discord-2017-billions-messages]] [[walmart-2017-scale-cassandra]]
3. **Đo tải theo key và theo thread, không theo trung bình của cluster.** [[medium-2015-hotspot-dynamodb]] [[allegro-2024-couchbase-sub-document]]
4. **Repair phải chạy kịp hạn giữ tombstone,** nếu không dữ liệu đã xoá sẽ sống lại. [[uber-2023-van-hanh-cassandra]]
5. **Tỉ lệ hỏng của từng thao tác nhân với số node.** 95% là đủ cho mười node, không đủ cho hàng nghìn. [[uber-2023-van-hanh-cassandra]]
6. **API hẹp là cách bảo vệ kho dùng chung:** chi phí đoán được, đọc trả về từng phần, không cho giữ lock. [[dropbox-2022-panda]] [[airbnb-2026-adaptive-traffic-kv-store]]
7. **Đặt một lớp trung gian trước kho** thì đổi engine, gộp request hay dual write mà client không biết. [[airbnb-2026-mussel-v2]] [[discord-2023-trillions-messages]]
8. **Hỏi bản gốc ở đâu.** Dữ liệu dẫn xuất nạp lại được thì không cần độ bền và số bản sao của source of truth. [[yahoo-2015-sherpa-rocksdb]] [[indeed-2018-mph-key-value-bat-bien]]

## Câu hỏi mở
- Uber sửa Cassandra, Discord và Wix rời nó. Chưa có nguồn nêu ngưỡng số node hay cỡ đội để chọn bên nào.
- Airbnb không nêu tên database NewSQL đứng sau Mussel v2.
- Allegro chưa kể cách sửa lâu dài cho sub-document.
- Liên hệ: [[chon-database-theo-workload]], [[hot-partition-va-thundering-herd]], [[sharding-va-tach-database]], [[storage-engine]], [[mo-hinh-hoa-du-lieu]], [[giao-dich-phan-tan]].
