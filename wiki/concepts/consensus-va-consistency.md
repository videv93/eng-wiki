---
type: concept
name: Consensus và consistency
sources: [google-2006-chubby, jepsen-2013-kafka-0-8, jepsen-2013-cassandra-2-0, meta-2014-hydrabase, zalando-2016-solr-khong-zookeeper, google-2016-distributed-cron, etcd-2017-trien-khai-tren-aws, monzo-2017-etcd-tu-phuc-hoi, chartio-2018-lock-chong-query-trung, meta-2019-delos, yelp-2019-zookeeper-migration, appian-2019-jepsen-chaos-testing-phan-3, planetscale-2020-semi-sync-split-brain, meta-2020-zookeeper-twine, meta-2022-logdevice-flexible-paxos, neon-2022-paxos-thay-raft, redpanda-2022-raft-reconfiguration, flyio-2022-consul-toan-cau, meta-2023-mysql-raft, etcd-2025-loi-nang-cap-3-5-len-3-6, jepsen-2025-nats-2-12-1, materialize-2026-log-linearizable-read-committed, linkedin-2025-service-discovery-kafka-xds]
---
# Consensus và consistency

## Bài toán
Nhiều máy phải cùng tin một điều: ai là leader, lệnh ghi nào đã chắc chắn, thứ tự nào là thật. Máy có thể chết, network có thể chia đôi, và không ai phân biệt được "chết" với "chậm". Paxos và Raft giải bằng **quorum**: chỉ tiến khi đa số đồng ý.

Câu hỏi thực tế thường không phải chọn thuật toán nào. Đó là: dữ liệu nào thật sự cần, ai vận hành nó, và khi mất quorum thì hệ làm gì.

