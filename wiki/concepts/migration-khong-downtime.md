---
type: concept
name: Migration không downtime
sources: [netflix-2016-cloud-migration, dropbox-2016-magic-pocket, grab-2016-rails-sang-go, discord-2017-billions-messages, slack-2020-vitess, github-2021-partitioning-mysql, figma-2023-db-growing-pains, figma-2024-horizontal-sharding, discord-2023-trillions-messages, slack-2018-workspace-preferences-eav, twitter-2022-exabyte-len-gcp, stackoverflow-2023-teams-len-azure, grab-2024-migrate-streaming, shopify-2026-redis-sang-mysql, meta-2014-mysql-gtid, gocardless-2015-postgres-migration-khong-downtime, gocardless-2017-incident-postgres, etsy-2026-sharding-sang-vitess, hotstar-2020-ec2-sang-container, zalando-2021-parallel-run, quora-2021-hbase-sang-myrocks, wix-2021-3-cach-migrate-db, monzo-2022-argo-rollouts, cloudflare-2024-migrate-dns-db, soundcloud-2021-value-added-services, allegro-2016-chuyen-data-center-dc5, linkedin-2018-search-federation, meta-2026-migrate-data-ingestion, twilio-2014-thay-data-pipeline, eleme-2020-tien-hoa-he-thong-giao-dich, zomato-2016-feed-redis-sang-cassandra, notion-2021-shard-postgres, reddit-2020-chuyen-sang-kubernetes, zalando-2026-chuyen-sang-flink, eleme-2020-giao-dich-phan-2, vitess-2022-cut-over-online-ddl, uber-2025-compute-len-kubernetes, triggerdev-2026-nang-cap-db-56tb, yelp-2022-kafka-on-paasta-phan-2, line-2026-e2ee-kafka, cloudflare-2025-workers-kv-thiet-ke-lai, gocardless-2020-postgres-migration-rails, instacart-2020-logical-replica-tu-snapshot, github-2026-search-ha-ghes, atlassian-2026-opensearch-aosc, upstash-2026-qstash-tin-cay, neon-2024-database-per-user, capitalone-2021-dynamodb-resiliency, line-2026-flava-dbaas, coinbase-2026-temporal-cloud]
---
# Migration không downtime

## Bài toán
Hệ thống đang chạy thật (gọi xe, chat, thiết kế) không được dừng, nhưng phải đổi ngôn ngữ, database hoặc hạ tầng bên dưới.

