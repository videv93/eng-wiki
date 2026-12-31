---
type: "company"
name: "Mercari"
years: "2019–2026"
sources: 25
---
# Mercari

## Mạch tiến hoá
PaymentService của Merpay (2019) giữ nhất quán thanh toán qua nhiều service bằng cách tự làm ở application layer: chia pha + state machine, idempotency key bắt buộc, bù trừ kiểu TCC, đối soát và fault injection [[mercari-2019-giao-dich-thanh-toan]]. Ba năm sau, monolith PHP còn lại vẫn chạy trên GCE trong khi microservice chạy GKE; một SRE nhúng vào team chuyển nó sang GKE theo phần trăm traffic, xong 2/2022, và đưa SLO thành điều kiện release cho service Item [[mercari-2022-embedded-sre]]. Bài giới thiệu đi kèm (2/2022) giải thích mô hình từ góc nhìn quản lý: SRE tách khỏi Platform, nhúng tạm thời rồi luân chuyển mỗi hai quý, mục tiêu là team tự vận hành được khi SRE rời đi [[mercari-2022-gioi-thieu-embedded-sre]]. Năm 2026, team Platform làm CI nhanh hơn 30–40% bằng cách để image cache trên node và dùng một tài nguyên giả (device plugin) để scheduler và autoscaler hiểu ràng buộc của runner [[mercari-2026-cache-ci-image-runner-tam]]. Cùng năm 2022, team Security giám sát chính pipeline log của mình bằng alert vắng event và module Terraform trong template service [[mercari-2022-giam-sat-he-giam-sat]]. Cũng ở nền tảng, đội Network viết quy trình bắt gói tin cho developer tự làm [[mercari-2025-bat-goi-tin-kubernetes]], và đội Web Platform chạy remote cache Turborepo ngay trong job CI [[mercari-2026-turborepo-remote-cache]]. Năm 2025, series Global App kể lại cả chặng đường: monolith được tách theo strangler pattern nhưng lõi giao dịch và vận chuyển ở lại vì dữ liệu không được chuyển, microservices nhiều và khác nhau làm chi phí vận hành cao [[mercari-2025-nen-tang-cho-global-app]]; nền tảng toàn cầu mới vì thế là modular monolith tách deploy được [[mercari-2025-ha-tang-global-app]], với đơn hàng chạy bằng saga [[mercari-2025-order-management-global]], AlloyDB chọn qua benchmark [[mercari-2025-benchmark-database-global-app]] và nền tảng ID được mở rộng thay vì xây lại [[mercari-2025-global-identity-platform]]. Phần còn lại của series cho thấy cùng một mẫu ở mọi lớp: dùng lại nền móng chứ không dùng lại tính năng. Client web, iOS, Android gộp vào repo của app Nhật thành monorepo có ranh giới module [[mercari-2025-ios-monorepo]] [[mercari-2025-chien-luoc-android-global]] [[mercari-2025-i18n-web-monorepo]], nói chuyện qua một BFF chung thay cho hơn 20 fetch mỗi trang của web Nhật [[mercari-2025-global-web-app]] [[mercari-2025-data-fetching-web]]; search chọn dịch vụ managed để ra nhanh kèm kế hoạch quay về Elasticsearch [[mercari-2025-search-backend-global-app]]; dịch bằng LLM giảm chi phí 100 lần qua bốn lần đổi model, mỗi lần một A/B test [[mercari-2025-dich-noi-dung-nguoi-dung]]. Với modular monolith, tính nhất quán giữa module được giữ bằng một đội readability đứng ngoài đường merge [[mercari-2025-readability-modular-monolith]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2017 | 3. Quy mô lớn | Monolith → microservices theo strangler pattern, hơn 100 service lên cloud; lõi giao dịch, vận chuyển vẫn ở monolith vì không chuyển dữ liệu (tự đánh giá năm 2025). | [[mercari-2025-nen-tang-cho-global-app]] |
| 2019 | 3. Quy mô lớn | Thanh toán trong microservices: state machine, idempotency, compensating transaction, reconciliation. | [[mercari-2019-giao-dich-thanh-toan]] |
| 2021 | 4. Điều chỉnh | SRE nhúng vào team sản phẩm: SLO/error budget cho service Item, Istio, chuyển monolith PHP từ GCE sang GKE (1% → 100%, xong 2/2022). | [[mercari-2022-embedded-sre]] |
| 2022 | 3. Quy mô lớn | Bài giới thiệu mô hình SRE nhúng: tách Platform (80%) khỏi SRE (20%), luân chuyển mỗi hai quý, đánh giá bằng khảo sát EM/TL. | [[mercari-2022-gioi-thieu-embedded-sre]] |
| 2022 | 3. Quy mô lớn | Giám sát pipeline log bảo mật (SOAR): Error Reporting, alert vắng event, tỉ lệ lỗi, backlog Pub/Sub; module Terraform. | [[mercari-2022-giam-sat-he-giam-sat]] |
| 2023 | 3. Quy mô lớn | Dịch nội dung người dùng: DeepL → GPT-3.5 → GPT-4o mini → Gemini, chi phí ÷100 trong hai năm; đổi model không A/B làm tăng latency (bài 10/2025). | [[mercari-2025-dich-noi-dung-nguoi-dung]] |
| 2024 | 3. Quy mô lớn | ID toàn cầu: tài khoản mới ngoài monolith PHP + reconciler, kiểm soát theo vùng ở hai lớp, step-up AAL/IAL (bài 10/2025). | [[mercari-2025-global-identity-platform]] |
| 2024 | 4. Điều chỉnh | Web: dùng lại web Nhật cho Đài Loan/Hồng Kông (2024) → app mới Next.js App Router/RSC, BFF chung ConnectRPC, subdomain theo vùng (bài 10/2025). | [[mercari-2025-global-web-app]] |
| 2025 | 3. Quy mô lớn | Quy trình bắt gói tin tự phục vụ trên Kubernetes: Ephemeral Container + quyền tạm qua Carrier, tcpdump -i any sau Istio mTLS. | [[mercari-2025-bat-goi-tin-kubernetes]] |
| 2025 | 3. Quy mô lớn | Turborepo remote cache chạy ngay trong job GitHub Actions (action nền hoặc sidecar); task −50%, job −30% ở repo module hoá tốt (bài 2026). | [[mercari-2026-turborepo-remote-cache]] |
| 2025 | 4. Điều chỉnh | Global App: nền tảng toàn cầu lai mở rộng/xây lại; modular monolith một binary, module bật/tắt để deploy tách, tầng phụ thuộc một chiều, 18 module; AlloyDB dùng chung cluster. | [[mercari-2025-ha-tang-global-app]] |
| 2025 | 3. Quy mô lớn | Đơn hàng: lifecycle theo mặt hàng, saga có điều phối (Magician của Merpay) với giao dịch bù. | [[mercari-2025-order-management-global]] |
| 2025 | 3. Quy mô lớn | Chọn DB: ma trận 11 tiêu chí + YCSB; AlloyDB làm DB chính, Spanner cho phần cần nhất quán toàn cầu. | [[mercari-2025-benchmark-database-global-app]] |
| 2025 | 3. Quy mô lớn | Search Global App: VAIS:C managed để ra nhanh, chuyển Elasticsearch khi traffic lớn; backend có plugin, tách trừu tượng engine; lớp tính năng dùng lại trên EaaS. | [[mercari-2025-search-backend-global-app]] |
| 2025 | 3. Quy mô lớn | Sync sản phẩm B2C từ Shops: live sync qua Pub/Sub + backfill từ BigQuery, Sync Tracker chống trùng/sai thứ tự, phát hành từ một shop. | [[mercari-2025-tich-hop-san-pham-b2c]] |
| 2025 | 3. Quy mô lớn | Web monorepo pnpm + Turborepo, tầng app/feature/domain/core, i18n theo module qua import context và bundler alias. | [[mercari-2025-i18n-web-monorepo]] |
| 2025 | 3. Quy mô lớn | Web: Data Access Layer duy nhất gọi BFF, interceptor cho request id/auth/locale, một lời gọi mỗi màn hình (bài 11/2025). | [[mercari-2025-data-fetching-web]] |
| 2025 | 3. Quy mô lớn | iOS: repo app Nhật thành monorepo nhiều sản phẩm trên Bazel (hơn 900 module), không dùng lại module tính năng. | [[mercari-2025-ios-monorepo]] |
| 2025 | 3. Quy mô lớn | Android: native thay cross-platform vì dùng lại nền móng, monorepo kiểm phụ thuộc trên CI, một build toàn cầu + remote config (bài 11/2025). | [[mercari-2025-chien-luoc-android-global]] |
| 2025 | 3. Quy mô lớn | Mobile release train hằng tuần: trunk-based + feature flag, nộp Apple review song song với kiểm chứng, phased release. | [[mercari-2025-cap-nhat-mobile-nhanh]] |
| 2025 | 3. Quy mô lớn | E2E test bằng go test: pool server, mỗi test một logical DB trên AlloyDB Omni, coverage server, chạy trong Pod bằng go test -c. | [[mercari-2025-e2e-test-bang-go-test]] |
| 2025 | 3. Quy mô lớn | Đội readability cho modular monolith: review sau, phân loại PR bằng Claude; feature flag lấy một lần ở BFF, truyền qua gRPC metadata. | [[mercari-2025-readability-modular-monolith]] |
| 2025 | 3. Quy mô lớn | Migrate đơn hàng từ hệ cũ bằng Claude Code: hỏi có cấu trúc, escape hatch chống bịa; một luồng upsert idempotent cho live sync và backfill. | [[mercari-2025-migrate-don-hang-voi-claude-code]] |
| 2025 | 3. Quy mô lớn | AGENTS.md làm nguồn ngữ cảnh chung cho mọi công cụ agent trong web monorepo, tài liệu tự cập nhật theo PR. | [[mercari-2025-agent-trong-web-monorepo]] |
| 2026 | 3. Quy mô lớn | CI tự host trên GKE: ARC sang Kubernetes mode để cache image trên node; device plugin `runner-quota` sửa `OutOfPods` và autoscaler; pipeline nhanh hơn 30–40%. | [[mercari-2026-cache-ci-image-runner-tam]] |

## Concept liên quan
- [[batching-va-round-trip]]
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[chon-database-theo-workload]]
- [[ci-va-build-quy-mo-lon]]
- [[coding-agent-trong-engineering]]
- [[deploy-va-release-an-toan]]
- [[event-driven-va-message-queue]]
- [[giao-dich-phan-tan]]
- [[ha-tang-llm-inference]]
- [[ha-tang-tim-kiem]]
- [[idempotency-va-dedup]]
- [[kiem-thu-do-tin-cay]]
- [[kien-truc-frontend]]
- [[ledger-va-doi-soat-tien]]
- [[migration-khong-downtime]]
- [[mo-hinh-to-chuc-sre]]
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[order-inventory-va-reservation]]
- [[thu-nghiem-ab-va-experimentation]]
- [[tu-dong-hoa-van-hanh]]
- [[xac-thuc-va-phan-quyen]]
- [[xu-ly-su-co-va-on-call]]