## Diễn tiến theo thời gian
- **2006 · Google:** Chubby đưa consensus ra ngoài thành dịch vụ lock, để ứng dụng khỏi tự giữ quorum. [[google-2006-chubby]]
- **2013 · Jepsen (Kafka):** ISR được co về một mình leader, nên 520 lệnh ghi đã ack bị mất khi network chia đôi. [[jepsen-2013-kafka-0-8]]
- **2013 · Jepsen (Cassandra):** last-write-wins làm mất 28% lệnh ghi đã ack khi sửa cùng một cell, dù đồng hồ khớp. [[jepsen-2013-cassandra-2-0]]
- **2014 · Facebook:** HydraBase cho mỗi region của HBase một quorum Raft; witness chỉ giữ log để khỏi tốn thêm một bản dữ liệu. [[meta-2014-hydrabase]]
- **2016 · Zalando:** bỏ ZooKeeper khỏi Solr; health check của load balancer quyết định máy nào phục vụ. [[zalando-2016-solr-khong-zookeeper]]
- **2016 · Google:** cron phân tán ghi "bắt đầu" vào Paxos và chờ quorum trước khi chạy job. [[google-2016-distributed-cron]]
- **2017 · etcd:** thêm node làm etcd chậm đi; dùng auto scaling để giữ số node, không để tăng nó. [[etcd-2017-trien-khai-tren-aws]]
- **2017 · Monzo:** chín node trên ba zone; mỗi vị trí có tên và ổ đĩa cố định, nên thay máy mà không đụng tới danh sách thành viên. [[monzo-2017-etcd-tu-phuc-hoi]]
- **2018 · Chartio:** lock trên Redis chỉ để tiết kiệm query; hết 30 giây thì cứ chạy. [[chartio-2018-lock-chong-query-trung]]
- **2019 · Facebook:** Delos tách consensus khỏi từng SimpleLog: log chỉ cần `seal` được, đổi log là việc của VirtualLog. [[meta-2019-delos]]
- **2019 · Yelp:** tách một ensemble ZooKeeper bằng chính replication của nó. [[yelp-2019-zookeeper-migration]]
- **2019 · Appian:** Jepsen cho thấy node quay lại sau partition ép leader khoẻ từ chức; PreVote sửa được. [[appian-2019-jepsen-chaos-testing-phan-3]]
- **2020 · PlanetScale:** semi-sync chỉ cần hai máy để commit, nên vẫn split-brain được. [[planetscale-2020-semi-sync-split-brain]]
- **2020 · Facebook:** ZooKeeper chạy trên chính scheduler mà nó phục vụ; một controller từ chối mọi thao tác làm hại quorum. [[meta-2020-zookeeper-twine]]
- **2022 · Meta:** Flexible Paxos trong LogDevice: quorum ghi nhỏ, đổi lấy quorum lớn cho leader election. [[meta-2022-logdevice-flexible-paxos]]
- **2022 · Neon:** compute không có đĩa nên không vừa Raft; tách vai theo Paxos, bầu cử theo Raft. [[neon-2022-paxos-thay-raft]]
- **2022 · Redpanda:** đổi thành viên theo joint consensus có lúc không chịu nổi lỗi nào; sửa bằng thêm trước, bớt sau. [[redpanda-2022-raft-reconfiguration]]
- **2022 · Fly.io:** một Consul toàn cầu sinh hơn 10 Gbps traffic; tải và sức khoẻ chuyển sang gossip. [[flyio-2022-consul-toan-cau]]
- **2023 · Meta:** MySQL đưa leadership và membership vào cùng log với dữ liệu bằng Raft. [[meta-2023-mysql-raft]]
- **2025 · etcd:** membership nằm ở hai kho; đổi kho nào là source of truth làm voter tụt lại thành learner. [[etcd-2025-loi-nang-cap-3-5-len-3-6]]
- **2025 · Jepsen (NATS):** Raft không cứu được nếu ack trước fsync: mặc định hai phút mới fsync một lần. [[jepsen-2025-nats-2-12-1]]
- **2025 · LinkedIn:** service discovery bỏ strong consistency của ZooKeeper, vì queue đầy làm health check trễ và server còn sống bị xoá địa chỉ. [[linkedin-2025-service-discovery-kafka-xds]]
- **2026 · Materialize:** log linearizable trên PostgreSQL ở READ COMMITTED, dựa vào số thứ tự liền nhau và một chứng minh bằng Lean. [[materialize-2026-log-linearizable-read-committed]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Dịch vụ consensus riêng (Chubby, etcd, ZooKeeper) | Ứng dụng khỏi tự viết | Thêm một hệ phải giữ sống, mọi thứ dựa vào nó | [[google-2006-chubby]] [[monzo-2017-etcd-tu-phuc-hoi]] |
| Consensus nằm trong database | Một source of truth cho cả dữ liệu lẫn leadership | Phải sửa sâu vào database | [[meta-2023-mysql-raft]] [[neon-2022-paxos-thay-raft]] |
| Dựa vào database có sẵn | Không thêm hệ mới | Tính đúng phụ thuộc isolation và từng câu SQL | [[materialize-2026-log-linearizable-read-committed]] |
| Lock có hạn trên Redis | Vài dòng code | Chỉ hợp khi mất lock không gây sai | [[chartio-2018-lock-chong-query-trung]] |
| Gossip, health check | Rẻ, nhanh, không có quorum để mất | Ai đọc cũng phải chịu được dữ liệu cũ | [[flyio-2022-consul-toan-cau]] [[zalando-2016-solr-khong-zookeeper]] |

## Quy tắc rút ra
1. **Hỏi dữ liệu có cần consensus không.** Thứ đổi nhanh hơn tốc độ sync thì bản nhất quán cũng đã cũ. [[flyio-2022-consul-toan-cau]]
2. **Đừng để đường phục hồi cần chính quorum đã mất.** [[monzo-2017-etcd-tu-phuc-hoi]]
3. **Đổi thành viên là lúc yếu nhất.** Thêm trước, bớt sau, từng bước một. [[redpanda-2022-raft-reconfiguration]] [[meta-2020-zookeeper-twine]]
4. **Node cũ quay lại nguy hiểm không kém node chết.** Kiểm term, và đừng để nó phá leader đang khoẻ. [[appian-2019-jepsen-chaos-testing-phan-3]] [[neon-2022-paxos-thay-raft]]
5. **"Đã ack" phải nói rõ nằm ở đâu:** RAM hay đĩa, một máy hay đa số. [[jepsen-2025-nats-2-12-1]] [[planetscale-2020-semi-sync-split-brain]]
6. **Biết lock của mình để tiết kiệm hay để đúng.** Để tiết kiệm thì cho hết giờ rồi đi tiếp. [[chartio-2018-lock-chong-query-trung]]
7. **Sửa protocol thì kiểm lại bằng model hoặc bằng cách phá thật.** [[materialize-2026-log-linearizable-read-committed]] [[appian-2019-jepsen-chaos-testing-phan-3]]

## Câu hỏi mở
- Monzo cố định danh tính từng node, còn hướng dẫn của etcd [[etcd-2017-trien-khai-tren-aws]] dùng auto scaling để giữ số node. Chưa có nguồn so hai cách sau nhiều năm vận hành.
- Neon và Redpanda mô tả thiết kế mà không kèm số đo thời gian failover.
- Liên hệ: [[idempotency-va-dedup]], [[failover-va-replica]], [[giao-dich-phan-tan]], [[dong-ho-va-thoi-gian]], [[kiem-thu-do-tin-cay]], [[do-tin-cay-va-multi-region]].
