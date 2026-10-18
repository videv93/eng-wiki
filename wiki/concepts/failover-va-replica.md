---
type: concept
name: Failover, replica và dự phòng dữ liệu
sources: [meta-2014-mysql-gtid, gocardless-2017-incident-postgres, gitlab-2019-delayed-replication, quora-2016-chiu-tham-hoa, twilio-2017-ratequeue, capitalone-2020-active-active-shared-nothing, stripe-2026-tu-sua-fleet-database, flyio-2022-fly-postgres, cloudflare-2025-workers-kv-thiet-ke-lai, upstash-2026-redis-khi-mat-az, pinterest-2021-ads-streaming-ha, planetscale-2025-postgres-ha-cdc, github-2026-search-ha-ghes, booking-2014-crash-safe-replication, vitess-2022-vtorc, vitess-2026-emergency-reparent, alibaba-2026-polardb-x-ha, capitalone-2021-dynamodb-resiliency, render-2024-ha-postgresql, tigerbeetle-2026-trillion-transactions, walmart-2019-bcdr-microservices, twitter-2023-constraint-management, alibaba-2025-polardb-smooth-switchover, clickhouse-2026-wal-rus, upstash-2026-uptime-monitoring, redpanda-2026-shadow-linking, redpanda-2026-stretch-cluster, alibaba-2026-rocketmq-ha, planetscale-2026-postgres-backups, google-2006-chubby, github-2026-git-cho-agent]
---
# Failover, replica và dự phòng dữ liệu

## Bài toán
Mọi hệ có trạng thái đều giữ nhiều bản (replica) để một máy chết không làm mất dịch vụ. Khó không nằm ở việc có bản sao mà ở **lúc chuyển sang bản sao**:
- **Chọn bản nào:** replica trễ vài giây vẫn trả lời; promote nó là bỏ đi các ghi đã xác nhận (RPO). Bao lâu thì xong (RTO)?
- **Ai quyết định:** người theo runbook, hay automation, và automation sai thì sao?
- **Bản sao bảo vệ cái gì:** replication bảo vệ availability, không bảo vệ khỏi lỗi của chính mình (xoá nhầm, dữ liệu hỏng được nhân bản ngay).
- **Hai bên cùng ghi** (active-active) thì xung đột ghi giải thế nào?
- **Đường dự phòng có còn chạy** khi cần không?

Trang này nói về cơ chế bên trong một cụm hay một kho dữ liệu. Kiến trúc nhiều vùng/AZ (dồn tải giữa region, cell, data residency) nằm ở [[do-tin-cay-va-multi-region]]; máy tự phát hiện và tự sửa nói chung nằm ở [[tu-dong-hoa-van-hanh]].

