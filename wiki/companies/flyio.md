---
type: "company"
name: "Fly.io"
years: "2020–2025"
sources: 9
---
# Fly.io

## Mạch tiến hoá
Fly.io khởi đầu (2019) là nền tảng edge app không có lưu trữ bền, từ chối làm database hơn 300 ngày. Họ thêm volume rồi ra Fly Postgres (2021) như một "automated database": một app Postgres HA (Stolon + Consul) chạy trên chính nền tảng; Consul thành gót chân Achilles nên thay proxy bằng HAProxy hỏi thẳng từng node [[flyio-2022-fly-postgres]]. Năm 2024, thay vì tự làm object storage, Fly.io hợp tác với Tigris: storage tương thích S3 tự phân phối object tới region có nhu cầu [[flyio-2024-tigris-object-storage]]. Năm 2023 họ thay Nomad bằng orchestrator tự viết `flyd`: không bin packing, không đồng thuận, thất bại nhanh và sync để scale từ 0 theo request [[flyio-2023-tach-scheduler-khoi-orchestrator]]. Cùng năm 2020, pipeline log bỏ cluster Graylog tập trung, xử lý log ngay trên từng server bằng Vector [[flyio-2020-logging]]. Cuối 2023, Fly Kubernetes đặt K8s lên trên Machines API như một plugin cho ai cần vòng reconcile [[flyio-2023-fly-kubernetes]]. Năm 2024, token API được làm lại bằng Macaroon để người dùng tự thu hẹp quyền [[flyio-2024-macaroons]]; năm 2025, Litestream (sao chép SQLite lên object storage) mượn định dạng của LiteFS và dùng conditional write làm lease [[flyio-2025-litestream-revamped]]. Cũng năm 2025, Fly.io thừa nhận cược GPU từ 2022 không thành và thu hẹp nó [[flyio-2025-sai-ve-gpu]]. Năm 2022, Fly.io kể vì sao một Consul toàn cầu không hợp với platform của họ [[flyio-2022-consul-toan-cau]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 1. Khởi đầu | Nền tảng edge app không có lưu trữ bền; dữ liệu thật ở us-east-1. | [[flyio-2022-fly-postgres]] |
| 2020 | 2. Tăng trưởng | Nền tảng ban đầu: proxy Rust + driver Nomad (Firecracker). | [[flyio-2023-tach-scheduler-khoi-orchestrator]] |
| 2020 | 2. Tăng trưởng | Log: 7 server Graylog tập trung → Vector trên mọi server gửi thẳng Elasticsearch, schema ECS. | [[flyio-2020-logging]] |
| 2021 | 2. Tăng trưởng | fly pg create: cluster Postgres 2 node với Stolon + Consul; sau đó HAProxy định tuyến theo health check, Consul đặt gần primary, backup bằng snapshot volume. | [[flyio-2022-fly-postgres]] |
| 2022 | 4. Điều chỉnh | Một Consul toàn cầu sinh hơn 10 Gbps traffic; thêm `attache`, chuyển tải và sức khoẻ sang gossip. | [[flyio-2022-consul-toan-cau]] |
| 2023 | 4. Điều chỉnh | Bỏ Nomad: orchestrator `flyd` kiểu thị trường, mỗi worker là source of truth (BoltDB), trạng thái toàn hệ qua Corrosion, chính sách đẩy ra client. | [[flyio-2023-tach-scheduler-khoi-orchestrator]] |
| 2023 | 3. Quy mô lớn | Fly Kubernetes: K3s (kine/SQLite) + Virtual Kubelet trên một Fly Machine, mỗi Pod là một Machine; K8s làm lớp reconcile trên Machines API có thể thất bại. | [[flyio-2023-fly-kubernetes]] |
| 2024 | 2. Tăng trưởng | Object storage qua đối tác Tigris: S3-compatible, FoundationDB cho metadata, NVMe làm cache, phân phối object tới region có nhu cầu. | [[flyio-2024-tigris-object-storage]] |
| 2024 | 3. Quy mô lớn | Macaroon thay OAuth2: token thu hẹp bằng caveat, caveat bên thứ ba cho SSO, dịch vụ xác minh cách ly, service token khoá vào máy. | [[flyio-2024-macaroons]] |
| 2025 | 2. Tăng trưởng | Litestream: định dạng LTX có compaction, lease bằng conditional write của object storage thay Consul. | [[flyio-2025-litestream-revamped]] |
| 2025 | 4. Điều chỉnh | Thu hẹp GPU Machine: developer cần LLM qua API, còn server GPU tách riêng thì dùng ít. | [[flyio-2025-sai-ve-gpu]] |

## Concept liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[chi-phi-ha-tang]]
- [[consensus-va-consistency]]
- [[do-tin-cay-va-multi-region]]
- [[embedded-database-va-local-first]]
- [[failover-va-replica]]
- [[ha-tang-llm-inference]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-noi-bo-cho-service]]
- [[object-storage-va-file-system]]
- [[observability-va-monitoring]]
- [[service-mesh-va-load-balancing]]
- [[tach-compute-va-storage]]
- [[tu-dong-hoa-van-hanh]]
- [[xac-thuc-va-phan-quyen]]
