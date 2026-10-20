---
type: "company"
name: "Discord"
years: "2017–2026"
sources: 9
---
# Discord

## Mạch tiến hoá
Hiếm có công ty nào kể **cùng một bài toán qua 6 năm** như Discord. Năm 2015 họ cố ý dùng một replica set MongoDB để ra sản phẩm trong 2 tháng, kèm đường thoát. Họ phân tích workload rồi chuyển sang Cassandra 12 node với partition key `(channel, bucket)` [[discord-2017-billions-messages]]. Đến 2022 cụm đó lên 177 node và nhiều toil (hot partition, compaction, GC của JVM). Họ thêm data service Rust gộp request, rồi migrate sang ScyllaDB 72 node trong 9 ngày [[discord-2023-trillions-messages]].

Song song là mạch về runtime. Elixir/BEAM được giữ và tối ưu bằng thư viện riêng cho fan-out và các đường nóng [[discord-2017-elixir-5m-users]]. Rust vào từ một service duy nhất (Read States) vì GC của Go [[discord-2020-go-sang-rust]] và đến 2022 thành ngôn ngữ của tầng data service. Theo Discord, họ đạt 250+ triệu user với dưới 50 kỹ sư (2020). Năm 2026 một thay đổi cấu hình khi lên Kubernetes gây sự cố voice dây chuyền; postmortem cho thấy mặt trái của mô hình actor (process đơn luồng trên đường nóng) [[discord-2026-voice-outage]]. Năm 2026 họ thêm tracing vào stack Elixir: bọc message để mang trace context, lấy mẫu theo số người nhận của fan-out và cắt overhead của chính tracing [[discord-2026-tracing-elixir]]. Ngoài tầng tin nhắn, rule engine safety Osprey xử lý khoảng 400 triệu action mỗi ngày (12/2025), nhận cả request đồng bộ lẫn event bất đồng bộ và được tách khỏi phụ thuộc nội bộ để mở mã năm 2026 [[discord-2026-osprey-rule-engine]]. Ở phía client, Android chuyển sang React Native năm 2022 rồi được tối ưu theo người dùng nặng nhất trên máy yếu, có màn hình phải quay lại native [[discord-2025-app-mobile-nhanh-hon]]. Cũng năm 2023, một cụm Scylla nhỏ cho xác thực sập khi thao tác nâng cấp theo zone gặp disk suy giảm ở zone khác, cho thấy cụm nhỏ mà tối quan trọng cần vận hành khác cụm lớn [[discord-2023-su-co-xac-thuc]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2015 | 1. Khởi đầu | Bản đầu viết trong <2 tháng; mọi dữ liệu trên một replica set MongoDB (cố ý). 11/2015: 100 triệu tin, dữ liệu + index không còn vừa RAM. | [[discord-2017-billions-messages]] |
| 2016 | 2. Tăng trưởng | Sang Cassandra: khoá `((channel_id, bucket), message_id)`, đọc/ghi kép rồi bỏ MongoDB trong một tuần; 12 node, RF 3; xử lý sự cố tombstone. | [[discord-2017-billions-messages]] |
| 2017 | 2. Tăng trưởng | ~5 triệu user đồng thời trên Elixir; viết Manifold (fan-out), FastGlobal, Semaphore. | [[discord-2017-elixir-5m-users]] |
| 2019 | 3. Quy mô lớn | Viết lại service Read States từ Go sang Rust vì GC spike mỗi 2 phút; cache tăng lên 8 triệu mục. | [[discord-2020-go-sang-rust]] |
| 2020 | 3. Quy mô lớn | Mọi DB trừ cụm tin nhắn đã chuyển sang ScyllaDB. | [[discord-2023-trillions-messages]] |
| 2022 | 3. Quy mô lớn | Data service Rust (request coalescing); migrate hàng nghìn tỷ tin sang ScyllaDB trong 9 ngày; 177 → 72 node, p99 đọc 40–125ms → 15ms. | [[discord-2023-trillions-messages]] |
| 2022 | 4. Điều chỉnh | App Android sang React Native (2022), rồi tối ưu cho power user: ảo hoá danh sách, emoji picker Android viết lại native, FastestList (bài 3/2025). | [[discord-2025-app-mobile-nhanh-hon]] |
| 2023 | 3. Quy mô lớn | Sự cố xác thực 6/11/2023: nâng OS cụm Scylla theo zone + disk suy giảm + cache nguội + retry storm, khoảng 50 phút; nhân đôi cụm, đưa nâng cấp vào control plane. | [[discord-2023-su-co-xac-thuc]] |
| 2025 | 3. Quy mô lớn | Osprey (open source 2026): rule engine khoảng 400 triệu action/ngày, gRPC đồng bộ + queue bất đồng bộ, Coordinator ưu tiên đồng bộ, luật phân phối qua etcd. | [[discord-2026-osprey-rule-engine]] |
| 2026 | 3. Quy mô lớn | Sự cố voice 3 giờ: đổi cấu hình pod khi lên Kubernetes làm 17% session dừng đột ngột → bão kết nối lại → supervisor đơn luồng của voice syncers tắc. Thêm admission webhook, PartitionSupervisor, rate limit. | [[discord-2026-voice-outage]] |
| 2026 | 3. Quy mô lớn | Tracing cho Elixir: Envelope mang trace context qua message passing; lấy mẫu theo kích thước fan-out; bỏ giải context của request không lấy mẫu. | [[discord-2026-tracing-elixir]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[chon-database-theo-workload]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[doi-ngon-ngu-va-runtime]]
- [[event-driven-va-message-queue]]
- [[hot-partition-va-thundering-herd]]
- [[kien-truc-frontend]]
- [[load-shedding-va-backpressure]]
- [[migration-khong-downtime]]
- [[realtime-va-fan-out]]
- [[sharding-va-tach-database]]
- [[sinh-id-phan-tan]]
- [[su-co-va-postmortem]]
- [[tracing-phan-tan]]
- [[tu-dong-hoa-van-hanh]]