## Diễn tiến theo thời gian
- **2006 · Google:** trước Chubby, phần lớn hệ bầu primary bằng cơ chế tự chế hoặc cần người can thiệp. Chubby là **dịch vụ khoá thô** (cell 5 replica, Paxos bầu master) mà GFS, Bigtable dùng để bầu primary; failover master có **grace period** để giữ session của client. Theo paper, code failover chạy ít nên nhiều bug nhất. [[google-2006-chubby]]
- **2014 · Facebook:** bật GTID cho mọi MySQL bằng cách sửa MySQL để nâng cấp từng replica rồi promote; GTID + semi-sync cho phép **promote replica trong 30 giây không mất dữ liệu**. [[meta-2014-mysql-gtid]]
- **2014 · Booking.com:** hàng nghìn slave MySQL nên crash là chuyện thường. MySQL 5.5 lưu vị trí replication không nguyên tử với dữ liệu (chạy lại transaction, "Duplicate entry", có khi hỏng âm thầm); 5.6 sửa phía SQL thread nhưng phục hồi IO thread bằng cách **tải lại binlog từ master**, đè lên card mạng master. Họ đặt Binlog Server cục bộ trên mỗi slave. [[booking-2014-crash-safe-replication]]
- **2016 · Quora:** **Game Day**: giả định mất toàn bộ production và backup, dựng lại Quora ở us-west-2 chỉ từ backup nhân bản, mất chưa tới 5 giờ (MySQL khoảng 2 giờ, HBase khoảng 5 giờ). Lộ ra quota instance tổng, phụ thuộc thứ tự restore, tên máy hardcode, AMI cũ. [[quora-2016-chiu-tham-hoa]]
- **2017 · GoCardless:** Pacemaker không promote được replica (do một luật colocation `-INF` + hai crash cùng lúc), biến sự cố 1–2 phút thành 1 giờ 50 phút. Bài học tự nêu: có bug chỉ lộ qua fault injection; **tự động hoá làm mai một kỹ năng thao tác tay**. [[gocardless-2017-incident-postgres]]
- **2017 · Twilio:** queue Ratequeue (Redis shard, primary + replica) từ failover tay (20 phút trở lên, dễ sai) sang **tự động khoảng 1 phút**: replica ping primary, Nagios → Kinesis → dịch vụ Lazarus kiểm tra cả cụm rồi promote. Không dùng Redis Sentinel vì nó xoá dữ liệu primary cũ sau phân vùng mạng. Chaos test (Gremlin tắt primary) mỗi 4 giờ trên staging. [[twilio-2017-ratequeue]]
- **2019 · GitLab:** **replica trễ 8 giờ** để quay ngược lỗi của con người (xoá nhầm), khôi phục trong 90 phút thay vì ~5 giờ tải base backup. Theo GitLab, replication bảo vệ availability chứ không thay được backup. [[gitlab-2019-delayed-replication]]
- **2019 · Walmart:** mỗi database của microservice replicate async độc lập nên bên dự phòng có thể không nhất quán giữa các service; khi failover, một service "bully" **phát lại n phút thay đổi gần nhất** (n phủ độ trễ replication) và mọi consumer idempotent. [[walmart-2019-bcdr-microservices]]
- **2020 · CapitalOne (khái niệm):** active-active shared-nothing ở tầng DB **khác** high availability: nhân bản bất đồng bộ nên có xung đột ghi và hỏng dữ liệu âm thầm, mọi cách giải xung đột đều là vứt bỏ một thay đổi. Hợp với cache hay session hơn là system of record; mẫu thực tế nhất là ứng dụng tự ghi vào từng DB, không nhân bản giữa DB. [[capitalone-2020-active-active-shared-nothing]]
- **2021→2022 · Fly.io:** Postgres HA bằng Stolon với trạng thái cụm trong Consul; Consul sập hay xa là proxy đánh rơi mọi kết nối. Sửa bằng HAProxy hỏi thẳng từng node vai trò của nó, và đặt cụm Consul **gần primary**. Theo Fly.io, HA tự động thêm một kiểu hỏng; một node đơn lẻ còn đáng tin hơn. [[flyio-2022-fly-postgres]]
- **2021 · Pinterest:** hai pipeline streaming hot-hot cô lập (hai cụm Kafka, deploy so le), phía đọc tự chọn pipeline khoẻ. [[pinterest-2021-ads-streaming-ha]]
- **2021 · CapitalOne:** stack active-active hai region nhưng promote replica Postgres chéo region mất 10–15 phút; so Aurora Global (failover khoảng 1 phút), Aurora Multi-Master (chỉ một region), DynamoDB Global Tables (active-active, không cần failover). Chọn DynamoDB; theo team, thời gian failover giảm 99%. [[capitalone-2021-dynamodb-resiliency]]
- **2022 · Vitess:** VTOrc (fork của Orchestrator thành thành phần gốc của Vitess) đọc topology mong muốn từ topology server thay vì tự dò, dùng **shard lock** có sẵn để nhiều instance cùng giám sát mà không promote hai primary, chỉ giữ dữ liệu tạm, tự biết tablet đang backup để không "sửa" nó. [[vitess-2022-vtorc]]
- **2023 · Twitter:** trước khi drain/reboot broker Kafka phải qua dịch vụ ràng buộc, kiểm tra under-replication và số máy được rút cùng lúc; va chạm giữa các operator và automation từng làm cụm thiếu replica. [[twitter-2023-constraint-management]]
- **2024 · Render:** HA cho Postgres managed: standby bất đồng bộ (trễ vài giây) trên phần cứng tách biệt; primary không phản hồi 30 giây thì trỏ URL sang standby, gián đoạn dưới một phút; **dùng chính failover cho bảo trì định kỳ**. [[render-2024-ha-postgresql]]
- **2025 · Cloudflare:** Workers KV từng chạy active-active trên hai object storage bên thứ ba, rút về một để giảm phức tạp; 12/6/2025 bên còn lại sập hơn 2 giờ, kéo theo Access, Gateway, WARP. Đường dự phòng cũ đã mục nên không bật lại được; họ dựng backend thứ hai của chính mình, ghi đua hai bên, đối soát ba lớp (khi ghi, khi đọc, crawler nền). [[cloudflare-2025-workers-kv-thiet-ke-lai]]
- **2025 · PlanetScale:** theo PlanetScale, logical slot của Postgres nằm cục bộ trên primary nên failover phụ thuộc consumer CDC (standby chỉ đủ điều kiện sau khi subscriber tiến slot); MySQL dùng GTID nên connector nối lại với replica bất kỳ. [[planetscale-2025-postgres-ha-cdc]]
- **2025 · Alibaba:** PolarDB dùng storage chia sẻ nên RPO = 0; chọn primary bằng **lease + I/O fence trên chính storage** (VotingDisk) thay vì ZooKeeper hay Paxos; RO dự phòng giữ sẵn buffer pool/undo/redo trong RAM; proxy giữ session và **chuyển tiếp giao dịch đang chạy** sang primary mới. Theo Alibaba (nhà cung cấp). [[alibaba-2025-polardb-smooth-switchover]]
- **2026 · Stripe:** khoảng 2.000 shard MongoDB tự sửa bằng **tìm đường trên đồ thị trạng thái** (BFS rồi Dijkstra) với bất biến an toàn (quorum, số vote lẻ), xử lý được nhiều lỗi cùng lúc và trạng thái dở dang mà automation dạng plugin bó tay. Số lần gọi người trực giảm 30%. [[stripe-2026-tu-sua-fleet-database]]
- **2026 · Upstash:** sau vụ mất một AZ tháng 5/2026, mô tả failover Redis multi-AZ: replica có **số thứ tự ghi cao nhất** thắng bầu; không có bản đủ mới thì tạm dừng ghi thay vì promote bản thiếu; split-brain thì trộn theo timestamp tới mức field; primary làm chậm ghi khi replica trễ; DNS cũng phải nhiều AZ. Theo Upstash. [[upstash-2026-redis-khi-mat-az]]
- **2026 · GitHub:** cụm Elasticsearch trải qua primary và replica của GitHub Enterprise Server tạo phụ thuộc vòng khi bảo trì (replica chờ Elasticsearch khoẻ, Elasticsearch chờ replica); chuyển sang cụm một node + Cross Cluster Replication để khớp mẫu leader/follower. [[github-2026-search-ha-ghes]]
- **2026 · Vitess:** EmergencyReparentShard v25: đóng băng vị trí GTID đã nhận, **bỏ qua tablet không thể thắng** thay vì chờ chúng áp relay log (trước đây một replica trễ là timeout cả failover), chạy đua trong nhóm dẫn đầu; sắp ứng viên theo quan hệ trội vì tập GTID chỉ có thứ tự bộ phận; split-brain thì thất bại rõ ràng, chọn bên giữ dữ liệu là việc của người (VTOrc không bao giờ tự làm). [[vitess-2026-emergency-reparent]]
- **2026 · Alibaba (nhà cung cấp):** khung bốn mức rủi ro (process, máy, DC, thành phố) và RPO/RTO; theo Alibaba, semi-sync tụt về bất đồng bộ khi trễ nên không phải RPO = 0; PolarDB-X dùng Paxos (2 replica + 1 logger, trọng số bầu); hai DC cùng thành phố thì mất DC giữ leader vẫn cần người, ba DC mới tự động hoàn toàn. [[alibaba-2026-polardb-x-ha]]
- **2026 · TigerBeetle:** coi **MTTR là giới hạn thiết kế**: dựng lại một replica 128 TiB mất khoảng 6 giờ, nếu MTTR > MTBF thì hệ vào vòng xoắn chết. Giới hạn kích thước replicated state machine (ví dụ 16 TiB) và đẩy dữ liệu lạnh xuống object storage để thời gian hồi phục có trần (theo TigerBeetle). [[tigerbeetle-2026-trillion-transactions]]
- **2026 · ClickHouse:** viết lại WAL-G bằng Rust (WAL-RUS) để WAL archival có bộ nhớ dự đoán được trên máy Postgres chật; tương thích hai chiều archive và cấu hình với WAL-G. Theo ClickHouse (nhà cung cấp). [[clickhouse-2026-wal-rus]]
- **2026 · Upstash:** failover tự động che việc mất một replica, nên **mỗi replica có check riêng và mất một replica là sự cố** dù khách không thấy. [[upstash-2026-uptime-monitoring]]
- **2026 · Redpanda:** hai kiểu sao chép cho Kafka API (theo nhà cung cấp). **Shadow link** bất đồng bộ, chạy trong broker cụm đích, **giữ nguyên offset**, sao cả offset consumer, ACL, schema; topic bóng chỉ đọc tới khi failover; đo được RPO khoảng 4 ms ở 2,5 GiB/s. **Stretch cluster** một cụm Raft trải nhiều region: ack khi đa số đã lưu nên **RPO = 0**, không có bước promote. [[redpanda-2026-shadow-linking]] [[redpanda-2026-stretch-cluster]]
- **2026 · Alibaba:** RocketMQ một replica trên cloud disk, failover **không thêm bản sao dữ liệu**: node dự bị thấy đĩa qua Multi-Attach, quyền ghi rào bằng NVMe Persistent Reservation; phát hiện lỗi bằng **tiến độ lease trên đĩa chung** (bắt được I/O treo) thay vì heartbeat. Theo Alibaba, từ vài phút xuống vài giây, hàng chục nghìn lần diễn tập (bài giới thiệu paper). [[alibaba-2026-rocketmq-ha]]
- **2026 · PlanetScale:** so ba cách backup Postgres: `pg_dump` (hợp migration; ở 30 TB tranh tài nguyên, không có PITR, giữ snapshot lâu có thể dẫn tới transaction wraparound), file system (phải tắt database), **continuous archiving** (base backup lúc chạy + WAL có full page write; wal-g stream WAL lên S3). PlanetScale backup mỗi 12 giờ để giới hạn WAL phải phát lại, và chụp backup trên **node dùng một lần** dựng từ backup cũ để không đụng primary. [[planetscale-2026-postgres-backups]]
- **2026 · GitHub:** Spokes giữ mỗi repo đầy đủ trên đĩa của năm fileserver, cập nhật ref bằng three-phase commit theo quorum; **cùng một cơ chế lo cả độ bền lẫn scale đọc**, nên thêm replica để đỡ đọc làm ghi chậm đi, mất quorum là dừng ghi. Kiến trúc mới đặt bản có thẩm quyền trên Azure Blob và đọc qua worker có cache; benchmark nội bộ ghi cao tới 35 lần (theo GitHub). [[github-2026-git-cho-agent]]

