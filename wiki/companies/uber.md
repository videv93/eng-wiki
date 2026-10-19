---
type: "company"
name: "Uber"
years: "2015–2026"
sources: 14
---
# Uber

## Mạch tiến hoá
Một vòng đủ: monolith → microservices → tổ chức lại microservices. Năm 2012–2013 Uber có hai monolith; khi lên hàng trăm kỹ sư thì tách. Lý do chủ yếu là tổ chức. Năm 2015 họ có 500+ service và phải chuẩn hoá contract bằng Thrift [[uber-2015-soa]]. Tầng lưu trữ đổi từ Postgres sang MySQL làm nền cho Schemaless, *theo Uber* vì khuếch đại ghi, replication xuyên vùng và khó nâng cấp [[uber-2016-postgres-sang-mysql]]. Năm 2020, với ~2.200 service, họ gom thành 70 domain có layer, gateway, extension (DOMA) [[uber-2020-doma]]. Ở tầng storage, M3DB chuyển sang placement theo subcluster để thu hẹp blast radius [[uber-2026-m3db-subcluster]]. Ở đỉnh bùng nổ (2016: 2.000 kỹ sư, khoảng 1.000 service, hơn 8.000 repo), Matt Ranney tổng kết những điều ước gì biết sớm: truyền context, tracing, log có cấu trúc, "chỉ dùng cà rốt, không dùng gậy" [[uber-2016-bai-hoc-2000-ky-su]]. Năm 2025 Uber đang hội tụ từ Peloton (Mesos, tự xây) về Kubernetes, ví dụ chuyển hàng nghìn phiên notebook mà không gián đoạn [[uber-2025-compute-len-kubernetes]]. Cũng năm 2026, Odin (điều phối workload có trạng thái) chuyển từ cấp trọn core sang cấp lai core riêng và core chia sẻ để giảm cấp thừa cho workload bùng nổ [[uber-2026-hybrid-core-allocation]]. Cùng lúc lên cloud (từ 2/2023), Uber đưa máy Arm vào đội x86: phải gỡ phụ thuộc vòng giữa công cụ build, CI và nền tảng stateful để build được ảnh đa kiến trúc [[uber-2025-arm-bootstrapping]], rồi chuyển hơn 2.800 service theo tier và zone bằng một hệ goal-state tự revert [[uber-2025-arm-multi-architecture]]. Cùng năm, mạng nội bộ công ty chuyển sang stack giám sát mã nguồn mở với cấu hình sinh từ inventory [[uber-2026-monitoring-sang-observability]]. Trước đó, năm 2021, CI của monorepo Go bị một thay đổi lớn chặn cả hàng đợi merge hàng giờ; họ chuyển từ chặn theo giờ sang shard theo cây phụ thuộc và remote cache, để thay đổi ảnh hưởng toàn repo land dưới 15 phút [[uber-2022-giam-nua-ci-go-monorepo]]. Năm 2024, SubmitQueue (hàng đợi giữ main luôn xanh) được đổi chiến lược ưu tiên build, giảm 53% tài nguyên CI và 37% thời gian chờ [[uber-2025-giam-chi-phi-ci]]. Về bảo mật, hơn 150.000 secret được gom về kho do một đội sở hữu, có metadata và xoay vòng tự động [[uber-2025-quan-ly-secret-multi-cloud]]. Phân quyền giữa service đi qua Charter (policy tập trung, thực thi tại chỗ), mở rộng sang ABAC năm 2023 [[uber-2023-abac-charter]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2012 | 1. Khởi đầu | Monolith Python + Postgres; một sản phẩm (UberBLACK), một thành phố. | [[uber-2015-soa]] |
| 2015 | 2. Tăng trưởng | 500+ microservice; Thrift làm IDL, thư viện chịu lỗi theo mẫu Hystrix/Finagle. | [[uber-2015-soa]] |
| 2016 | 2. Tăng trưởng | Phần lớn DB chuyển sang Schemaless trên MySQL; Postgres còn lại ở bản 9.2. | [[uber-2016-postgres-sang-mysql]] |
| 2016 | 3. Quy mô lớn | 2.000 kỹ sư (1,5 năm trước là 200), khoảng 1.000 service, hơn 8.000 repo; nhiều ngôn ngữ (Node, Python, Go, Java); tracing lấy mẫu 1% (theo HighScalability). | [[uber-2016-bai-hoc-2000-ky-su]] |
| 2018 | 4. Điều chỉnh | Độ phức tạp bùng nổ: một sự cố phải điều tra qua ~50 service của 12 team. | [[uber-2020-doma]] |
| 2020 | 4. Điều chỉnh | DOMA: 2.200 service → 70 domain, 5 layer, gateway, extension; onboarding nhanh hơn 25–50%. | [[uber-2020-doma]] |
| 2021 | 3. Quy mô lớn | CI monorepo Go: chặn big change giờ cao điểm → shard theo root target → Buildkite + snapshot Git, container sống lâu → remote cache Buildfarm; land thay đổi toàn repo dưới 15 phút. | [[uber-2022-giam-nua-ci-go-monorepo]] |
| 2023 | 4. Điều chỉnh | Bắt đầu đưa máy Arm (Ampere, OCI) vào đội x86: gỡ phụ thuộc vòng của công cụ build, ảnh đa kiến trúc. | [[uber-2025-arm-bootstrapping]] |
| 2023 | 3. Quy mô lớn | Charter + authfx: policy tập trung, thực thi tại chỗ; ABAC với attribute store và CEL, 70 service. | [[uber-2023-abac-charter]] |
| 2024 | 3. Quy mô lớn | SubmitQueue: ưu tiên build để thay đổi nhỏ vượt thay đổi lớn khi giao hoán (BLRD), dự đoán thời gian build; tài nguyên CI −53%, P95 chờ −37% (bài 2025). | [[uber-2025-giam-chi-phi-ci]] |
| 2025 | 4. Điều chỉnh | Hội tụ về Kubernetes: chuyển phiên notebook DSW từ Peloton (Mesos) qua Federator; giữ package user bằng inotify + cài lại. | [[uber-2025-compute-len-kubernetes]] |
| 2025 | 4. Điều chỉnh | Hơn 2.800 service Go chạy trên Arm, gần 20% dung lượng OCI; chuyển theo tier, zone, tự động bằng goal-state. | [[uber-2025-arm-multi-architecture]] |
| 2025 | 3. Quy mô lớn | Nền tảng quản lý secret đa cloud: 150.000 secret, 25 → 6 kho, metadata, xoay vòng tự động 20.000/tháng, trao đổi secret với nhà cung cấp. | [[uber-2025-quan-ly-secret-multi-cloud]] |
| 2026 | 4. Điều chỉnh | M3DB: placement theo subcluster thu hẹp blast radius, bảo trì song song; thuật toán tham lam tránh skew. | [[uber-2026-m3db-subcluster]] |
| 2026 | 4. Điều chỉnh | Odin cấp CPU lai: core riêng + core chia sẻ cấp vượt, cpu.shares khi tranh chấp, scale tại chỗ. | [[uber-2026-hybrid-core-allocation]] |
| 2026 | 4. Điều chỉnh | Giám sát mạng nội bộ: hệ thương mại → Telegraf + Prometheus/Thanos, cấu hình sinh từ inventory, tầng nhập alert gom trùng. | [[uber-2026-monitoring-sang-observability]] |

## Concept liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[ci-va-build-quy-mo-lon]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[doi-ngon-ngu-va-runtime]]
- [[hot-partition-va-thundering-herd]]
- [[migration-khong-downtime]]
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[sharding-va-tach-database]]
- [[tu-dong-hoa-van-hanh]]
- [[xac-thuc-va-phan-quyen]]
