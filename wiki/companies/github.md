---
type: "company"
name: "GitHub"
years: "2015–2026"
sources: 19
---
# GitHub

## Mạch tiến hoá
Rails + một MySQL; sau đó tách vài tính năng, thêm replica, ProxySQL; nhưng lõi vẫn là cluster `mysql1` được scale dọc liên tục. Từ 2019 họ **tách ảo** bằng schema domain + linter rồi dời vật lý bằng Vitess hoặc write-cutover tự viết; tải mỗi host giảm một nửa [[github-2021-partitioning-mysql]]. Song song, số developer gấp đôi làm quy trình deploy qua chatops vỡ, nên họ chuyển sang deploy tự động nhiều tầng canary [[github-2021-cai-thien-deploy]]. Hai bài cho thấy hai trục scale: dữ liệu và tổ chức. Năm 2026, bản tự host GitHub Enterprise Server bỏ cluster Elasticsearch trải qua primary và replica (gây khoá khi bảo trì) để dùng Cross Cluster Replication [[github-2026-search-ha-ghes]]. Cuối 2026, GitHub bắt đầu làm lại chính hạ tầng Git (Spokes) vì tải từ agent: tách durable layer khỏi read serving layer để ghi và đọc scale độc lập [[github-2026-git-cho-agent]]. Ở quy mô nhỏ hơn, năm 2023 search của GitHub Docs rời index trong bộ nhớ tiến trình sang Elasticsearch khi nhân 8 ngôn ngữ × 5 phiên bản [[github-2023-docs-search]]. Năm 2024, data residency được làm như một target deploy thêm của cùng code, chỉ merge khi mọi target thành công [[github-2024-data-residency]]. Ở khâu ship, cách gom PR thành "train" từ 2016 được thay bằng merge queue trong 2021–2023, tính năng sau đó bán cho khách [[github-2024-merge-queue]]. Năm 2024, chuẩn availability/security được áp qua scorecard đọc metadata tier và ownership nằm trong repo mỗi service [[github-2024-engineering-fundamentals]]. Phía client, SDK JavaScript chính thức được tách từ một package cộng đồng nguyên khối thành core + plugin, định nghĩa endpoint sinh tự động từ tài liệu API (2017–2020) [[github-2020-javascript-sdk-48k-dong]]. Bài 2023 kể giai đoạn đầu của Copilot: chọn context cho prompt theo cách developer tự tra (file path, tab đang mở) là thay đổi đem lại nhiều nhất [[github-2023-llm-sau-copilot]]. Năm 2021 GitHub kể cách ship sau feature flag và cách chọn đối tượng để bật [[github-2021-feature-flag]]. Cuối 2015, GitHub thay phần merge bằng cách chạy song song hai bản với Scientist [[github-2015-scientist-merge]]. Năm 2017, freno gom việc đo replication lag về một dịch vụ chung [[github-2017-freno-throttle]]. Năm 2018, failover MySQL chuyển từ VIP và DNS sang orchestrator, Consul và proxy [[github-2018-mysql-ha]]. Rate limiter của API chuyển sang Redis, lộ ra hai lỗi về expiry và đồng hồ [[github-2021-rate-limiter-redis]]. Tháng 2/2020, bốn incident quanh cluster MySQL gốc thúc đẩy việc tách database [[github-2020-su-co-mysql1]]. Năm 2018, GitHub công bố GLB Director, load balancer cho phép nhiều server chung một IP mà không giữ state kết nối [[github-2018-glb-director]]. Về network, năm 2017 GitHub dựng lại DNS nội bộ để không phụ thuộc gì bên ngoài [[github-2017-dns-infrastructure]], và năm 2019 lần một lỗi latency từ HTTP xuống tận kernel [[github-2019-network-stalls-kubernetes]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| trước 2011 ("hơn 10 năm trước") | 1. Khởi đầu | Ruby on Rails + một MySQL chứa phần lớn dữ liệu. | [[github-2021-partitioning-mysql]] |
| 2015 | 3. Quy mô lớn | Thay code merge bằng libgit2; Scientist so hai bản trên hàng chục triệu merge. | [[github-2015-scientist-merge]] |
| 2016 | 3. Quy mô lớn | Deploy trước merge bằng "train" gom tới 15 PR, hay trật bánh, có lần chờ hơn 8 giờ (bài 2024). | [[github-2024-merge-queue]] |
| 2017 | 4. Điều chỉnh | SDK @octokit/rest: định nghĩa endpoint sinh từ tài liệu mỗi đêm, tách core + plugin, v17 còn 10 dòng (2017–2020, bài 4/2020). | [[github-2020-javascript-sdk-48k-dong]] |
| 2017 | 3. Quy mô lớn | freno: dịch vụ throttle chung cho mọi job ghi lớn vào MySQL. | [[github-2017-freno-throttle]] |
| 2017 | 3. Quy mô lớn | DNS nội bộ ba lớp: cache, edge, authority. | [[github-2017-dns-infrastructure]] |
| 2018 | 3. Quy mô lớn | Failover MySQL qua orchestrator/raft, Consul và GLB thay cho VIP và DNS; thường 10–13 giây. | [[github-2018-mysql-ha]] |
| 2018 | 3. Quy mô lớn | GLB Director: L4 load balancer không giữ state, open source. | [[github-2018-glb-director]] |
| 2019 | 3. Quy mô lớn | `mysql1` 950K query/giây; bắt đầu schema domain, query/transaction linter. | [[github-2021-partitioning-mysql]] |
| 2019 | 3. Quy mô lớn | Network trên Kubernetes kẹt hơn 100 ms, do cAdvisor. | [[github-2019-network-stalls-kubernetes]] |
| 2020 | 3. Quy mô lớn | Developer gấp đôi làm chatops vỡ; deploy dạng state machine: canary 2% → 20% → 100%, gate 5 phút. | [[github-2021-cai-thien-deploy]] |
| 2020 | 4. Điều chỉnh | Bốn incident quanh cluster `mysql1`; tách bảng `abilities` bằng Vitess, tải master giảm 20%. | [[github-2020-su-co-mysql1]] |
| 2021 | 3. Quy mô lớn | Dời 130 bảng bận nhất sang cluster riêng (write-cutover vài chục ms); tải mỗi host giảm 50%. | [[github-2021-partitioning-mysql]] |
| 2021 | 3. Quy mô lớn | Merge queue: gom nhóm động, tự loại PR xung đột; chuyển dần 2021–2023; 2.500 PR/tháng, thời gian chờ −33% (bài 2024). | [[github-2024-merge-queue]] |
| 2021 | 3. Quy mô lớn | Copilot từ GPT-3 tới Codex: prompt là pseudo-document dựng từ context IDE (file path thay cho dòng ghi ngôn ngữ, đoạn giống từ các tab đang mở), thêm fine-tuning (bài phỏng vấn 5/2023). | [[github-2023-llm-sau-copilot]] |
| 2021 | 3. Quy mô lớn | Merge code sau feature flag, CI chạy cả build tắt và bật hết flag; bật theo repository khi đổi cách lưu dữ liệu. | [[github-2021-feature-flag]] |
| 2021 | 3. Quy mô lớn | Rate limiter của API từ Memcached sang Redis shard và replica, viết bằng Lua. | [[github-2021-rate-limiter-redis]] |
| 2023 | 2. Tăng trưởng | Search của GitHub Docs: từ index trong bộ nhớ Node.js sang Elasticsearch; một query với ma trận boost và độ phổ biến. | [[github-2023-docs-search]] |
| 2024 | 3. Quy mô lớn | Data residency (EU): mở rộng Enterprise Cloud trên Azure, thêm target vào pipeline deploy then merge, pipeline sinh tự động cho hơn 100 service. | [[github-2024-data-residency]] |
| 2024 | 3. Quy mô lớn | Chương trình Fundamentals: tier và chủ sở hữu trong YAML của service, scorecard tự áp yêu cầu theo tier và mở issue có SLA. | [[github-2024-engineering-fundamentals]] |
| 2026 | 4. Điều chỉnh | Search HA cho GitHub Enterprise Server: bỏ cluster Elasticsearch trải hai node, dùng cluster một node + Cross Cluster Replication. | [[github-2026-search-ha-ghes]] |
| 2026 | 4. Điều chỉnh | Làm lại hạ tầng Git cho tải agent: tách độ bền (Azure Blob) khỏi năng lực đọc (worker có cache), thu nhỏ critical path của push; ghi tới 35 lần (benchmark nội bộ). | [[github-2026-git-cho-agent]] |

## Concept liên quan
- [[chon-database-theo-workload]]
- [[ci-va-build-quy-mo-lon]]
- [[coding-agent-trong-engineering]]
- [[connection-pooling-va-database-proxy]]
- [[deploy-va-release-an-toan]]
- [[deprecation-va-technical-debt]]
- [[dns-va-network]]
- [[do-tin-cay-va-multi-region]]
- [[failover-va-replica]]
- [[feature-flag-va-dynamic-config]]
- [[ha-tang-tim-kiem]]
- [[hot-partition-va-thundering-herd]]
- [[kien-truc-frontend]]
- [[load-shedding-va-backpressure]]
- [[migration-khong-downtime]]
- [[mo-hinh-to-chuc-sre]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[scale-doc-truoc]]
- [[service-mesh-va-load-balancing]]
- [[sharding-va-tach-database]]
- [[su-co-va-postmortem]]
- [[tach-compute-va-storage]]
- [[timeout-va-tail-latency]]