## Diễn tiến theo thời gian
- **2008→2016 · Netflix:** 7 năm từ data center lên AWS, xây lại cho cloud chứ không chuyển nguyên trạng. Billing và dữ liệu cá nhân đi sau cùng. [[netflix-2016-cloud-migration]]
- **2013→2015 · Dropbox:** prototype → **dark launch** (8/2014, mirror giữa hai vùng, giữ backup thêm 6 tháng) → phục vụ in-house (2/2015) → 90% dữ liệu (10/2015), không mất dữ liệu. [[dropbox-2016-magic-pocket]]
- **2014 · Facebook:** kế hoạch bật GTID chính thức đòi tắt cả replica set; họ sửa MySQL để nâng cấp từng replica → promote → nâng cấp primary cũ, chạy trên hàng trăm replica set cùng lúc. [[meta-2014-mysql-gtid]]
- **2014→2015 · Allegro:** dời khoảng 2.000 thiết bị và khoảng 250 service từ DC2 sang DC5 trong 6 tháng với hạn chót cứng. Giữ redundancy ở mọi bước, 30 chuyến xe, thiết bị tới hôm trước thì hôm sau chạy; tắt mạng DC2 lúc 01:00 ngày 20/4/2015 mà không service nào lỗi. [[allegro-2016-chuyen-data-center-dc5]]
- **2014 · Twilio:** **Shadow proxy** (gửi cùng request tới bản cũ và mới, chỉ trả kết quả bản cũ) chạy khoảng một tháng, cộng **account flag** để bật dần theo khách. Khi tách shard, hai master tạm sinh ID lẻ/chẵn để không trùng `AUTO_INCREMENT`. [[twilio-2014-thay-data-pipeline]]
- **2015 · GoCardless:** schema migration cũng là migration: hàng đợi khoá biến một lệnh nhanh thành 15 giây downtime. [[gocardless-2015-postgres-migration-khong-downtime]]
- **2015→2018 · LinkedIn:** gộp hai mid-tier search/typeahead về một, theo từng đợt (workflow → typeahead → search). Dùng **thư viện parity check** so kết quả cũ/mới trước A/B test (95% trùng khớp), ramp 5% member, không sự cố. [[linkedin-2018-search-federation]]
- **2015→2016 · Ele.me:** tách monolith Python Zeus qua sáu bước, mỗi bước một tháng: module trong repo chung → **proxy ở API cũ + service registry điều khiển lượng traffic** → tách repo (`git filter-branch`) → tách config → deploy riêng. Nửa năm, không sự cố. [[eleme-2020-tien-hoa-he-thong-giao-dich]]
- **2015→2016 · Ele.me (shard đơn hàng):** order ID mới → ghi kép DB + cache, đọc cũ và so sánh → sửa SQL → đọc mới → chuyển. Trước Tết còn archive chỉ giữ đơn 15 ngày để qua cao điểm. [[eleme-2020-giao-dich-phan-2]]
- **2016 · Grab:** **shadow traffic**: Rails gửi bản sao request + response sang Go để so sánh. Lệnh ghi được mock ở tầng DAO để không ghi đôi. Tăng dần theo RPS chứ không theo %. Đổi DNS sau cùng. [[grab-2016-rails-sang-go]]
- **2016 · Discord:** **đọc/ghi kép** MongoDB + Cassandra (dark launch), lộ ra bug eventual consistency; bỏ MongoDB trong một tuần. [[discord-2017-billions-messages]]
- **2016 · Zomato:** feed Redis → Cassandra: ghi kép, hai phiên bản đọc khác nhau; lần đầu ghi chỉ đạt 1.500 lượt/s nên **rollback trong vài giờ**, sửa (EBS → ổ cục bộ) rồi làm lại; migrate 60 triệu key trong 14 giờ. [[zomato-2016-feed-redis-sang-cassandra]]
- **2017→2020 · Slack:** prototype end-to-end trên một tính năng nhỏ, với backfill + ghi kép + **đọc kép có diff**. Sau 3 năm đạt 99% traffic; về sau đổi từ migrate từng bảng sang migrate cả shard. [[slack-2020-vitess]]
- **2017 · GoCardless:** sau sự cố, dựng cluster mới và chuyển bằng **PgBouncer tạm dừng query** → promote → chuyển VIP → cho chạy tiếp; tập dượt nhiều tuần. [[gocardless-2017-incident-postgres]]
- **2018 · Slack:** tách JSON blob tuỳ chọn workspace sang bảng EAV: ghi kép + backfill → "dark mode" (đọc kép, so sánh, vẫn trả dữ liệu cũ; lộ cả bug có sẵn) → "light mode" bật dần bằng feature flag. [[slack-2018-workspace-preferences-eav]]
- **2018→2026 · Etsy:** thay tầng sharding tự xây bằng Vitess **mà không dời dữ liệu**: vindex lai (ID cũ tra SQLite, ID mới dùng hash), chuyển từng bảng theo % traffic; 27 bảng dính transaction phải chuyển cùng lúc. Mất 5 năm, ~2.500 PR. [[etsy-2026-sharding-sang-vitess]]
- **2018→2019 · Disney Hotstar:** chuyển 40–50 ứng dụng lõi từ EC2 sang Kubernetes giữa hai mùa giải; phải stress test lại từng ứng dụng trong môi trường mới. [[hotstar-2020-ec2-sang-container]]
- **2019→2021 · GitHub:** tách ảo bằng linter, rồi dời vật lý bằng hai công cụ độc lập (Vitess và write-cutover tự viết). Cutover chỉ mất vài chục mili giây: read-only → đợi GTID → đổi routing ProxySQL. 130 bảng được dời một lần. [[github-2021-partitioning-mysql]]
- **2019→2022 · Twitter:** đưa dữ liệu phân tích từ HDFS lên BigQuery; từ "mỗi team tự làm" chuyển sang một framework tự động. Phần serving vẫn on-prem. [[twitter-2022-exabyte-len-gcp]]
- **2020→2022 · Figma:**
  - tách PgBouncer trước, dữ liệu sau;
  - **logical replication** (bỏ index ở đích để chép nhanh hơn);
  - cutover bằng pause PgBouncer + LSN;
  - **replication ngược** để rollback.

  Mỗi lần ~30 giây ảnh hưởng một phần (~2% request). [[figma-2023-db-growing-pains]]
