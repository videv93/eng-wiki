---
type: "company"
name: "Discord"
years: "2017–2026"
sources: 15
---
# Discord

## Mạch tiến hoá
Hiếm có công ty nào kể **cùng một bài toán qua 6 năm** như Discord. Năm 2015 họ cố ý dùng một replica set MongoDB để ra sản phẩm trong 2 tháng, kèm đường thoát. Họ phân tích workload rồi chuyển sang Cassandra 12 node với partition key `(channel, bucket)` [[discord-2017-billions-messages]]. Đến 2022 cluster đó lên 177 node và nhiều toil (hot partition, compaction, GC của JVM). Họ thêm data service Rust làm request coalescing, rồi migrate sang ScyllaDB 72 node trong 9 ngày [[discord-2023-trillions-messages]].

Song song là mạch về runtime. Elixir/BEAM được giữ và tối ưu bằng thư viện riêng cho fan-out và các hot path [[discord-2017-elixir-5m-users]]. Rust vào từ một service duy nhất (Read States) vì GC của Go [[discord-2020-go-sang-rust]] và đến 2022 thành ngôn ngữ của tầng data service. Theo Discord, họ đạt 250+ triệu user với dưới 50 kỹ sư (2020). Năm 2026 một thay đổi cấu hình khi lên Kubernetes gây incident voice dây chuyền; postmortem cho thấy mặt trái của mô hình actor (process single-threaded trên hot path) [[discord-2026-voice-outage]]. Năm 2026 họ thêm tracing vào stack Elixir: bọc message để mang trace context, lấy mẫu theo số người nhận của fan-out và cắt overhead của chính tracing [[discord-2026-tracing-elixir]]. Ngoài tầng tin nhắn, rule engine safety Osprey xử lý khoảng 400 triệu action mỗi ngày (12/2025), nhận cả synchronous request lẫn event bất đồng bộ và được tách khỏi phụ thuộc nội bộ để open source năm 2026 [[discord-2026-osprey-rule-engine]]. Ở phía client, Android chuyển sang React Native năm 2022 rồi được tối ưu theo người dùng nặng nhất trên máy yếu, có màn hình phải quay lại native [[discord-2025-app-mobile-nhanh-hon]]. Cũng năm 2023, một cluster Scylla nhỏ cho xác thực sập khi thao tác nâng cấp theo zone gặp disk suy giảm ở zone khác, cho thấy cluster nhỏ mà tối quan trọng cần vận hành khác cluster lớn [[discord-2023-su-co-xac-thuc]]. Quanh tầng realtime, Discord hạ cấu trúc hot data xuống Rust qua NIF (2019) [[discord-2019-rust-scale-elixir]], rồi đẩy một guild lên hơn 1 triệu người online bằng passive session, relay và ETS, kèm một lần sửa GC của BEAM (2023) [[discord-2023-maxjourney]], và giảm 40% bandwidth gateway bằng zstandard streaming (2024) [[discord-2024-giam-websocket-40]]. Ở storage layer, họ ghép Local SSD với network disk bằng software RAID để ScyllaDB đọc nhanh mà vẫn bền (2022) [[discord-2022-super-disk]], và năm 2026 thay script vận hành bằng một control plane có precondition và resume cho hàng trăm node ScyllaDB [[discord-2026-tu-dong-hoa-scylladb]]. Từ 2025, voice và video dời dần sang edge của Cloudflare, và Discord học được rằng PoP gần nhất chưa chắc tốt nhất [[discord-2026-voice-edge]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2015 | 1. Khởi đầu | Bản đầu viết trong <2 tháng; mọi dữ liệu trên một replica set MongoDB (cố ý). 11/2015: 100 triệu tin, dữ liệu + index không còn vừa RAM. | [[discord-2017-billions-messages]] |
| 2016 | 2. Tăng trưởng | Sang Cassandra: khoá `((channel_id, bucket), message_id)`, dual read/write rồi bỏ MongoDB trong một tuần; 12 node, RF 3; xử lý incident tombstone. | [[discord-2017-billions-messages]] |
| 2017 | 2. Tăng trưởng | ~5 triệu user đồng thời trên Elixir; viết Manifold (fan-out), FastGlobal, Semaphore. | [[discord-2017-elixir-5m-users]] |
| 2019 | 3. Quy mô lớn | Viết lại service Read States từ Go sang Rust vì GC spike mỗi 2 phút; cache tăng lên 8 triệu mục. | [[discord-2020-go-sang-rust]] |
| 2019 | 3. Quy mô lớn | Sorted set cho member list bằng Rust NIF trong Elixir: 0,6–3,7 µs tới 1 triệu phần tử (bản Elixir thuần 640 µs ở 250.000). | [[discord-2019-rust-scale-elixir]] |
| 2020 | 3. Quy mô lớn | Mọi DB trừ cluster tin nhắn đã chuyển sang ScyllaDB. | [[discord-2023-trillions-messages]] |
| 2022 | 3. Quy mô lớn | Data service Rust (request coalescing); migrate hàng nghìn tỷ tin sang ScyllaDB trong 9 ngày; 177 → 72 node, p99 đọc 40–125ms → 15ms. | [[discord-2023-trillions-messages]] |
| 2022 | 4. Điều chỉnh | App Android sang React Native (2022), rồi tối ưu cho power user: ảo hoá danh sách, emoji picker Android viết lại native, FastestList (bài 3/2025). | [[discord-2025-app-mobile-nhanh-hon]] |
| 2022 | 3. Quy mô lớn | Super-disk cho ScyllaDB trên GCP: md RAID0 Local SSD + RAID1 write-mostly với Persistent Disk; đọc local, bền nhờ network disk. | [[discord-2022-super-disk]] |
| 2023 | 3. Quy mô lớn | Incident xác thực 6/11/2023: nâng OS cluster Scylla theo zone + disk suy giảm + cold cache + retry storm, khoảng 50 phút; nhân đôi cluster, đưa nâng cấp vào control plane. | [[discord-2023-su-co-xac-thuc]] |
| 2023 | 3. Quy mô lớn | Guild hơn 1 triệu người online: passive session (−90% fan-out), relay, ETS + worker, sửa GC virtual binary heap. | [[discord-2023-maxjourney]] |
| 2024 | 3. Quy mô lớn | Gateway zlib → zstandard streaming qua dark launch, passive update delta; −40% bandwidth. | [[discord-2024-giam-websocket-40]] |
| 2025 | 3. Quy mô lớn | Osprey (open source 2026): rule engine khoảng 400 triệu action/ngày, gRPC sync + queue bất đồng bộ, Coordinator ưu tiên sync, luật phân phối qua etcd. | [[discord-2026-osprey-rule-engine]] |
| 2025 | 4. Điều chỉnh | Bắt đầu dời voice và video sang edge của Cloudflare. | [[discord-2026-voice-edge]] |
| 2026 | 3. Quy mô lớn | Incident voice 3 giờ: đổi cấu hình pod khi lên Kubernetes làm 17% session dừng đột ngột → bão kết nối lại → supervisor single-threaded của voice syncers tắc. Thêm admission webhook, PartitionSupervisor, rate limit. | [[discord-2026-voice-outage]] |
| 2026 | 3. Quy mô lớn | Tracing cho Elixir: Envelope mang trace context qua message passing; lấy mẫu theo kích thước fan-out; bỏ giải context của request không lấy mẫu. | [[discord-2026-tracing-elixir]] |
| 2026 | 4. Điều chỉnh | Scylla Control Plane (Rust): task có precondition, idempotent, workflow YAML theo zone, resume bằng SQLite; dựng cluster 36 giờ → dưới 2 giờ. | [[discord-2026-tu-dong-hoa-scylladb]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[cdn-va-edge]]
- [[chon-database-theo-workload]]
- [[compression]]
- [[data-retention-va-xoa-du-lieu]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[doi-ngon-ngu-va-runtime]]
- [[event-driven-va-message-queue]]
- [[hardware-failure-va-data-corruption]]
- [[hot-partition-va-thundering-herd]]
- [[key-value-store]]
- [[kien-truc-frontend]]
- [[load-shedding-va-backpressure]]
- [[migration-khong-downtime]]
- [[mo-hinh-hoa-du-lieu]]
- [[realtime-va-fan-out]]
- [[sharding-va-tach-database]]
- [[sinh-id-phan-tan]]
- [[su-co-va-postmortem]]
- [[tach-compute-va-storage]]
- [[tracing-phan-tan]]
- [[tu-dong-hoa-van-hanh]]
