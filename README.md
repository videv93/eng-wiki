# Engineering Blog Wiki

Hệ thống của các công ty công nghệ **tiến hoá từ đơn giản đến phức tạp** như thế nào, kể lại theo trục thời gian từ engineering blog của chính họ.

**1715 bài nguồn · 174 công ty · 88 concept · 1999–2026.** Tất cả bằng tiếng Việt, giữ nguyên thuật ngữ kỹ thuật tiếng Anh. Mỗi nhận định đều dẫn về bài gốc.

## Bắt đầu trong 5 phút

1. Đọc [**Lộ trình tổng**](wiki/overview.md): 4 giai đoạn (Khởi đầu → Tăng trưởng → Quy mô lớn → Điều chỉnh), mỗi giai đoạn trỏ tới concept tương ứng.
2. Chọn **một concept** bạn đang gặp ở công việc (bảng bên dưới) và đọc mục "Diễn tiến theo thời gian": cùng một bài toán, các công ty giải ra sao qua từng năm.
3. Chọn **một công ty** và đọc mục "Mạch tiến hoá" + Timeline. Nên bắt đầu với [Discord](wiki/companies/discord.md) (MongoDB → Cassandra → ScyllaDB, cùng một bài toán qua 6 năm).
4. Cần chi tiết thì mở trang source: mỗi trang tóm tắt một bài theo Bối cảnh · Thay đổi chính · Vì sao · Bài học cho SWE, kèm link bài gốc.

Mục lục đầy đủ: [wiki/index.md](wiki/index.md).

## Ba cách đọc