## Các lựa chọn và đánh đổi
| Câu hỏi | Lựa chọn | Ví dụ | Đánh đổi |
|---|---|---|---|
| Replication | Đồng bộ / semi-sync / quorum | Facebook (GTID + semi-sync), Upstash | Không mất ghi khi promote; thêm latency ghi |
| | Bất đồng bộ | Goldman Sachs, CapitalOne | Nhanh, rẻ; chấp nhận mất phần chưa kịp nhân bản |
| Vị trí tiến độ | Toàn cục trong log (GTID) | Facebook, MySQL theo PlanetScale | Consumer và replica nối lại với node bất kỳ |
| | Cục bộ trên node (slot, relay log) | Postgres logical slot, MySQL 5.6 relay log | Failover và phục hồi phụ thuộc trạng thái một node |
| Ai promote | Người theo runbook | Twilio trước 2017 | 20 phút trở lên, dễ sai |
| | Automation kiểm cả cụm | Twilio Lazarus, Upstash, Stripe | Phút; phải thử bằng lỗi thật, có thể không chạy (GoCardless) |
| Hai bên cùng nhận | Active-passive | Goldman Sachs, đa số DB | Đơn giản; bản passive ngồi không |
| | Active-active, chọn ở phía đọc | Pinterest 2021, Cloudflare KV | Chịu được một bên hỏng; cần đối soát hoặc chỉ hợp với dữ liệu dẫn xuất |
| | Active-active ghi nhân bản | CapitalOne (khuyên tránh cho system of record) | Xung đột ghi, hỏng âm thầm |
| Chống lỗi của người | Replica trễ, backup restore được | GitLab 2019, Quora 2016 | Tốn máy; phải diễn tập restore |