- **2020→2021 · SoundCloud:** chuyển hơn 50 endpoint playlist từ các BFF sang Playlists VAS **từng endpoint một, so response cũ/mới**; bước này lâu hơn cả viết service mới. [[soundcloud-2021-value-added-services]]
- **2020 · Notion:** ghi kép qua **audit log** + script catch-up (logical replication không theo kịp), có sẵn audit log ngược để quay về; backfill so version; kiểm chứng bằng dark read, **người viết migration và người viết kiểm chứng là hai người khác nhau**. Chuyển trong 5 phút bảo trì; theo Notion, thêm một tuần tối ưu catch-up là đã có thể không downtime. [[notion-2021-shard-postgres]]
- **2020 · Reddit:** chuyển service lên Kubernetes trong lúc vẫn chạy production: dời **từng phụ thuộc một** (Ads API → Billing → Serving), gọi thử endpoint từ phía nhận trước khi chuyển, lưu cấu hình cũ để revert. [[reddit-2020-chuyen-sang-kubernetes]]
- **2020 · GoCardless:** DDL lấy `ACCESS EXCLUSIVE`, và nếu phải chờ khoá thì mọi query sau xếp hàng sau nó: thêm một cột cũng làm sập app. Sau gem đặt lock/statement timeout thấp, họ viết **Nandi**, DSL chỉ cho viết migration an toàn và biên dịch ra migration Rails (ví dụ foreign key tách ba bước với `NOT VALID`), phân tích tĩnh cả migration trước khi chạy; giữ transaction để migration chạy lại được. Gần 600 migration. [[gocardless-2020-postgres-migration-rails]]
- **2020 · Instacart:** bật mã hoá at-rest cho RDS Postgres vài TB mà không downtime nhiều giờ: tạo logical slot, snapshot và mã hoá, restore, rồi **đẩy vị trí replication khớp LSN của snapshot** để replica logic bắt kịp mà không copy lại từ đầu (copy từ đầu mất hơn một tuần); promote nhớ reset sequence. Hơn hai chục replica dựng theo cách này, cả để tạo shard logic. [[instacart-2020-logical-replica-tu-snapshot]]
- **2021→2022 · Stack Overflow:** kế hoạch chỉ đưa tier Business lên Azure thất bại sau ~1 năm (chia một sản phẩm ra hai nơi phá đăng nhập và tích hợp). Kế hoạch mới gồm 5 pha. Pha 1 thêm một site cha mới để **biến bước big-bang thành nhiều bước nhỏ đảo ngược được**, dời team nội bộ trước. [[stackoverflow-2023-teams-len-azure]]
- **2021 · Zalando:** **parallel run**: monolith trả lời user trước, rồi gửi bất đồng bộ bản sao request/response sang service mới để so sánh; mỗi endpoint có ngưỡng nhất quán riêng; chuyển từng endpoint qua proxy Skipper. Chỉ dùng được cho endpoint idempotent; GDPR làm khó việc điều tra chỗ lệch. [[zalando-2021-parallel-run]]
- **2021 · Quora:** ghi kép → backfill `INSERT IGNORE` → shadow read 5% → cắt (vẫn ghi kép để quay lại được) → giữ HBase thêm 6 tháng cho bảng đầu tiên. [[quora-2021-hbase-sang-myrocks]]
- **2021 · Wix:** ba cách theo thuộc tính dữ liệu: **theo vòng đời** (dữ liệu có TTL thì ghi kép rồi chờ hết một vòng đời), **lặp toàn bộ** (bỏ vì không biết tiến độ, clone thiếu dữ liệu), **tăng dần theo entity** (bảng trạng thái migrate cho từng phòng chat). [[wix-2021-3-cach-migrate-db]]
- **2021 · CapitalOne:** Postgres → DynamoDB bằng **chế độ hai database**: đọc/ghi cả hai, chỉ trả dữ liệu Postgres cho user; chạy production vài tuần không lỗi rồi tắt Postgres. [[capitalone-2021-dynamodb-resiliency]]
- **2022 · Monzo:** migrate hơn 2.000 service sang Argo Rollouts bằng một **migrator service** chạy theo lô (ít quan trọng trước), có hàng đợi và revert; theo Monzo, giao cho từng team tự migrate thì "bị treo vô thời hạn". [[monzo-2022-argo-rollouts]]
- **2022 · Discord:** Cassandra → ScyllaDB cho hàng nghìn tỷ tin. Data service đặt ở giữa trước; ghi kép; migrator Rust (đọc theo token range, checkpoint bằng SQLite, 3,2 triệu tin/giây) rút **3 tháng xuống 9 ngày**, nhờ vậy bỏ được phương án cắt theo mốc thời gian. Kẹt ở 99,9999% vì tombstone chưa compact. Kiểm chứng bằng cách đọc một phần nhỏ từ cả hai DB rồi so sánh. [[discord-2023-trillions-messages]]
- **2022→2024 · Cloudflare:** dời 1,7 tỷ + 4,3 tỷ record DNS khỏi `cfdb`: trước hết chuyển hơn 20 service sang một gRPC API; CDC bằng trigger + lô + audit số lượng hai đầu; cutover dưới 2 giây nhờ API **giữ request HTTP lại**; foreign table làm lối thoát. [[cloudflare-2024-migrate-dns-db]]
- **2022 · Vitess:** cut-over của online DDL (bước nguy hiểm nhất): **đệm query bằng ACL có hạn 10 giây** ở proxy → chờ 100 ms → `RENAME` bảng gốc đi (ghi trở nên bất khả) → bắt kịp binlog tới `gtid_executed` → đổi tên bảng mới vào → gỡ đệm. Bước nào cũng quay lui được; ghi audit trước khi đổi tên để process khác khôi phục nếu mình chết giữa chừng. [[vitess-2022-cut-over-online-ddl]]
- **2022 · Yelp:** dời Kafka từ EC2 sang Kubernetes: thêm hai đường vào cụm, **gấp đôi số broker** rồi dùng API `remove_broker` của Cruise Control dời partition khỏi từng broker cũ; tắt mọi tự động rebalance tranh nhau trong lúc đó; darklaunch trên cụm clone bằng MirrorMaker trước. [[yelp-2022-kafka-on-paasta-phan-2]]
- **2023 · Figma:** shard logic bằng view (rollback chỉ là đổi config), *shadow reads*, rồi failover vật lý 1 → N; 10 giây ảnh hưởng một phần. Họ cố ý **không ghi kép** để giữ nhất quán. [[figma-2024-horizontal-sharding]]
- **2024 · Grab:** chuyển xử lý 16 Kafka stream sang service mới, không mất không trùng dữ liệu: loại feature flag (cập nhật lệch giờ giữa hai service), chọn **mốc thời gian chuyển nằm trong code dùng chung** (monorepo); kiểm chứng bằng "sink" tạm. Hạn chế tự nêu: rollback sẽ gây sai lệch. [[grab-2024-migrate-streaming]]
- **2024→2025 · Uber:** chuyển hàng nghìn phiên notebook tương tác từ Peloton (Mesos) sang Kubernetes. Restart là bắt buộc, nên họ giữ đúng thứ user đau khi mất: **danh sách package đã cài** (theo dõi bằng inotify, cài lại khi khởi động), thay vì checkpoint cả container. [[uber-2025-compute-len-kubernetes]]
- **2024 · Neon (nhà cung cấp):** khi mỗi khách chạy một phiên bản schema, tuyến tính hoá đường nâng cấp và viết migration idempotent để bản vá backport không làm hỏng lần nâng cấp sau. [[neon-2024-database-per-user]]
- **2025 · Shopify:** reservation từ Redis sang MySQL: "shadow mode" ghi kép, Redis vẫn là nguồn sự thật; chuyển nguồn sự thật khi đã chắc; còn kill switch để quay về; rollout từng pod, từ ít traffic tới khách lớn nhất. [[shopify-2026-redis-sang-mysql]]
- **2025→2026 · Zalando:** join stream quảng cáo tự viết → Flink: **shadow pipeline** đầy đủ 4 tuần (tỷ lệ làm giàu event khớp 99,9%, số theo campaign, latency, trùng khoảng 0,2%), rồi **A/B một tuần** theo kết quả campaign, chuyển bằng một thay đổi config. [[zalando-2026-chuyen-sang-flink]]
- **2025 · Cloudflare:** thêm backend thứ hai cho Workers KV: ghi nền sang backend mới → copy dữ liệu (từ đây failover tay được trong vài phút) → bật active-active cho namespace nội bộ trước, so sánh hai backend sau khi đã trả response; rollback tạm khi phát hiện hồi quy read-your-own-write. [[cloudflare-2025-workers-kv-thiet-ke-lai]]
- **2026 · Meta:** chuyển hàng chục nghìn job ingestion (vài PB/ngày, CDC) sang hệ mới qua **shadow → reverse shadow** (đảo vai để vẫn so được và rollback ngay) → dọn dẹp. Mỗi giai đoạn có tiêu chí (checksum, landing latency, tài nguyên), công cụ tự thăng/hạ giai đoạn. Partition lỗi được đánh dấu để chặn lỗi lan truyền. [[meta-2026-migrate-data-ingestion]]
- **2026 · Trigger.dev:** nâng cấp cụm Aurora 56 TB (tăng 250 GB/ngày) mà không dời dữ liệu nguội: run mới sang DB mới (**định tuyến theo định dạng ID**), chỉ chép 1,23 TB control plane. Thu quyền ghi của DB cũ để tìm đường ghi bị quên. Cutover qua PgBouncer với `finally` quay về: lần 1 thất bại (kết nối cũ giữ username cũ), tự rollback sau 105 giây; lần 2 thành công. [[triggerdev-2026-nang-cap-db-56tb]]
- **2026 · LINE:** mã hoá đầu-cuối cho topic Kafka tới 1 triệu message/giây: consumer hiểu cả message có và không có header mã hoá được **deploy trước**, rồi producer bật mã hoá theo tỉ lệ 1% → 100% trong hai tuần; xoay khoá bằng giai đoạn header chứa cả khoá cũ và mới. [[line-2026-e2ee-kafka]]
- **2026 · GitHub:** search HA của GitHub Enterprise Server chuyển từ một cụm Elasticsearch trải qua primary và replica sang các cụm một node nối bằng Cross Cluster Replication; migration tự chạy khi khởi động lại, là tuỳ chọn từ bản 3.19.1 và sẽ thành mặc định trong hai năm. [[github-2026-search-ha-ghes]]
- **2026 · Atlassian:** AOSC (plugin OpenSearch) đổi số shard và mapping của index đang phục vụ: backfill + phát lại changes snapshot của Lucene (giữ bằng retention lease) tới khi khoảng cách dưới 500 thao tác, chặn ghi 2–5 giây (tối đa 30 giây với index 50 TB), so số document, đổi alias. Trước bước đổi alias mọi thứ huỷ được. [[atlassian-2026-opensearch-aosc]]
- **2026 · Upstash:** log từ SQLite sang Elasticsearch bằng ghi kép nhiều tuần cho tới khi hệ mới có đủ lịch sử bằng cửa sổ retention, rồi mới chuyển đọc dần, giữ hệ cũ làm dự phòng. [[upstash-2026-qstash-tin-cay]]
- **2026 · LINE (LY Corp):** ba cách migrate cùng loại DBMS sang Flava: dump & restore (downtime), replication rồi failover (đổi endpoint), CDC qua Kafka (đổi được topo, ví dụ Redis 6 → 3 shard); công cụ DMB cho developer tự migrate MySQL. [[line-2026-flava-dbaas]]
- **2026 · Coinbase:** hơn 300 namespace Temporal sang Temporal Cloud; workflow đang chạy gắn với cụm giữ lịch sử nên không đổi endpoint được. Hai cách: **drain and switch** khi được dừng tạo mới; **dual workers** (worker poll cả hai cụm, định tuyến lúc start theo % bằng băm tất định, rollback là hạ %) cho trading và workflow dài. Qua một pha trung gian tự vận hành trước khi lên vendor. [[coinbase-2026-temporal-cloud]]