| Bạn muốn… | Đọc theo | Bắt đầu từ |
|---|---|---|
| Hiểu bức tranh lớn: hệ thống lớn lên theo thứ tự nào | Giai đoạn | [overview.md](wiki/overview.md) |
| Giải một bài toán cụ thể (cache, shard, failover…) | Concept | Bảng concept bên dưới |
| Học từ câu chuyện của một công ty | Công ty | [index.md → Companies](wiki/index.md#companies) |

## 88 concept, xếp theo giai đoạn

Số trong ngoặc là số bài nguồn được dẫn trong trang.

**Giai đoạn 1–2: một database không còn đủ**
- [Sinh ID phân tán](wiki/concepts/sinh-id-phan-tan.md) (11)
- [Scale dọc trước khi scale ngang](wiki/concepts/scale-doc-truoc.md) (35)
- [Cache và invalidation](wiki/concepts/cache-va-invalidation.md) (116)
- [Sharding và tách database](wiki/concepts/sharding-va-tach-database.md) (78)
- [Chọn database theo workload](wiki/concepts/chon-database-theo-workload.md) (100)
- [Hot partition và thundering herd](wiki/concepts/hot-partition-va-thundering-herd.md) (107)

**Giai đoạn 3: nhiều service, nhiều team, nhiều vùng**
- Kiến trúc và tổ chức: [Monolith và microservices](wiki/concepts/monolith-va-microservices.md) (70) · [Nền tảng nội bộ cho service](wiki/concepts/nen-tang-noi-bo-cho-service.md) (157) · [Đổi ngôn ngữ và runtime](wiki/concepts/doi-ngon-ngu-va-runtime.md) (77) · [Chi phí hạ tầng, build vs buy](wiki/concepts/chi-phi-ha-tang.md) (194)
- Dữ liệu giữa các service: [Event-driven và message queue](wiki/concepts/event-driven-va-message-queue.md) (126) · [Distributed transaction](wiki/concepts/giao-dich-phan-tan.md) (44) · [Realtime và fan-out](wiki/concepts/realtime-va-fan-out.md) (75) · [Migration không downtime](wiki/concepts/migration-khong-downtime.md) (175)
- Độ tin cậy và vận hành: [Failover và replica](wiki/concepts/failover-va-replica.md) (107) · [Độ tin cậy và multi-region](wiki/concepts/do-tin-cay-va-multi-region.md) (127) · [Load shedding và backpressure](wiki/concepts/load-shedding-va-backpressure.md) (99) · [Deploy và release an toàn](wiki/concepts/deploy-va-release-an-toan.md) (119) · [Tự động hoá vận hành](wiki/concepts/tu-dong-hoa-van-hanh.md) (113) · [Incident và postmortem](wiki/concepts/su-co-va-postmortem.md) (112)

**Concept bổ sung (thêm từ đợt 41 trở đi, 68 concept, xếp theo tên):**
- [API design và GraphQL](wiki/concepts/api-design-va-graphql.md) (17)
- [API gateway và BFF](wiki/concepts/api-gateway-va-bff.md) (18)
- [Audit log và compliance](wiki/concepts/audit-log-va-compliance.md) (12)
- [Backup và restore](wiki/concepts/backup-va-restore.md) (16)
- [Batching và khấu hao round-trip](wiki/concepts/batching-va-round-trip.md) (56)
- [Bảo mật hạ tầng và quản lý secret](wiki/concepts/bao-mat-ha-tang-va-secret.md) (83)
- [CDC và lakehouse](wiki/concepts/cdc-va-lakehouse.md) (22)
- [CDN và edge](wiki/concepts/cdn-va-edge.md) (24)
- [DNS và network](wiki/concepts/dns-va-network.md) (32)
- [Transport protocol](wiki/concepts/transport-protocol.md) (28)
- [Timeout và tail latency](wiki/concepts/timeout-va-tail-latency.md) (28)
- [Cell-based và blast radius](wiki/concepts/cell-based-va-blast-radius.md) (8)
- [CI và build ở quy mô lớn](wiki/concepts/ci-va-build-quy-mo-lon.md) (93)
- [Cloud migration](wiki/concepts/cloud-migration.md) (11)
- [Coding agent trong engineering (migrate, viết lại, chạy song song, quyền hạn)](wiki/concepts/coding-agent-trong-engineering.md) (46)
- [Collaborative editing](wiki/concepts/collaborative-editing.md) (6)
- [Compression](wiki/concepts/compression.md) (10)
- [Connection pooling và database proxy](wiki/concepts/connection-pooling-va-database-proxy.md) (17)
- [Consensus và consistency](wiki/concepts/consensus-va-consistency.md) (23)
- [Counter và aggregation gần đúng](wiki/concepts/counter-va-aggregation-gan-dung.md) (11)
- [Cron và scheduling định kỳ](wiki/concepts/cron-va-scheduling.md) (7)
- [Data modelling theo access pattern](wiki/concepts/mo-hinh-hoa-du-lieu.md) (19)
- [Data placement và locality](wiki/concepts/data-placement-va-locality.md) (10)
- [Data quality và data catalog](wiki/concepts/data-quality-va-catalog.md) (17)
- [Data retention và xoá dữ liệu](wiki/concepts/data-retention-va-xoa-du-lieu.md) (15)
- [Deprecation và technical debt](wiki/concepts/deprecation-va-technical-debt.md) (12)
- [Embedded database và local-first](wiki/concepts/embedded-database-va-local-first.md) (8)
- [Event sourcing và CQRS](wiki/concepts/event-sourcing-va-cqrs.md) (8)
- [Feature flag và dynamic config](wiki/concepts/feature-flag-va-dynamic-config.md) (14)
- [Geospatial: index không gian và vị trí realtime](wiki/concepts/geospatial.md) (7)
- [Hardware failure và data corruption](wiki/concepts/hardware-failure-va-data-corruption.md) (13)
- [Hạ tầng nghiên cứu định lượng (dữ liệu thị trường, feature, backtest)](wiki/concepts/nghien-cuu-dinh-luong-va-backtest.md) (19)
- [Hạ tầng phục vụ LLM inference](wiki/concepts/ha-tang-llm-inference.md) (23)
- [Hạ tầng tìm kiếm](wiki/concepts/ha-tang-tim-kiem.md) (51)
- [Hệ thống low latency](wiki/concepts/he-thong-do-tre-thap.md) (39)
- [Idempotency và dedup](wiki/concepts/idempotency-va-dedup.md) (18)
- [Job queue và workflow](wiki/concepts/job-queue-va-workflow.md) (17)
- [Key-value store và wide-column](wiki/concepts/key-value-store.md) (24)
- [Kiến trúc frontend](wiki/concepts/kien-truc-frontend.md) (120)
- [Kiểm thử độ tin cậy (chaos, fault injection, mô phỏng tất định)](wiki/concepts/kiem-thu-do-tin-cay.md) (77)
- [Ledger và đối soát tiền](wiki/concepts/ledger-va-doi-soat-tien.md) (13)
- [Load test và kiểm chứng capacity](wiki/concepts/load-test-va-capacity.md) (44)
- [Multi-tenancy và cô lập tenant](wiki/concepts/multi-tenancy-va-co-lap-tenant.md) (61)
- [Mã hoá đầu cuối và hệ thống mà server không được đọc](wiki/concepts/ma-hoa-dau-cuoi-va-quyen-rieng-tu.md) (31)
- [Mô hình tổ chức SRE](wiki/concepts/mo-hinh-to-chuc-sre.md) (6)
- [Notification platform (push, email, thông báo trong app)](wiki/concepts/notification-platform.md) (11)
- [Nền tảng ML (feature, training, serving, giám sát model)](wiki/concepts/nen-tang-ml.md) (96)
- [Object storage và file system phân tán](wiki/concepts/object-storage-va-file-system.md) (29)
- [Observability và monitoring](wiki/concepts/observability-va-monitoring.md) (131)
- [OLAP và query engine](wiki/concepts/olap-va-query-engine.md) (25)
- [Order, inventory và giữ chỗ](wiki/concepts/order-inventory-va-reservation.md) (10)
- [Pipeline dữ liệu và analytics](wiki/concepts/pipeline-du-lieu-va-analytics.md) (134)
- [Query planner và hiệu năng truy vấn](wiki/concepts/query-planner-va-hieu-nang-truy-van.md) (32)
- [Quản lý fleet và migrate code hàng loạt](wiki/concepts/quan-ly-fleet-va-migrate-code.md) (57)
- [RPC và schema evolution](wiki/concepts/rpc-va-schema-evolution.md) (18)
- [Service mesh và load balancing](wiki/concepts/service-mesh-va-load-balancing.md) (25)
- [Storage engine và compaction](wiki/concepts/storage-engine.md) (16)
- [Stream processing](wiki/concepts/stream-processing.md) (40)
- [Supply chain và vá lỗ hổng](wiki/concepts/supply-chain-va-lo-hong.md) (9)
- [Thử nghiệm A/B và nền tảng experimentation](wiki/concepts/thu-nghiem-ab-va-experimentation.md) (30)
- [Time series storage](wiki/concepts/time-series-storage.md) (12)
- [Tracing phân tán và log theo request](wiki/concepts/tracing-phan-tan.md) (20)
- [Tách compute khỏi storage](wiki/concepts/tach-compute-va-storage.md) (44)
- [Vector search và index ANN](wiki/concepts/vector-search-va-index-ann.md) (23)
- [Webhook và giao event ra ngoài](wiki/concepts/webhook-va-event-delivery.md) (5)
- [Xác thực và phân quyền (authn/authz)](wiki/concepts/xac-thuc-va-phan-quyen.md) (50)
- [Xử lý incident và on-call](wiki/concepts/xu-ly-su-co-va-on-call.md) (45)
- [Đồng hồ và thời gian trong hệ phân tán](wiki/concepts/dong-ho-va-thoi-gian.md) (10)

**Giai đoạn 4: điều chỉnh.** Không có concept riêng; xem cuối [overview.md](wiki/overview.md): Segment gom microservice về một, Uber gom 2.200 service thành 70 domain, Discord bỏ Cassandra, Twitter và Etsy thay sharding tự xây bằng Vitess.

### Lộ trình gợi ý theo mục đích
- **Chuẩn bị system design:** sinh ID → cache → sharding → hot partition → realtime/fan-out → event-driven → distributed transaction.
- **Làm SRE / vận hành:** failover → multi-region → load shedding → deploy an toàn → tự động hoá → postmortem.
- **Tech lead quyết định kiến trúc:** monolith vs microservices → nền tảng nội bộ → đổi ngôn ngữ → chi phí hạ tầng → migration không downtime.

## Công ty có câu chuyện dài

[Discord](wiki/companies/discord.md) · [Twitter](wiki/companies/twitter.md) · [Uber](wiki/companies/uber.md) · [Instagram](wiki/companies/instagram.md) · [Shopify](wiki/companies/shopify.md) · [Grab](wiki/companies/grab.md) · [Figma](wiki/companies/figma.md) · [Slack](wiki/companies/slack.md) · [GitHub](wiki/companies/github.md)

## Đọc bằng gì

- **Obsidian (khuyên dùng):** mở thư mục repo làm vault. Wikilink `[[slug]]` bấm được, có graph view và backlink.
- **Trên GitHub:** link trong README này bấm được, nhưng wikilink `[[slug]]` bên trong các trang **không** thành link. Slug chính là tên file: nhấn `t` trong repo rồi gõ slug để mở (ví dụ `discord-2017-billions-messages`).
- **Hỏi đáp với Claude Code:** `cd` vào repo rồi đặt câu hỏi; `CLAUDE.md` mô tả cách tra wiki và dẫn nguồn.

Quy ước khi đọc: slug nguồn có dạng `<công-ty>-<năm>-<mô-tả>`; số liệu luôn kèm năm; ý kiến riêng của một công ty được ghi "theo X"; chỗ các nguồn mâu thuẫn nằm ở mục "Câu hỏi mở" cuối mỗi concept.

## Bảo trì wiki

Schema và quy trình (ingest · query · lint) ở [CLAUDE.md](CLAUDE.md); hiện trạng và việc tiếp theo ở [HANDOFF.md](HANDOFF.md).

- Lấy toàn văn: `python3 -m venv .venv && .venv/bin/pip install trafilatura openpyxl && .venv/bin/python tools/crawl.py <file.xlsx> --sheet "Bài chọn lọc"` (macOS chặn `pip install` toàn hệ thống). Tải lại vài bài: `--only slug1,slug2 --force`.
- Bài lẻ ngoài sheet (phần tiếp của series, công ty chưa có trang): `.venv/bin/python tools/fetch_urls.py items.json` (có curl dự phòng và tự bỏ phần trafilatura trích lặp hai lần).
- `tools/build_sources.py` chỉ dùng khởi tạo lần đầu (ghi đè raw/ và wiki/); đã có khoá `--force`.
- Bài mới từ "Roadmap đọc": thêm `url → slug` vào `tools/mapping.json` (`url_slug`) rồi `crawl.py --sheet "Roadmap đọc" --mapped`.
- Sau mỗi lần ingest: trang company sinh bằng `python3 tools/build_companies.py`; index + lint link bằng `python3 tools/build_index.py`.
- Thuật ngữ kỹ thuật giữ tiếng Anh (ví dụ không dịch "queue" sang tiếng Việt): kiểm bằng `python3 tools/check_terms.py` trước khi commit; danh sách ở `tools/glossary.yml`.

## License

Mã nguồn (`tools/`), nội dung wiki (`wiki/`) và tài liệu của repo: [MIT](LICENSE).

**Ngoại lệ:** `raw/` chứa nội dung trích/crawl từ engineering blog của các công ty; bản quyền thuộc tác giả gốc, **không** nằm trong phạm vi MIT. Link bài gốc ghi trong frontmatter `url` của từng trang `wiki/sources/`.