## Quy tắc rút ra
1. **Failover tự động cũng là một hệ thống phải kiểm thử bằng lỗi thật**, và **tự động hoá làm mai một kỹ năng thao tác tay** (GoCardless 2017: Pacemaker chạy tốt 2 năm rồi không promote được).
2. **Replication bảo vệ availability, backup bảo vệ dữ liệu**; replica trễ là cửa sổ để quay ngược lỗi của con người (GitLab 2019). Backup chỉ có giá trị nếu đã restore thử, kể cả phụ thuộc thứ tự restore và quota (Quora 2016).
3. **Failover không mất dữ liệu cần từ chối promote bản thiếu**: chọn replica có số thứ tự ghi cao nhất, không có thì tạm dừng ghi (Upstash 2026).
4. **Tiến độ replication nên nằm trong log, không nằm trên một node**: GTID làm promote và nối lại consumer dễ (Facebook 2014, PlanetScale 2025); trạng thái cục bộ (relay log, logical slot) làm failover và phục hồi phụ thuộc node đó (Booking.com 2014, Postgres theo PlanetScale).
5. **Đường dự phòng không chạy thì mục**: rút dự phòng để giảm phức tạp rồi không bật lại được (Cloudflare 2025). Active-active chọn ở phía đọc giữ đường dự phòng luôn "nóng" (Pinterest 2021).
6. **Active-active ghi nhân bản không phải HA miễn phí**: chỉ hợp cho dữ liệu chịu được mất một thay đổi (CapitalOne 2020); với dữ liệu chính, chọn một nơi ghi hoặc đối soát có version (Cloudflare 2025, Upstash 2026).
7. **HA tự động thêm phụ thuộc mới** (kho đồng thuận, cụm trải nhiều node); đặt nó ra khỏi đường đi nóng và khớp mô hình HA của nó với hệ chứa nó (Fly.io 2022, GitHub 2026).
8. Phục hồi của một replica không được đổ tải lên primary dùng chung (Booking.com 2014).
9. **Thời gian hồi phục là giới hạn thiết kế:** replica càng lớn thì dựng lại càng lâu, cửa sổ mất thêm một máy càng dài; giới hạn kích thước phần nóng để MTTR có trần (TigerBeetle 2026).
10. **Muốn bỏ hẳn failover chéo region thì phải đổi mô hình dữ liệu** sang active-active nhất quán cuối, và trả giá bằng mất query linh hoạt (CapitalOne 2021); Render 2024 cho thấy hướng ngược lại: giữ single-primary, làm failover nhanh và chạy nó thường xuyên khi bảo trì.
11. **Dự phòng không được kiểm chứng thì không phải dự phòng:** failover tự động che việc mất bản sao, nên phải giám sát và cảnh báo trên từng replica (Upstash 2026) và kiểm tra under-replication trước khi rút máy bảo trì (Twitter 2023).
12. **Ở hệ nhiều service, RPO của từng database không cộng lại thành một điểm phục hồi chung**; cần log thay đổi + phát lại + idempotent ở tầng ứng dụng (Walmart 2019).
13. **Bản sao để failover phải mang theo mọi thứ client cần, không chỉ dữ liệu**: offset consumer, ACL, schema, cấu hình; giữ nguyên offset thì failover chỉ là trỏ client sang cụm mới (Redpanda 2026, theo nhà cung cấp).
14. **Sync quorum trải ≥3 miền lỗi đổi độ trễ ghi lấy RPO = 0 và không có bước promote; async giữ ghi nhanh nhưng luôn còn cửa sổ mất dữ liệu** — chọn theo loại dữ liệu (Redpanda 2026 stretch cluster vs shadow link).
15. **Nếu storage đã tự dự phòng, HA có thể là bài toán chuyển quyền ghi, không phải thêm bản sao**: rào ghi ở tầng storage (fencing) và đo "còn ghi bền không" thay vì "còn sống không" (Alibaba 2026, RocketMQ; cùng hướng PolarDB 2025).
16. **Backup để migration (logical) khác backup để khôi phục thảm hoạ (physical + WAL):** chu kỳ base backup giới hạn lượng WAL phải phát lại, tức là núm vặn thời gian restore; chụp backup trên node phụ để không tranh tài nguyên với primary (PlanetScale 2026). [[planetscale-2026-postgres-backups]]
17. **Khi replica vừa để bền vừa để phục vụ đọc, thêm replica làm ghi chậm đi:** tách lớp bền (object storage) khỏi lớp phục vụ (worker có cache) để scale từng bên, và để mất một máy chỉ như cache miss (GitHub 2026). [[github-2026-git-cho-agent]]
18. **Bầu leader nên là một dịch vụ dùng chung, không phải mỗi hệ tự chế** (Chubby 2006); client của nó phải chịu được leader đổi mà không tự khuếch đại sự cố. [[google-2006-chubby]]

## Câu hỏi mở
- RPO=0 xuyên region có giá bao nhiêu latency? WarpStream nói khoảng 80–100 ms p50 ([[warpstream-2025-chiu-su-co-region]]); chưa có nguồn đối chiếu từ phía DB quan hệ.
- Thiếu postmortem về **mất dữ liệu thật** do failover sai (promote replica trễ, split-brain trong production).
- Upstash trộn sau split-brain bằng timestamp; chưa nguồn nào đo tần suất mất ghi do cách này.
- Liên hệ: [[do-tin-cay-va-multi-region]] (kiến trúc nhiều vùng/AZ), [[tu-dong-hoa-van-hanh]] (automation failover), [[su-co-va-postmortem]], [[migration-khong-downtime]] (replica logic dùng để migrate), [[chon-database-theo-workload]] (CDC và HA khi chọn DB).