## Các kỹ thuật và đánh đổi
| Kỹ thuật | Ví dụ | Bắt được gì | Cái giá |
|---|---|---|---|
| Shadow traffic + so sánh | Grab, GitHub (Scientist), Figma (shadow reads) | Sai logic, sai hiệu năng | Lệnh ghi cần cơ chế riêng; lệch do trạng thái thay đổi |
| Ghi kép + đọc kép có diff | Discord 2016/2022, Slack | Sai ngữ nghĩa giữa hai kho | Khó giữ nhất quán; Figma tránh dùng |
| Replication rồi cutover ngắn | GitHub (GTID), Figma (LSN) | Mất dữ liệu (kiểm tra vị trí log) | Vài giây ảnh hưởng ghi |
| Lớp trung gian để đổi routing | PgBouncer, ProxySQL, VTGate, DBProxy, data service | Lỗi routing trước khi dời dữ liệu | Thêm một thành phần |
| Rollback được thiết kế sẵn | Figma (replication ngược, view), Dropbox (backup 6 tháng) | Ẩn số chưa biết | Tốn thêm tài nguyên |
| Reverse shadow (đảo vai cũ/mới sau rollout) | Meta 2026 ([[meta-2026-migrate-data-ingestion]]) | Lệch phát sinh sau khi đã cắt | Chạy hai hệ thêm một thời gian |
| Parity check tự động trước A/B | LinkedIn 2018 ([[linkedin-2018-search-federation]]), SoundCloud (so response từng endpoint) | Sai kết quả nghiệp vụ | Cần phân loại lệch "chấp nhận được" |

