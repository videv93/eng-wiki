---
type: "company"
name: "Mercari"
years: "2019–2026"
sources: 12
---
# Mercari

## Mạch tiến hoá
PaymentService của Merpay (2019) giữ nhất quán thanh toán qua nhiều service bằng cách tự làm ở tầng ứng dụng: chia pha + state machine, idempotency key bắt buộc, bù trừ kiểu TCC, đối soát và fault injection [[mercari-2019-giao-dich-thanh-toan]]. Ba năm sau, monolith PHP còn lại vẫn chạy trên GCE trong khi microservice chạy GKE; một SRE nhúng vào team chuyển nó sang GKE theo phần trăm traffic, xong 2/2022, và đưa SLO thành điều kiện release cho service Item [[mercari-2022-embedded-sre]]. Bài giới thiệu đi kèm (2/2022) giải thích mô hình từ góc nhìn quản lý: SRE tách khỏi Platform, nhúng tạm thời rồi luân chuyển mỗi hai quý, mục tiêu là team tự vận hành được khi SRE rời đi [[mercari-2022-gioi-thieu-embedded-sre]]. Năm 2026, team Platform làm CI nhanh hơn 30–40% bằng cách để image cache trên node và dùng một tài nguyên giả (device plugin) để scheduler và autoscaler hiểu ràng buộc của runner [[mercari-2026-cache-ci-image-runner-tam]]. Cùng năm 2022, team Security giám sát chính pipeline log của mình bằng alert vắng event và module Terraform trong template service [[mercari-2022-giam-sat-he-giam-sat]]. Cũng ở nền tảng, đội Network viết quy trình bắt gói tin cho developer tự làm [[mercari-2025-bat-goi-tin-kubernetes]], và đội Web Platform chạy remote cache Turborepo ngay trong job CI [[mercari-2026-turborepo-remote-cache]]. Năm 2025, series Global App kể lại cả chặng đường: monolith được tách theo strangler pattern nhưng lõi giao dịch và vận chuyển ở lại vì dữ liệu không được chuyển, microservices nhiều và khác nhau làm chi phí vận hành cao [[mercari-2025-nen-tang-cho-global-app]]; nền tảng toàn cầu mới vì thế là modular monolith tách deploy được [[mercari-2025-ha-tang-global-app]], với đơn hàng chạy bằng saga [[mercari-2025-order-management-global]], AlloyDB chọn qua benchmark [[mercari-2025-benchmark-database-global-app]] và nền tảng ID được mở rộng thay vì xây lại [[mercari-2025-global-identity-platform]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2017 | 3. Quy mô lớn | Monolith → microservices theo strangler pattern, hơn 100 service lên cloud; lõi giao dịch, vận chuyển vẫn ở monolith vì không chuyển dữ liệu (tự đánh giá năm 2025). | [[mercari-2025-nen-tang-cho-global-app]] |
| 2019 | 3. Quy mô lớn | Thanh toán trong microservices: state machine, idempotency, compensating transaction, reconciliation. | [[mercari-2019-giao-dich-thanh-toan]] |
| 2021 | 4. Điều chỉnh | SRE nhúng vào team sản phẩm: SLO/error budget cho service Item, Istio, chuyển monolith PHP từ GCE sang GKE (1% → 100%, xong 2/2022). | [[mercari-2022-embedded-sre]] |
| 2022 | 3. Quy mô lớn | Bài giới thiệu mô hình SRE nhúng: tách Platform (80%) khỏi SRE (20%), luân chuyển mỗi hai quý, đánh giá bằng khảo sát EM/TL. | [[mercari-2022-gioi-thieu-embedded-sre]] |
| 2022 | 3. Quy mô lớn | Giám sát pipeline log bảo mật (SOAR): Error Reporting, alert vắng event, tỉ lệ lỗi, backlog Pub/Sub; module Terraform. | [[mercari-2022-giam-sat-he-giam-sat]] |
| 2024 | 3. Quy mô lớn | ID toàn cầu: tài khoản mới ngoài monolith PHP + reconciler, kiểm soát theo vùng ở hai lớp, step-up AAL/IAL (bài 10/2025). | [[mercari-2025-global-identity-platform]] |
| 2025 | 3. Quy mô lớn | Quy trình bắt gói tin tự phục vụ trên Kubernetes: Ephemeral Container + quyền tạm qua Carrier, tcpdump -i any sau Istio mTLS. | [[mercari-2025-bat-goi-tin-kubernetes]] |
| 2025 | 3. Quy mô lớn | Turborepo remote cache chạy ngay trong job GitHub Actions (action nền hoặc sidecar); task −50%, job −30% ở repo module hoá tốt (bài 2026). | [[mercari-2026-turborepo-remote-cache]] |
| 2025 | 4. Điều chỉnh | Global App: nền tảng toàn cầu lai mở rộng/xây lại; modular monolith một binary, module bật/tắt để deploy tách, tầng phụ thuộc một chiều, 18 module; AlloyDB dùng chung cụm. | [[mercari-2025-ha-tang-global-app]] |
| 2025 | 3. Quy mô lớn | Đơn hàng: lifecycle theo mặt hàng, saga có điều phối (Magician của Merpay) với giao dịch bù. | [[mercari-2025-order-management-global]] |
| 2025 | 3. Quy mô lớn | Chọn DB: ma trận 11 tiêu chí + YCSB; AlloyDB làm DB chính, Spanner cho phần cần nhất quán toàn cầu. | [[mercari-2025-benchmark-database-global-app]] |
| 2026 | 3. Quy mô lớn | CI tự host trên GKE: ARC sang Kubernetes mode để cache image trên node; device plugin `runner-quota` sửa `OutOfPods` và autoscaler; pipeline nhanh hơn 30–40%. | [[mercari-2026-cache-ci-image-runner-tam]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[ci-va-build-quy-mo-lon]]
- [[giao-dich-phan-tan]]
- [[migration-khong-downtime]]
- [[mo-hinh-to-chuc-sre]]
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[tu-dong-hoa-van-hanh]]
- [[xac-thuc-va-phan-quyen]]
- [[xu-ly-su-co-va-on-call]]