## Quy tắc rút ra
1. **Kiểm chứng bằng traffic thật trước khi chuyển:** shadow, đọc kép, so sánh tự động.
2. **Gỡ phụ thuộc logic trước khi dời vật lý** (GitHub, Figma). Xem [[sharding-va-tach-database]].
3. **Chèn một lớp trung gian** để đổi phía sau mà client không biết.
4. **Mọi bước phải đảo ngược được.** Figma đặt "không có migration một chiều" thành yêu cầu.
5. Đổi càng ít thứ một lúc càng tốt (Slack giữ MySQL; Figma giữ Postgres).
6. **Công cụ migrate nhanh có thể đổi luôn chiến lược** (Discord: 9 ngày thì không cần cắt theo thời gian).
7. Điều khiển tăng dần theo tải tuyệt đối (RPS), không theo % (Grab).
8. Lên kế hoạch theo năm, không theo sprint (Netflix 7 năm, Slack 3 năm).
9. **Chuyển một phần có thể khó hơn chuyển tất cả** khi phần đó dính vào trải nghiệm chung (Stack Overflow chia tier ra hai hạ tầng thì thất bại).
10. **Hai bên phải đổi trạng thái cùng lúc** khi luồng ghi được chuyển: feature flag có thể cập nhật lệch giờ, nên Grab 2024 dùng mốc thời gian trong code chung (đổi lại thì rollback khó).
11. **Thuộc tính của dữ liệu quyết định chiến lược** (Wix): dữ liệu có TTL thì ghi kép rồi chờ hết vòng đời; dữ liệu bất biến thì chép thoải mái; dữ liệu truy cập theo entity thì migrate tăng dần theo entity, có bảng trạng thái.
12. **Gom mọi truy cập vào một API trước khi dời dữ liệu**, để API giữ request trong lúc cutover (Cloudflare 2024). Đây là cùng ý "lớp trung gian" ở quy tắc 3 nhưng ở tầng ứng dụng.
13. **Migration hàng loạt cần một "nhà máy"** (migrator + hàng đợi + revert), không giao cho từng team tự làm (Monzo 2022).
14. Có thể **đổi cách tìm dữ liệu mà không dời dữ liệu** (vindex lai của Etsy).
15. **Khung chung cho mọi kho dữ liệu: backfill (hoặc snapshot) + phát lại thay đổi từ đúng vị trí log + chặn ghi ngắn + kiểm + chuyển** (Instacart 2020 với logical replication, Atlassian 2026 với OpenSearch). Đặt lock timeout cho DDL, vì thời gian *chờ* khoá cũng chặn mọi query sau (GoCardless 2020).
16. **Trạng thái gắn với nơi chạy thì không cutover bằng đổi endpoint**: để cái cũ chạy hết ở chỗ cũ, định tuyến cái mới bằng quyết định tất định (băm theo ID), rollback bằng hạ tỉ lệ (Coinbase 2026 dual workers).

## Câu hỏi mở
- Ghi kép (Discord, Slack, Shopify 2025, Wix, Quora) hay replication/CDC + cutover (GitHub, Figma, Cloudflare)? Figma tránh ghi kép vì nhất quán; Cloudflare tự viết CDC bằng trigger thay vì pgLogical vì cần chuyển được hai chiều và audit được. Các nguồn không so sánh trực tiếp. Tạm hiểu: ghi kép hợp khi đổi *loại* kho dữ liệu (không replicate được với nhau, như Cassandra → DynamoDB, HBase → MyRocks); replication/CDC hợp khi cùng engine.
