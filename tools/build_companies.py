"""Sinh wiki/companies/*.md từ dữ liệu bên dưới + frontmatter của sources.
Chạy: python3 tools/build_companies.py   (sau đó chạy build_index.py)
Kiểm tra: python3 tools/build_companies.py --check   (không ghi; exit 1 nếu trang company đã commit khác output, hoặc chuỗi sinh ra có thuật ngữ bị dịch)
Sửa nội dung trang company thì sửa ở đây, không sửa tay file .md (check_sync sẽ báo LỆCH).
Thêm nguồn mới: thêm dòng vào ADD, sửa STORY nếu nguồn đổi câu chuyện."""
import json, re, pathlib, sys
W = pathlib.Path(__file__).resolve().parent.parent / "wiki"
CHECK = "--check" in sys.argv  # chỉ so output với wiki/companies đã commit, không ghi file (check_sync gọi chế độ này)
if CHECK:
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import check_terms
    TERM_RULES, DRIFT, TERM_HITS = check_terms.build_rules(check_terms.load_glossary()), [], []
src = {}
for p in (W / "sources").glob("*.md"):
    t = p.read_text()
    src[p.stem] = dict(year=int(re.search(r"^year: (\d+)", t, re.M).group(1)),
                       concepts=json.loads(re.search(r"^concepts: (\[.*\])", t, re.M).group(1)))

# (năm hiển thị, giai đoạn, thay đổi, nguồn). Năm = năm sự kiện theo bài, có thể sớm hơn năm đăng.
C = {
"discord": ("Discord", """Hiếm có công ty nào kể **cùng một bài toán qua 6 năm** như Discord. Năm 2015 họ cố ý dùng một replica set MongoDB để ra sản phẩm trong 2 tháng, kèm đường thoát. Họ phân tích workload rồi chuyển sang Cassandra 12 node với partition key `(channel, bucket)` [[discord-2017-billions-messages]]. Đến 2022 cluster đó lên 177 node và nhiều toil (hot partition, compaction, GC của JVM). Họ thêm data service Rust làm request coalescing, rồi migrate sang ScyllaDB 72 node trong 9 ngày [[discord-2023-trillions-messages]].

Song song là mạch về runtime. Elixir/BEAM được giữ và tối ưu bằng thư viện riêng cho fan-out và các hot path [[discord-2017-elixir-5m-users]]. Rust vào từ một service duy nhất (Read States) vì GC của Go [[discord-2020-go-sang-rust]] và đến 2022 thành ngôn ngữ của tầng data service. Theo Discord, họ đạt 250+ triệu user với dưới 50 kỹ sư (2020).""", [
 (2015, "1. Khởi đầu", "Bản đầu viết trong <2 tháng; mọi dữ liệu trên một replica set MongoDB (cố ý). 11/2015: 100 triệu tin, dữ liệu + index không còn vừa RAM.", "discord-2017-billions-messages"),
 (2016, "2. Tăng trưởng", "Sang Cassandra: khoá `((channel_id, bucket), message_id)`, dual read/write rồi bỏ MongoDB trong một tuần; 12 node, RF 3; xử lý incident tombstone.", "discord-2017-billions-messages"),
 (2017, "2. Tăng trưởng", "~5 triệu user đồng thời trên Elixir; viết Manifold (fan-out), FastGlobal, Semaphore.", "discord-2017-elixir-5m-users"),
 (2019, "3. Quy mô lớn", "Viết lại service Read States từ Go sang Rust vì GC spike mỗi 2 phút; cache tăng lên 8 triệu mục.", "discord-2020-go-sang-rust"),
 (2020, "3. Quy mô lớn", "Mọi DB trừ cluster tin nhắn đã chuyển sang ScyllaDB.", "discord-2023-trillions-messages"),
 (2022, "3. Quy mô lớn", "Data service Rust (request coalescing); migrate hàng nghìn tỷ tin sang ScyllaDB trong 9 ngày; 177 → 72 node, p99 đọc 40–125ms → 15ms.", "discord-2023-trillions-messages"),
]),
"dropbox": ("Dropbox", """Hiện mới có 1 nguồn. Dropbox luôn là hybrid: metadata ở data center riêng, nội dung file trên S3. Khi đạt ~500 PB (tăng 12 lần trong 4 năm), họ tự xây Magic Pocket và đưa 90% dữ liệu về hạ tầng riêng trong khoảng 2,5 năm. Theo Dropbox, lý do là hiệu năng và unit economics; họ vẫn dùng AWS ở nơi hợp lý [[dropbox-2016-magic-pocket]]. Cần ingest các bài kỹ thuật trong series Magic Pocket.""", [
 (2008, "1. Khởi đầu", "Ra mắt; nội dung file trên Amazon S3, metadata ở data center riêng.", "dropbox-2016-magic-pocket"),
 (2013, "3. Quy mô lớn", "Bắt đầu Magic Pocket sau một prototype để hiểu workload.", "dropbox-2016-magic-pocket"),
 (2015, "3. Quy mô lớn", "Dark launch (8/2014) → phục vụ in-house (2/2015) → 90% dữ liệu in-house (10/2015), không mất dữ liệu.", "dropbox-2016-magic-pocket"),
]),
"figma": ("Figma", """Ví dụ kinh điển của lộ trình Postgres. Năm 2020 họ dùng một RDS lớn nhất AWS, traffic DB tăng ~3 lần/năm. Họ mua thêm đường băng bằng replica, PgBouncer và DB mới cho tính năng mới, rồi **tách dọc** ~12 nhóm bảng: tách PgBouncer trước, dùng logical replication có đường rollback [[figma-2023-db-growing-pains]]. Khi một bảng đơn đã vài TB và tỷ hàng, họ **shard ngang** ngay trên RDS Postgres thay vì đổi sang NewSQL: colo, hash khoá shard, view làm shard logic, DBProxy tự viết [[figma-2024-horizontal-sharding]]. Hai lý do lặp lại ở cả hai bài: chuyên môn Postgres sẵn có và áp lực thời gian.""", [
 (2020, "2. Tăng trưởng", "Một RDS Postgres (CPU >65% giờ cao điểm); lên r5.24xlarge, thêm replica, PgBouncer, DB mới cho tính năng mới.", "figma-2023-db-growing-pains"),
 (2022, "2. Tăng trưởng", "Tách dọc nhóm bảng qua PgBouncer + logical replication; lần cuối (10/2022) dời 50 bảng, mỗi lần ~30 giây ảnh hưởng một phần.", "figma-2023-db-growing-pains"),
 (2023, "3. Quy mô lớn", "Shard ngang bảng đầu tiên (9/2023) sau 9 tháng: colo, view, DBProxy (Go); 10 giây ảnh hưởng một phần.", "figma-2024-horizontal-sharding"),
]),
"github": ("GitHub", """Hiện mới có 1 nguồn. Rails + một MySQL; sau đó tách vài tính năng, thêm replica, ProxySQL; nhưng lõi vẫn là cluster `mysql1` được scale dọc liên tục. Từ 2019 họ **tách ảo** bằng schema domain + linter rồi dời vật lý bằng Vitess hoặc write-cutover tự viết. Tải mỗi host giảm một nửa dù traffic tăng [[github-2021-partitioning-mysql]]. Bước tiếp là shard ngang (chưa có nguồn).""", [
 (2008, "1. Khởi đầu", "Ruby on Rails + một MySQL chứa phần lớn dữ liệu.", "github-2021-partitioning-mysql"),
 (2019, "3. Quy mô lớn", "`mysql1` 950K query/giây; bắt đầu schema domain, query/transaction linter.", "github-2021-partitioning-mysql"),
 (2021, "3. Quy mô lớn", "Dời 130 bảng bận nhất sang cluster riêng (write-cutover vài chục ms); tải mỗi host giảm 50%.", "github-2021-partitioning-mysql"),
]),
"grab": ("Grab", """Dùng AWS từ ngày đầu (MyTeksi 2012: Rails trên EC2 + RDS MySQL) và theo Grab chỉ cần dưới 10 kỹ sư vận hành nhờ managed service [[grab-2017-aws]]. Năm 2016 họ chuyển API hành khách từ Rails sang Go theo từng endpoint bằng shadow traffic, một phần vì muốn một codebase Go chung [[grab-2016-rails-sang-go]]. Khi số service Go tăng, họ xây Grab-Kit để mọi service có chung contract, middleware, dashboard [[grab-2018-grab-kit]]. Đến 2022 tầng đơn hàng tách OLTP (DynamoDB) khỏi OLAP (MySQL) qua Kafka [[grab-2022-orders-oltp-olap]].""", [
 (2012, "1. Khởi đầu", "Rails trên EC2 + RDS MySQL; dùng AWS từ đầu.", "grab-2017-aws"),
 (2016, "2. Tăng trưởng", "Chuyển 30+ endpoint từ Rails sang Go: shadow test so sánh tự động, tăng dần theo RPS, rồi đổi DNS.", "grab-2016-rails-sang-go"),
 (2017, "2. Tăng trưởng", "Monolith → microservices; analytics MySQL → Redshift → data lake S3/EMR/Presto.", "grab-2017-aws"),
 (2017, "3. Quy mô lớn", "Phát hành Grab-Kit (11/2017): sinh code từ .proto, middleware chuẩn, dashboard tự sinh.", "grab-2018-grab-kit"),
 (2022, "3. Quy mô lớn", "Tách OLTP (DynamoDB, giữ 3 tháng) và OLAP (MySQL RDS, giữ 6 tháng) qua Kafka.", "grab-2022-orders-oltp-olap"),
]),
"instagram": ("Instagram", """Bắt đầu bằng stack "nhàm chán" (Django + Postgres + Redis + Memcached trên EC2). Nguyên tắc: đơn giản, không phát minh lại, dùng đồ đã kiểm chứng. 3 kỹ sư vận hành được 14 triệu user [[instagram-2011-what-powers-instagram]]. Cùng năm họ giữ Postgres, chia hàng nghìn shard logic và sinh ID 64 bit ngay trong DB thay vì dựng service kiểu Snowflake [[instagram-2011-sharding-ids]].

Sau khi về Facebook và trải qua cơn bão 2012, họ lên 3 data center. Việc này buộc họ thiết kế lại cache (invalidate qua replication, memcache lease) [[instagram-2015-multi-datacenter]]. Ở quy mô hàng trăm triệu user họ vẫn giữ Python, tối ưu runtime (tắt GC) để lấy thêm ~10% capacity [[instagram-2017-tat-python-gc]].""", [
 (2011, "1. Khởi đầu", "Django + Postgres (12 máy shard + 12 replica) + Redis + Memcached + Gearman trên EC2; 3 kỹ sư, 14 triệu user.", "instagram-2011-what-powers-instagram"),
 (2011, "1. Khởi đầu", "Hàng nghìn shard logic (schema Postgres); ID 64 bit = 41 bit thời gian + 13 bit shard + 10 bit sequence, sinh bằng PL/pgSQL.", "instagram-2011-sharding-ids"),
 (2012, "2. Tăng trưởng", "Bão Virginia làm sập gần nửa số instance; 36 giờ dựng lại.", "instagram-2015-multi-datacenter"),
 (2013, "3. Quy mô lớn", "200 triệu MAU; bắt đầu chuyển từ AWS sang hạ tầng Facebook.", "instagram-2015-multi-datacenter"),
 (2015, "3. Quy mô lớn", "3 data center; 400 triệu MAU, >1 triệu req/giây; cache invalidate qua PgQ, memcache lease, denormalize counter.", "instagram-2015-multi-datacenter"),
 (2016, "3. Quy mô lớn", "Tắt GC của CPython (`gc.set_threshold(0)` + `os._exit`): -8GB RAM/máy, ~10% capacity.", "instagram-2017-tat-python-gc"),
]),
"netflix": ("Netflix", """Hiện mới có 1 nguồn. Incident hỏng DB năm 2008 (3 ngày không gửi được DVD) dẫn tới quyết định rời các single point of failure scale dọc. Họ mất 7 năm lên AWS theo hướng cloud-native: monolith → hàng trăm microservice, NoSQL, DevOps tự phục vụ. Theo Netflix, chi phí giảm là lợi ích phụ, không phải lý do [[netflix-2016-cloud-migration]]. Cần ingest các bài về Chaos Monkey, Hystrix, active-active multi-region.""", [
 (2008, "2. Tăng trưởng", "Hỏng DB, 3 ngày không gửi được DVD; quyết định lên AWS.", "netflix-2016-cloud-migration"),
 (2015, "3. Quy mô lớn", "Mọi service phục vụ khách hàng đã trên cloud; còn billing và dữ liệu cá nhân.", "netflix-2016-cloud-migration"),
 (2016, "3. Quy mô lớn", "1/2016: tắt data center cuối cùng của streaming; mở thêm 130 quốc gia; gần bốn số 9.", "netflix-2016-cloud-migration"),
]),
"segment": ("Segment", """Hiện mới có 1 nguồn, nhưng nguồn này kể đủ một vòng. Lúc đầu một queue chung bị head-of-line blocking, nên họ tách mỗi destination một service + queue, rồi mỗi cái một repo. Thư viện chung lệch phiên bản và chi phí vận hành tăng tuyến tính, nên họ gom 140+ service về một service, một repo, cùng Centrifuge và Traffic Recorder. Họ chấp nhận mất fault isolation [[segment-2018-goodbye-microservices]].""", [
 (2015, "2. Tăng trưởng", "Một queue chung → head-of-line blocking; tách mỗi destination một service + queue, rồi mỗi cái một repo.", "segment-2018-goodbye-microservices"),
 (2017, "3. Quy mô lớn", "140+ service, thư viện chung lệch phiên bản; 3 kỹ sư chủ yếu giữ hệ thống sống.", "segment-2018-goodbye-microservices"),
 (2018, "4. Điều chỉnh", "Gom về một service + monorepo (một phiên bản mỗi dependency), Centrifuge thay các queue, Traffic Recorder cho test.", "segment-2018-goodbye-microservices"),
]),
"shopify": ("Shopify", """Monolith Rails từ 2006, hơn 1.000 developer. Năm 2016 lợi ích của monolith bắt đầu thua tác hại. Họ **loại microservices**, chọn modular monolith: tổ chức lại ~6.000 class theo domain bằng một PR lớn, theo dõi vi phạm bằng Wedge [[shopify-2019-modular-monolith]]. 18 tháng sau, ý tưởng giữ nguyên nhưng gần như mọi chi tiết đã đổi: Wedge → Packwerk, Rails Engines, Sorbet. Họ cũng nhận ra đây chủ yếu là **bài toán con người** (Architecture Guild, mô hình hành vi Fogg) [[shopify-2020-monolith-state]]. Họ chỉ tách service khi có lý do rõ (storefront, vault thẻ).""", [
 (2016, "3. Quy mô lớn", "Monolith lộ rõ vấn đề: code mong manh, CI chậm, người mới cần quá nhiều ngữ cảnh.", "shopify-2019-modular-monolith"),
 (2017, "3. Quy mô lớn", "Bắt đầu Componentization: tổ chức lại code theo domain (một PR big-bang); Wedge chấm điểm vi phạm ranh giới.", "shopify-2019-modular-monolith"),
 (2020, "3. Quy mô lớn", "37 component; Packwerk (phân tích tĩnh trong PR) thay Wedge, áp dụng ~1/3 component; Rails Engines + Sorbet; Architecture Guild ~400 người.", "shopify-2020-monolith-state"),
]),
"slack": ("Slack", """Slack bắt đầu bằng LAMP và giữ PHP vì *môi trường* của nó (mỗi request trạng thái sạch, vòng lặp sửa–tải lại). Họ cải tiến dần bằng HHVM và Hack thay vì viết lại [[slack-2016-php]]. Data layer đi từ MySQL active-active shard theo workspace sang Vitess. Lý do: khoá shard theo workspace vỡ vì khách doanh nghiệp lớn, Slack Connect và hot spot. Họ chọn giữ MySQL thay vì sang NoSQL/NewSQL [[slack-2020-vitess]]. Theo Slack, công ty bảo thủ với công nghệ mới ở phần sống còn.""", [
 (2014, "1. Khởi đầu", "LAMP; MySQL shard theo workspace, mỗi shard 2 host active-active ở 2 data center.", "slack-2020-vitess"),
 (2016, "2. Tăng trưởng", "Web chuyển sang HHVM (latency giảm), bắt đầu chuyển sang Hack (gradual typing).", "slack-2016-php"),
 (2017, "3. Quy mô lớn", "Bắt đầu chuyển sang Vitess, prototype trên một tính năng nhỏ (RSS) với dual write + dual read có diff.", "slack-2020-vitess"),
 (2020, "3. Quy mô lớn", "Vitess phục vụ 99% traffic MySQL, đỉnh 2,3M QPS, p99 11ms; COVID tăng 50% query/tuần thì tách keyspace ngay.", "slack-2020-vitess"),
]),
"stack-overflow": ("Stack Overflow", """Hiện mới có 1 nguồn. Phản ví dụ nên đọc sớm: monolith .NET multi-tenant + SQL Server + cache 2 tầng Redis, 209 triệu request/ngày, thực tế chỉ cần 1 web server. Scale dọc đi kèm dư thừa toàn phần và một data center DR [[stackoverflow-2016-architecture]]. Cần ingest bài phần cứng 2016 và các bài sau trong series.""", [
 (2013, "3. Quy mô lớn", "Mốc so sánh: 148 triệu request/ngày, 757 giờ xử lý ASP.Net/ngày.", "stackoverflow-2016-architecture"),
 (2016, "3. Quy mô lớn", "209 triệu request/ngày; 11 web server (chỉ cần 1), 4 SQL Server, 2 Redis; 500K websocket; DR ở Colorado.", "stackoverflow-2016-architecture"),
]),
"twitter": ("Twitter", """Khi rời một MySQL duy nhất sang Cassandra và MySQL shard (Gizzard), thứ vỡ đầu tiên là sinh ID, dẫn tới Snowflake (64 bit, k-sorted, không phối hợp) [[twitter-2010-snowflake]]. Sau World Cup 2010, họ nhận ra monolith Rails (~200 kỹ sư) và storage shard theo thời gian đều là bottleneck. Họ chuyển sang JVM theo từng service (Tweet, timeline, user), xây Finagle, Zipkin, Decider, và hash tweet qua T-Bird. Năm 2013 số máy giảm 5–12 lần và họ chịu được đỉnh 143.199 TPS [[twitter-2013-tweets-per-second]].""", [
 (2010, "2. Tăng trưởng", "World Cup 2010: liên tục không truy cập được; bắt đầu kiến trúc lại.", "twitter-2013-tweets-per-second"),
 (2010, "2. Tăng trưởng", "Snowflake: ID 64 bit = timestamp + worker + sequence, không phối hợp; đã open source (alpha).", "twitter-2010-snowflake"),
 (2013, "3. Quy mô lớn", "Ruby → JVM theo service; Finagle, Viz/Zipkin, Decider; T-Bird (Gizzard + MySQL, hash). Đỉnh 143.199 TPS, số máy giảm 5–12 lần.", "twitter-2013-tweets-per-second"),
]),
"uber": ("Uber", """Một vòng đủ: monolith → microservices → tổ chức lại microservices. Năm 2012–2013 Uber có hai monolith; khi lên hàng trăm kỹ sư thì tách. Lý do chủ yếu là tổ chức. Năm 2015 họ có 500+ service và phải chuẩn hoá contract bằng Thrift [[uber-2015-soa]]. Storage layer đổi từ Postgres sang MySQL làm nền cho Schemaless, *theo Uber* vì write amplification, replication xuyên vùng và khó nâng cấp [[uber-2016-postgres-sang-mysql]]. Năm 2020, với ~2.200 service, họ gom thành 70 domain có layer, gateway, extension (DOMA) [[uber-2020-doma]].""", [
 (2012, "1. Khởi đầu", "Monolith Python + Postgres; một sản phẩm (UberBLACK), một thành phố.", "uber-2015-soa"),
 (2015, "2. Tăng trưởng", "500+ microservice; Thrift làm IDL, thư viện chịu lỗi theo mẫu Hystrix/Finagle.", "uber-2015-soa"),
 (2016, "2. Tăng trưởng", "Phần lớn DB chuyển sang Schemaless trên MySQL; Postgres còn lại ở bản 9.2.", "uber-2016-postgres-sang-mysql"),
 (2018, "4. Điều chỉnh", "Độ phức tạp bùng nổ: một incident phải điều tra qua ~50 service của 12 team.", "uber-2020-doma"),
 (2020, "4. Điều chỉnh", "DOMA: 2.200 service → 70 domain, 5 layer, gateway, extension; onboarding nhanh hơn 25–50%.", "uber-2020-doma"),
]),
"whatsapp": ("WhatsApp", """Hiện mới có 1 nguồn, và nguồn này chủ yếu là số liệu. Một server FreeBSD + Erlang giữ 2,28 triệu kết nối TCP mà vẫn dư CPU, nhờ nâng giới hạn kernel [[whatsapp-2012-2-trieu-ket-noi]]. Cần nguồn về kiến trúc tổng thể của WhatsApp.""", [
 (2011, "2. Tăng trưởng", "1 triệu kết nối TCP trên một máy (được nhắc lại trong bài 2012).", "whatsapp-2012-2-trieu-ket-noi"),
 (2012, "2. Tăng trưởng", "2,28 triệu kết nối/máy (FreeBSD 8.2, Erlang R14B03, 24 luồng, ~96GB RAM).", "whatsapp-2012-2-trieu-ket-noi"),
]),
}

ADD = {
"discord": [(2026, "3. Quy mô lớn", "Incident voice 3 giờ: đổi cấu hình pod khi lên Kubernetes làm 17% session dừng đột ngột → bão kết nối lại → supervisor single-threaded của voice syncers tắc. Thêm admission webhook, PartitionSupervisor, rate limit.", "discord-2026-voice-outage")],
"dropbox": [(2017, "3. Quy mô lớn", "Backbone riêng: IS-IS, full mesh iBGP theo vùng, MPLS-TE, QoS 4 lớp, network 2 tầng, dark fiber; WAN lên 100G (6/2017, +~300% dung lượng).", "dropbox-2017-backbone-network"),
            (2018, "3. Quy mô lớn", "Dùng ổ SMR mật độ cao (2019 ~25% fleet; 2023 ~90%).", "dropbox-2023-smr-storage"),
            (2022, "4. Điều chỉnh", "Bỏ SSD write cache khỏi Magic Pocket (sau incident nhiều SSD hỏng cùng lúc đầu 2020); throughput ghi +15–20%.", "dropbox-2022-magic-pocket-bo-ssd-cache"),
            (2023, "3. Quy mô lớn", "SMR: điện năng/TB giảm 5–6 lần; thế hệ 6 cần ít hơn 5 MW và chỉ 1/3 diện tích rack cho mỗi exabyte; chuẩn bị cho HAMR.", "dropbox-2023-smr-storage")],
"figma": [(2017, "1. Khởi đầu", "Đợt spam đầu tiên; rate limiter tự viết kiểu sliding window counter trên Redis, shadow ban.", "figma-2017-rate-limiting"),
          (2019, "2. Tăng trưởng", "Cả Figma trên một DB instance (KISS); mỗi file một instance Multiplayer; >80% user ngoài Mỹ; kế hoạch LiveGraph.", "figma-2019-ha-tang-tong-quan")],
"github": [(2020, "3. Quy mô lớn", "Developer gấp đôi làm chatops vỡ; deploy dạng state machine: canary 2% → 20% → 100%, gate 5 phút.", "github-2021-cai-thien-deploy")],
"grab": [(2019, "3. Quy mô lớn", "Bulkhead (MaxConcurrentRequests theo circuit), load balancing phía client CSDP, fallback, backup service.", "grab-2019-bulkhead-fallback"),
         (2024, "3. Quy mô lớn", "Tách đọc/ghi một service; chuyển 16 Kafka stream bằng mốc thời gian trong code chung, không mất/trùng dữ liệu, 3 tuần.", "grab-2024-migrate-streaming"),
         (2025, "4. Điều chỉnh", "Viết lại Counter Service từ Go sang Rust: 20 → 4,5 core cho cùng QPS, p99 tương đương.", "grab-2025-counter-service-rust")],
"instagram": [(2013, "2. Tăng trưởng", ">10.000 like/giây vẫn trên Postgres: partial/functional index, pg_reorg, WAL-E, autocommit.", "instagram-2013-postgres-5-meo")],
"netflix": [(2011, "3. Quy mô lớn", "Incident AWS US-East: sống sót nhờ stateless, nhiều zone, fallback, N+1; rút zone bằng tay; ý tưởng Chaos Gorilla, đa region.", "netflix-2011-bai-hoc-aws-outage"),
            (2018, "3. Quy mô lớn", "EVCache (hàng PB, 3 region) chuyển một phần từ RAM sang SSD: Moneta (RocksDB) rồi memcached extstore.", "netflix-2018-evcache-ram-sang-ssd")],
"segment": [(2016, "2. Tăng trưởng", "AWS = 2/3 giá vốn; 3 tháng giảm >1 triệu USD/năm (hot shard DynamoDB, bin packing, auto-scaling, Terraform module).", "segment-2017-dynamodb-trieu-do"),
            (2017, "2. Tăng trưởng", "KSUID: 32 bit thời gian + 128 bit ngẫu nhiên (năm theo wiki, bài không ghi ngày).", "segment-2017-ksuid")],
"shopify": [(2015, "3. Quy mô lớn", "Không còn mua được DB to hơn nên shard; thao tác lặp mọi shard làm mất fault isolation.", "shopify-2018-pods"),
            (2016, "3. Quy mô lớn", "Kiến trúc pod (datastore cô lập, mỗi request một pod), Sorting Hat, Pod Mover (dời pod sang DR trong ~1 phút).", "shopify-2018-pods"),
            (2025, "4. Điều chỉnh", "Reservation tồn kho từ Redis về MySQL (`SKIP LOCKED`); bottleneck thật là connection; shadow mode, rollout từng pod.", "shopify-2026-redis-sang-mysql")],
"slack": [(2018, "3. Quy mô lớn", "Tuỳ chọn workspace từ JSON blob (55 KB+) sang bảng EAV trên Vitess: dual write, backfill, dark/light mode.", "slack-2018-workspace-preferences-eav")],
"stack-overflow": [(2021, "4. Điều chỉnh", "Kế hoạch chỉ đưa tier Business của Teams lên Azure thất bại; đổi sang chuyển cả ba tier, 5 pha.", "stackoverflow-2023-teams-len-azure"),
                   (2022, "4. Điều chỉnh", "Pha 1 xong (12/2022): Teams sang domain stackoverflowteams.com bằng site cha mới, dời được hai chiều.", "stackoverflow-2023-teams-len-azure")],
"twitter": [(2019, "4. Điều chỉnh", "Bắt đầu đưa dữ liệu phân tích từ HDFS lên BigQuery; 2022: gần 1 exabyte, ingest một dataset 2 tuần → 1 giờ.", "twitter-2022-exabyte-len-gcp"),
            (2023, "4. Điều chỉnh", "URS từ Gizzard sang MySQL + Vitess; VTGate scale đọc lên hàng triệu QPS.", "twitter-2023-scale-doc-users-db")],
"uber": [(2026, "4. Điều chỉnh", "M3DB: placement theo subcluster thu hẹp blast radius, bảo trì song song; thuật toán tham lam tránh skew.", "uber-2026-m3db-subcluster")],
}
STORY = {
"dropbox": """Dropbox luôn là hybrid: metadata ở data center riêng, nội dung file trên S3. Ở ~500 PB họ tự xây Magic Pocket, theo Dropbox vì hiệu năng và unit economics [[dropbox-2016-magic-pocket]]. Cái giá kèm theo là phải tự dựng cả backbone và edge network [[dropbox-2017-backbone-network]]. Đổi lại là những tối ưu không có trên cloud: chuyển sang ổ SMR mật độ cao (90% fleet năm 2023, điện năng/TB giảm 5–6 lần) [[dropbox-2023-smr-storage]], và bỏ SSD cache khi chính nó thành bottleneck và shared point of failure [[dropbox-2022-magic-pocket-bo-ssd-cache]]. Mạch chung: **mật độ tăng thì bottleneck dời chỗ**.""",
"netflix": """Incident hỏng DB năm 2008 dẫn tới 7 năm lên AWS theo hướng cloud-native [[netflix-2016-cloud-migration]]. Bài kiểm tra lớn đầu tiên là incident AWS US-East năm 2011: kiến trúc stateless, nhiều zone, fallback chịu được, nhưng rút khỏi zone phải làm tay. Từ đây xuất hiện ý tưởng Chaos Gorilla và hướng đa region [[netflix-2011-bai-hoc-aws-outage]]. Đa region lại nhân ba dữ liệu cache, nên EVCache chuyển một phần từ RAM sang SSD [[netflix-2018-evcache-ram-sang-ssd]].""",
"segment": """Nguồn chính kể đủ một vòng: một queue chung bị head-of-line blocking → mỗi destination một service + queue + repo → thư viện lệch phiên bản, chi phí vận hành tăng tuyến tính → gom 140+ service về một [[segment-2018-goodbye-microservices]]. Cùng thời kỳ, AWS chiếm 2/3 giá vốn; ba tháng tối ưu giảm >1 triệu USD/năm, trong đó có một hot shard DynamoDB do khách hàng dùng sai [[segment-2017-dynamodb-trieu-do]]. Thêm KSUID, cách sinh ID sắp được theo thời gian mà không cần phối hợp [[segment-2017-ksuid]].""",
"stack-overflow": """Phản ví dụ nên đọc sớm: monolith .NET multi-tenant + SQL Server + cache 2 tầng, 209 triệu request/ngày, thực tế chỉ cần 1 web server, mọi thứ đều dư thừa [[stackoverflow-2016-architecture]]. Bảy năm sau site public vẫn on-prem, nhưng sản phẩm SaaS Teams lên Azure vì tuân thủ (SOC 2) và vận hành. Kế hoạch chỉ chuyển một tier thất bại, họ đổi sang chuyển tất cả theo nhiều bước đảo ngược được [[stackoverflow-2023-teams-len-azure]].""",
"github": """Rails + một MySQL; sau đó tách vài tính năng, thêm replica, ProxySQL; nhưng lõi vẫn là cluster `mysql1` được scale dọc liên tục. Từ 2019 họ **tách ảo** bằng schema domain + linter rồi dời vật lý bằng Vitess hoặc write-cutover tự viết; tải mỗi host giảm một nửa [[github-2021-partitioning-mysql]]. Song song, số developer gấp đôi làm quy trình deploy qua chatops vỡ, nên họ chuyển sang deploy tự động nhiều tầng canary [[github-2021-cai-thien-deploy]]. Hai bài cho thấy hai trục scale: dữ liệu và tổ chức.""",
}
for k, rows in ADD.items():
    name, story, old = C[k]; C[k] = (name, STORY.get(k, story), old + rows)
C["discord"] = (C["discord"][0], C["discord"][1] + " Năm 2026 một thay đổi cấu hình khi lên Kubernetes gây incident voice dây chuyền; postmortem cho thấy mặt trái của mô hình actor (process single-threaded trên hot path) [[discord-2026-voice-outage]].", C["discord"][2])
C["figma"] = (C["figma"][0], "Năm 2017, đợt spam đầu tiên chứng minh giá trị của rate limiter tự viết [[figma-2017-rate-limiting]]. Năm 2019 cả Figma vẫn chạy trên một DB instance theo nguyên tắc KISS, và họ đã nói cần DB scale ngang [[figma-2019-ha-tang-tong-quan]]. " + C["figma"][1] + " Kế hoạch \"scale ngang\" năm 2019 thực tế đi qua bước tách dọc rẻ hơn trước.", C["figma"][2])
C["grab"] = (C["grab"][0], C["grab"][1] + " Về độ tin cậy, Grab dùng bulkhead theo từng thao tác và fallback có sẵn trong Grab-Kit [[grab-2019-bulkhead-fallback]]. Các bài gần đây: chuyển stream không mất dữ liệu bằng mốc thời gian trong code chung [[grab-2024-migrate-streaming]], và viết lại một service Go bằng Rust vì chi phí chứ không vì latency [[grab-2025-counter-service-rust]].", C["grab"][2])
C["instagram"] = (C["instagram"][0], C["instagram"][1] + " Năm 2013, hơn 10.000 like/giây vẫn trên cùng Postgres nhờ tận dụng tính năng sẵn có của DB [[instagram-2013-postgres-5-meo]].", C["instagram"][2])
C["shopify"] = (C["shopify"][0], "Năm 2015 không còn mua được DB to hơn nên Shopify shard, rồi phát hiện thao tác lặp mọi shard làm mất fault isolation. Kiến trúc **pod** (mỗi request chỉ chạm một tập datastore cô lập, Pod Mover dời pod sang DR) ra đời [[shopify-2018-pods]]. " + C["shopify"][1] + " Năm 2025 họ đưa reservation tồn kho từ Redis về MySQL để có ACID, và phát hiện bottleneck thật là connection [[shopify-2026-redis-sang-mysql]].", C["shopify"][2])
C["slack"] = (C["slack"][0], C["slack"][1] + " Một ví dụ nhỏ hơn cùng mạch: JSON blob tuỳ chọn workspace phình lên 55 KB+ được tách sang bảng EAV bằng dual write, dual read so sánh, bật dần [[slack-2018-workspace-preferences-eav]].", C["slack"][2])
C["twitter"] = (C["twitter"][0], C["twitter"][1] + " Một thập kỷ sau, chính Gizzard được thay bằng MySQL + Vitess cho Users DB [[twitter-2023-scale-doc-users-db]], và dữ liệu phân tích (gần 1 exabyte) lên BigQuery trong khi serving vẫn on-prem [[twitter-2022-exabyte-len-gcp]].", C["twitter"][2])
C["uber"] = (C["uber"][0], C["uber"][1] + " Ở storage layer, M3DB chuyển sang placement theo subcluster để thu hẹp blast radius [[uber-2026-m3db-subcluster]].", C["uber"][2])

C["uber"] = (C["uber"][0], C["uber"][1] + " Ở đỉnh bùng nổ (2016: 2.000 kỹ sư, khoảng 1.000 service, hơn 8.000 repo), Matt Ranney tổng kết những điều ước gì biết sớm: truyền context, tracing, log có cấu trúc, \"chỉ dùng cà rốt, không dùng gậy\" [[uber-2016-bai-hoc-2000-ky-su]].", C["uber"][2] + [
 (2016, "3. Quy mô lớn", "2.000 kỹ sư (1,5 năm trước là 200), khoảng 1.000 service, hơn 8.000 repo; nhiều ngôn ngữ (Node, Python, Go, Java); tracing lấy mẫu 1% (theo HighScalability).", "uber-2016-bai-hoc-2000-ky-su")])
NEWCO = {
"allegro": ("Allegro", """Hiện mới có 1 nguồn, kể 16 năm trong một bài. Allegro (Ba Lan) đi từ 3 developer với dữ liệu lưu trong file (1999) → scale bằng tự viết cache, connection pool, search engine bằng C trên Oracle (~2005) → framework tự chế trong cùng codebase (2008–2009, code mới vẫn gọi code cũ) → SOA "new platform" chung frontend/backend → microservices theo DDD trên JVM (xoá hoặc viết lại hơn 1 triệu dòng trong một năm) [[allegro-2015-tien-hoa-kien-truc]].""", [
 (1999, "1. Khởi đầu", "3 developer, vài trăm user, dữ liệu lưu trong file, chưa có SQL.", "allegro-2015-tien-hoa-kien-truc"),
 (2005, "2. Tăng trưởng", "Hơn 100 web server, chuyển sang Oracle, tự viết cache, connection pool, search engine bằng C/C++.", "allegro-2015-tien-hoa-kien-truc"),
 (2008, "3. Quy mô lớn", "Framework tự chế trong cùng repo PHP hàng triệu dòng; vẫn là monolith.", "allegro-2015-tien-hoa-kien-truc"),
 (2015, "4. Điều chỉnh", "Microservices theo DDD, chuyển PHP sang Java, event bus, frontend riêng cho mỗi context.", "allegro-2015-tien-hoa-kien-truc")]),
"zalando": ("Zalando", """Hiện mới có 1 nguồn. Microservices là chuẩn ở Zalando, nhưng "microservice hôm qua thành monolith hôm nay". Team Returns tách logic trả hàng khỏi một monolith bằng **parallel run** (gửi bất đồng bộ bản sao request để so sánh, chuyển từng endpoint qua proxy Skipper) [[zalando-2021-parallel-run]].""", [
 (2021, "4. Điều chỉnh", "Tách logic trả hàng khỏi monolith bằng parallel run, ngưỡng nhất quán theo từng endpoint.", "zalando-2021-parallel-run")]),
"etsy": ("Etsy", """Hiện mới có 1 nguồn. Etsy shard MySQL từ khoảng 2010 bằng ORM tự viết: gán shard ngẫu nhiên, lưu ánh xạ trong một index DB, thành shared point of failure. Từ 2018 họ chuyển sang Vitess mà không dời dữ liệu (vindex lai: SQLite cho ID cũ, hash cho ID mới); xong sau 5 năm [[etsy-2026-sharding-sang-vitess]].""", [
 (2010, "2. Tăng trưởng", "Shard MySQL qua ORM tự viết + index DB lưu ánh xạ.", "etsy-2026-sharding-sang-vitess"),
 (2018, "3. Quy mô lớn", "Đưa Vitess vào giữa ORM và MySQL; shard các bảng payments bằng vindex.", "etsy-2026-sharding-sang-vitess"),
 (2026, "4. Điều chỉnh", "Xong chuyển ~1.000 shard (425 TB, 1,7M req/s) sang vindex; bỏ được index DB.", "etsy-2026-sharding-sang-vitess")]),
"pinterest": ("Pinterest", """Năm 2015 Pinterest sinh sẵn nội dung cho mọi user và lưu trong HBase, cách đã đưa họ tới 100 triệu MAU nhưng tốn lưu trữ và khó thử nghiệm. Họ xây 9 hệ thống C++/RocksDB để sinh feed lúc đọc [[pinterest-2018-kien-truc-feed]]. Phía dưới là cache layer memcached + mcrouter sidecar, hơn 150 triệu req/s [[pinterest-2020-scale-cache]].""", [
 (2015, "3. Quy mô lớn", "100 triệu MAU; feed sinh sẵn (fan-out lúc ghi) lưu trong HBase.", "pinterest-2018-kien-truc-feed"),
 (2018, "3. Quy mô lớn", "Feed sinh lúc đọc: Apiary, Polaris, Aperture, Scorpion, Pixie; chuyển sang C++/RocksDB, Rocksplicator.", "pinterest-2018-kien-truc-feed"),
 (2020, "3. Quy mô lớn", "Cache: hàng nghìn máy, hàng trăm TB, hơn 150M req/s; mcrouter sidecar, extstore, replicate xuyên AZ.", "pinterest-2020-scale-cache")]),
"airbnb": ("Airbnb", """Airbnb chuyển từ một ứng dụng Rails khổng lồ sang SOA, và lộ ra chi phí test: deep integration test cho mọi service không scale, nên họ chuyển sang tháp test + CD có canary analysis [[airbnb-2020-test-pipeline-soa]]. Năm 2025 với ba trụ sản phẩm, data warehouse chọn tách hoặc gộp mô hình tuỳ domain [[airbnb-2025-du-lieu-da-san-pham]].""", [
 (2020, "3. Quy mô lớn", "Rails → SOA; pipeline test mới: shallow test ở CI, deep test + canary analysis ở CD.", "airbnb-2020-test-pipeline-soa"),
 (2025, "4. Điều chỉnh", "Summer Release (Homes + Experiences + Services); nguyên tắc mô hình dữ liệu \"tách hay gộp, cấm lai\".", "airbnb-2025-du-lieu-da-san-pham")]),
"cloudflare": ("Cloudflare", """Cloudflare bắt đầu bằng một cluster Postgres `cfdb` cho hầu hết control plane; từ 2017 các service dời dữ liệu ra dần. Đến 2022–2024 dữ liệu DNS (hàng tỷ record) được tách sang cluster riêng, sau khi mọi service đã đi qua một gRPC API [[cloudflare-2024-migrate-dns-db]]. Incident 9/2025 cho thấy một service nằm trên đường phân quyền có thể bị chính dashboard của mình làm quá tải [[cloudflare-2025-outage-dashboard-api]].""", [
 (2017, "3. Quy mô lớn", "Các service bắt đầu dời dữ liệu khỏi cluster Postgres dùng chung `cfdb`.", "cloudflare-2024-migrate-dns-db"),
 (2022, "3. Quy mô lớn", "Quyết định tách dữ liệu DNS (~40% dung lượng `cfdb`); hơn 20 service chuyển sang gRPC API.", "cloudflare-2024-migrate-dns-db"),
 (2024, "3. Quy mô lớn", "CDC tự viết, cutover dưới 2 giây sang `dnsdb`; request/giây tăng gấp đôi mà CPU dưới 10%.", "cloudflare-2024-migrate-dns-db"),
 (2025, "3. Quy mô lớn", "Incident dashboard/API: vòng lặp useEffect + deploy Tenant Service; thêm jitter, Argo Rollouts.", "cloudflare-2025-outage-dashboard-api")]),
"gocardless": ("GoCardless", """Công ty thanh toán chạy Postgres trên bare-metal. Hai bài cho thấy hai mặt của độ tin cậy DB: một migration schema "vô hại" gây 15 giây downtime vì queue lock [[gocardless-2015-postgres-migration-khong-downtime]], và một lần primary hỏng mà Pacemaker không promote được, gây 1 giờ 50 phút downtime [[gocardless-2017-incident-postgres]].""", [
 (2015, "2. Tăng trưởng", "Incident 15 giây do lock AccessExclusive khi thêm foreign key; dùng lock_timeout, chia nhỏ DDL.", "gocardless-2015-postgres-migration-khong-downtime"),
 (2017, "2. Tăng trưởng", "Sập 1h50 vì Pacemaker không promote; dựng cluster mới, chuyển bằng PgBouncer tạm dừng query.", "gocardless-2017-incident-postgres")]),
"disney-hotstar": ("Disney Hotstar", """Traffic "sóng thần" của cricket: đỉnh user đồng thời 4,7 triệu (2017) → 10,3 triệu (2018) → 25 triệu (2019). Sau IPL 2018, EC2 + ASG không theo kịp (khởi động chậm, giới hạn region, bị throttle API), nên họ chuyển sang Kubernetes [[hotstar-2020-ec2-sang-container]] và tự viết auto-scaler với buffer theo thời gian scale-up [[hotstar-2019-traffic-song-than]].""", [
 (2018, "3. Quy mô lớn", "IPL 2018 trên EC2/ELB, 10,3M user đồng thời; scale trước sự kiện vì không tin ASG.", "hotstar-2020-ec2-sang-container"),
 (2019, "3. Quy mô lớn", "40–50 ứng dụng lõi lên Kubernetes; auto-scaler theo traffic/bậc thang; 25M user đồng thời.", "hotstar-2020-ec2-sang-container"),
 (2019, "3. Quy mô lớn", "Buffer +2M user / +30% trong sự kiện live; hơn 2 lần tải với ít hơn 10 lần compute (theo Hotstar).", "hotstar-2019-traffic-song-than")]),
"linkedin": ("LinkedIn", """Hiện mới có 1 nguồn. Voyager-API là monolith API cho web và mobile (400+ kỹ sư, gần 300 service phía dưới). Thay vì tách microservice, LinkedIn chạy cùng một codebase thành nhiều cluster theo product vertical để có fault isolation [[linkedin-2017-multi-cluster-monolith]].""", [
 (2017, "3. Quy mô lớn", "Multi-clustering Voyager-API theo vertical; fan-out tới service phía dưới giảm còn 35%.", "linkedin-2017-multi-cluster-monolith")]),
"tinder": ("Tinder", """Nhiều năm Tinder dùng một index Elasticsearch cho gợi ý; năm 2019 chia thành 40–100 geoshard cân theo load score trên S2 [[tinder-2019-geosharding]]. Shard được hiện thực là nhiều index trong một cluster, chốt cỡ bằng performance test, và rải ngẫu nhiên replica để bù lệch tải theo múi giờ; kết quả xử lý gấp 20 lần lượng tính toán [[tinder-2019-geosharding-kien-truc]]. Vì document dời giữa shard khi user đổi vị trí, họ đưa lệnh ghi qua Kafka theo key, đọc strong consistency và refeed từ source of truth [[tinder-2019-geosharding-consistency]].""", [
 (2019, "3. Quy mô lớn", "Geoshard trên Elasticsearch bằng S2/Hilbert, 40–100 shard toàn cầu.", "tinder-2019-geosharding"),
 (2019, "3. Quy mô lớn", "Multi-index trong một cluster; performance test; rải ngẫu nhiên replica chống lệch múi giờ.", "tinder-2019-geosharding-kien-truc"),
 (2019, "3. Quy mô lớn", "Thứ tự ghi qua Kafka, GET + Index thay Reindex, retry có jitter, refeed.", "tinder-2019-geosharding-consistency")]),
"wix": ("Wix", """Hiện mới có 1 nguồn. Wix Inbox chuyển dữ liệu chat từ Cassandra tự quản (hot spot theo chatroom) sang DynamoDB bằng ba cách tuỳ thuộc tính dữ liệu [[wix-2021-3-cach-migrate-db]].""", [
 (2021, "3. Quy mô lớn", "Cassandra → DynamoDB: migrate theo vòng đời, lặp toàn bộ (bỏ), tăng dần theo phòng chat.", "wix-2021-3-cach-migrate-db")]),
"quora": ("Quora", """Hiện mới có 1 nguồn. Quora dùng MySQL (tự shard) và HBase; họ chuyển HBase sang MyRocks để dùng chung kiến thức và công cụ với MySQL, p99 ổn định hơn hẳn [[quora-2021-hbase-sang-myrocks]].""", [
 (2021, "3. Quy mô lớn", "HBase → MyRocks: hơn 85% QPS key-value đã chuyển; p99 ~80ms → dưới 4ms.", "quora-2021-hbase-sang-myrocks")]),
"atlassian": ("Atlassian", """Hiện mới có 1 nguồn. Atlassian lên AWS năm 2016. Tenant Context Service (ánh xạ tenant → vị trí, gọi nhiều lần trong mỗi request) được tối ưu qua bốn bài học "không có phép màu": DynamoDB, load balancer, cache, client [[atlassian-2019-multi-region-latency-thap]].""", [
 (2016, "3. Quy mô lớn", "\"All in\" trên AWS; viết lại nhiều service cho stateless.", "atlassian-2019-multi-region-latency-thap"),
 (2019, "3. Quy mô lớn", "TCS: CQRS + DynamoDB, cache trên node + SNS, Caffeine, sidecar client gọi song song nhiều region; p99 ~0,7ms.", "atlassian-2019-multi-region-latency-thap")]),
"monzo": ("Monzo", """Hiện mới có 1 nguồn. Ngân hàng số với hơn 2.100 microservice và hơn 100 deploy/ngày; rollback tự động bằng Argo Rollouts trở thành mặc định cho mọi service [[monzo-2022-argo-rollouts]].""", [
 (2022, "3. Quy mô lớn", "Argo Rollouts + rollback tự động theo metric Prometheus cho hơn 2.000 service, migrate bằng migrator service.", "monzo-2022-argo-rollouts")]),
"meta": ("Meta", """Hiện mới có 1 nguồn. Facebook bật GTID cho mọi MySQL production năm 2014, phải sửa MySQL để nâng cấp không downtime; GTID + semi-sync cho phép promote replica trong 30 giây [[meta-2014-mysql-gtid]].""", [
 (2014, "3. Quy mô lớn", "GTID trên mọi MySQL (fb-mysql), báo 12 bug lên upstream; failover trong 30 giây không mất dữ liệu.", "meta-2014-mysql-gtid")]),
"gitlab": ("GitLab", """Hiện mới có 1 nguồn. GitLab.com (~3 triệu user, 2019) dùng một replica Postgres trễ 8 giờ để khôi phục sau một lần xoá nhầm trong 90 phút [[gitlab-2019-delayed-replication]].""", [
 (2019, "3. Quy mô lớn", "Delayed replica 8 giờ (archive recovery) + PITR; khôi phục label bị xoá trong 90 phút.", "gitlab-2019-delayed-replication")]),
"soundcloud": ("SoundCloud", """Năm 2013 SoundCloud rời mô hình một Public API cho mọi client, tách monolith thành microservice và khai sinh pattern BFF; đến 2021 có vài chục BFF dùng chung thư viện edge, nhưng logic tích hợp và phân quyền bị nhân bản ở từng BFF [[soundcloud-2021-bff]]. Từ 2019 họ thêm tầng Value-Added Service, một điểm vào chuẩn cho mỗi aggregate (Tracks 2019, Playlists 2020) [[soundcloud-2021-value-added-services]]. Khi VAS phình to, họ thêm partial response, command, rồi tách thành Domain Gateway cho từng domain [[soundcloud-2021-domain-gateway]].""", [
 (2013, "2. Tăng trưởng", "Bỏ một Public API dùng chung; monolith → microservices; khai sinh BFF cho từng loại client.", "soundcloud-2021-bff"),
 (2019, "3. Quy mô lớn", "Tracks VAS (2019), Playlists VAS (2020): gom fetch + phân quyền khỏi các BFF; chuyển hơn 50 endpoint.", "soundcloud-2021-value-added-services"),
 (2021, "4. Điều chỉnh", "VAS thêm partial response (FieldMask), command; tách thành Domain Gateway theo domain.", "soundcloud-2021-domain-gateway")]),
}
C.update(NEWCO)
# Đợt 2026-10-17: thêm nguồn cho các công ty trước đó chỉ có 1 nguồn (story mới thay story cũ)
MORE = {
"allegro": ("""Allegro (Ba Lan) đi từ 3 developer với dữ liệu lưu trong file (1999) → scale bằng tự viết cache, connection pool, search engine bằng C trên Oracle (~2005) → framework tự chế trong cùng codebase (2008–2009, code mới vẫn gọi code cũ) → SOA "new platform" → microservices theo DDD trên JVM [[allegro-2015-tien-hoa-kien-truc]]. Song song ở tầng vật lý, Allegro tự vận hành data center: năm 2014–2015 họ dời khoảng 2.000 thiết bị và khoảng 250 service sang DC mới trong 6 tháng mà không gián đoạn, chi phí điện giảm 71% [[allegro-2016-chuyen-data-center-dc5]].""", [
 (2014, "3. Quy mô lớn", "Dời DC2 → DC5 trong 6 tháng (2.000 thiết bị, 250 service); L3VPN MPLS, LB Active–Active, OpenStack; điện −71%, colocation −45%.", "allegro-2016-chuyen-data-center-dc5")]),
"atlassian": ("""Atlassian lên AWS năm 2016. Tenant Context Service (ánh xạ tenant → vị trí, gọi nhiều lần trong mỗi request) được tối ưu qua bốn bài học "không có phép màu": DynamoDB, load balancer, cache, client [[atlassian-2019-multi-region-latency-thap]]. Cùng năm 2019, nền tảng nội bộ (event bus StreamHub, pub/sub frontend FPS, ID chuẩn ARI/AVI) cho phép Jira chuyển từ polling mỗi phút sang push realtime chỉ với một service mỏng [[atlassian-2019-jira-event-driven]].""", [
 (2019, "3. Quy mô lớn", "Jira realtime: JiRT đọc StreamHub, đẩy qua FPS; event chỉ mang ID, client tự refetch có kiểm quyền.", "atlassian-2019-jira-event-driven")]),
"etsy": ("""Etsy shard MySQL từ khoảng 2010 bằng ORM tự viết: gán shard ngẫu nhiên, lưu ánh xạ trong một index DB, thành shared point of failure. Từ 2018 họ chuyển sang Vitess mà không dời dữ liệu (vindex lai: SQLite cho ID cũ, hash cho ID mới); xong sau 5 năm [[etsy-2026-sharding-sang-vitess]]. Năm 2020 Etsy hoàn tất rời data center lên GCP; team lo migration trở thành team FinOps, dự báo chi phí theo mỗi visit [[etsy-2024-du-bao-chi-phi-cloud]].""", [
 (2020, "4. Điều chỉnh", "Xong chuyển lên GCP; team FinOps dự báo theo chi phí mỗi visit, tối ưu GCS, CPU mới, nén network (2023–2024).", "etsy-2024-du-bao-chi-phi-cloud")]),
"gitlab": ("""GitLab.com (~3 triệu user, 2019) dùng một replica Postgres trễ 8 giờ để khôi phục sau một lần xoá nhầm trong 90 phút [[gitlab-2019-delayed-replication]]. Cùng năm, team Delivery bỏ release tháng có feature freeze và làm continuous delivery ngay trên hạ tầng cũ, trước khi lên Kubernetes: số deploy tăng từ khoảng 7 lên 35 mỗi tháng [[gitlab-2019-hanh-trinh-cicd-kubernetes]].""", [
 (2019, "3. Quy mô lớn", "Bỏ feature freeze, CD trên hạ tầng cũ (90% release tự động), rồi mới chuyển dần sang Kubernetes.", "gitlab-2019-hanh-trinh-cicd-kubernetes")]),
"linkedin": ("""Voyager-API là monolith API cho web và mobile (400+ kỹ sư, gần 300 service phía dưới). Thay vì tách microservice, LinkedIn chạy cùng một codebase thành nhiều cluster theo product vertical để có fault isolation [[linkedin-2017-multi-cluster-monolith]]. Ở mảng search, họ đi chiều gộp: ba mid-tier federation (2012–2014) được gộp thành một trong 2015–2018, migrate có parity check; đổi lại service gộp thành monolith mới [[linkedin-2018-search-federation]].""", [
 (2015, "4. Điều chỉnh", "Gộp ba mid-tier search/typeahead về một, workflow theo vertical; parity check; QPS 16K → 8K.", "linkedin-2018-search-federation")]),
"meta": ("""Facebook (nay là Meta) khởi đầu trên LAMP với mỗi trường đại học một DB; mở rộng bằng Memcache, rồi TAO, rồi data center riêng, edge cạnh ISP và region nhiều toà nhà. Giai đoạn 2010–2020 là các ca góc của hệ phân tán: bất nhất cache giữa region, quản lý fleet hàng triệu máy, che lỗi phần cứng [[meta-2025-tien-hoa-ha-tang]]. Ở tầng MySQL, họ bật GTID cho mọi server năm 2014 và phải sửa MySQL để nâng cấp không downtime [[meta-2014-mysql-gtid]]. Năm 2026, hệ ingestion vài PB/ngày từ MySQL vào warehouse được chuyển từ pipeline do từng team sở hữu sang một dịch vụ do nền tảng quản lý, qua shadow và reverse shadow [[meta-2026-migrate-data-ingestion]]. Từ 2020, AI thay đổi mọi giả định về hạ tầng (cluster GPU sync thay vì phần cứng rẻ cộng phần mềm che lỗi) [[meta-2025-tien-hoa-ha-tang]].""", [
 (2004, "1. Khởi đầu", "LAMP; mỗi trường đại học một DB; social graph liên trường; Memcache rồi TAO.", "meta-2025-tien-hoa-ha-tang"),
 (2010, "3. Quy mô lớn", "Nhiều DC, edge, region: cache invalidation giữa region, Twine/Shard Manager, Kraken/Taiji/Maelstrom.", "meta-2025-tien-hoa-ha-tang"),
 (2022, "4. Điều chỉnh", "LLM: job training 128 → 4k GPU; cluster 24k H100 (2023), 129k H100 bằng cách dọn 5 DC.", "meta-2025-tien-hoa-ha-tang"),
 (2026, "4. Điều chỉnh", "Chuyển hệ ingestion MySQL → warehouse (CDC) sang dịch vụ tự quản: shadow → reverse shadow → dọn dẹp.", "meta-2026-migrate-data-ingestion")]),
"monzo": ("""Ngân hàng số với hơn 2.100 microservice và hơn 100 deploy/ngày; rollback tự động bằng Argo Rollouts trở thành mặc định cho mọi service [[monzo-2022-argo-rollouts]]. Để chống "stampeding herd" khi hàng triệu người mở app cùng lúc, edge proxy cắt tải có điều kiện dựa trên ETag và nguyên nhân request: gần 50% GET bỏ được với độ chính xác khoảng 90% [[monzo-2023-giam-tai-khi-spike]].""", [
 (2023, "3. Quy mô lớn", "Load shedding ở edge: ETag mang thời điểm tính + header nguyên nhân request; trả 304 khi quá tải.", "monzo-2023-giam-tai-khi-spike")]),
"quora": ("""Quora dùng MySQL (tự shard), HBase và Redis trên AWS. Năm 2016 họ diễn tập thảm hoạ (Game Day): dựng lại cả site ở region khác chỉ từ backup, mất chưa tới 5 giờ [[quora-2016-chiu-tham-hoa]]. Về sau họ chuyển HBase sang MyRocks để dùng chung kiến thức và công cụ với MySQL, p99 ổn định hơn hẳn [[quora-2021-hbase-sang-myrocks]].""", [
 (2016, "2. Tăng trưởng", "Game Day: dựng lại Quora ở us-west-2 từ backup nhân bản trong chưa tới 5 giờ.", "quora-2016-chiu-tham-hoa")]),
"wix": ("""Năm 2015 Wix dùng MySQL như một kho key/value (blob, không join, không transaction, GUID do client sinh) cho bảng phân giải URL → site, active-active 3 DC, đọc khoảng 1 ms; theo Wix, "MySQL là NoSQL tốt hơn" [[wix-2015-mysql-thay-nosql]]. Năm 2021, Wix Inbox chuyển dữ liệu chat từ Cassandra tự quản (hot spot theo chatroom) sang DynamoDB bằng ba cách tuỳ thuộc tính dữ liệu [[wix-2021-3-cach-migrate-db]].""", [
 (2015, "2. Tăng trưởng", "MySQL làm key/value cho routes/sites (khoảng 100 triệu bản ghi), active-active 3 DC, đọc khoảng 1 ms.", "wix-2015-mysql-thay-nosql")]),
"zalando": ("""Năm 2016 Zalando dựng microservices CRUD phát event mà không có read API: mỗi team tự replay stream và dựng bản sao, sinh nhiều source of truth; event Offer trễ tới 30 phút dịp Cyber Week. Từ 2022 họ gom về Product Read API (cache + consistent hashing, p99 dưới 10 ms) [[zalando-2025-event-driven-sang-api]]. Ở mảng khác, "microservice hôm qua thành monolith hôm nay": team Returns tách logic trả hàng khỏi một monolith bằng **parallel run** [[zalando-2021-parallel-run]].""", [
 (2016, "2. Tăng trưởng", "Microservices CRUD + event stream sản phẩm, không có read API.", "zalando-2025-event-driven-sang-api"),
 (2022, "4. Điều chỉnh", "PODS: tách Product khỏi Offer; Product Read API, cache theo consistent hashing + bounded load; team theo CQRS.", "zalando-2025-event-driven-sang-api")]),
}
for k, (story, rows) in MORE.items():
    name, old_story, old = C[k]; C[k] = (name, story or old_story, old + rows)
# Đợt 3 (2026-10-17): 20 nguồn mới từ Roadmap, 15 công ty mới
C.update({
"alibaba": ("Alibaba", """Database của Alibaba đi qua ba giai đoạn, đều do đỉnh tải Double 11 dẫn dắt: thương mại (IBM/Oracle/EMC, 2005–2009) → "De-IOE" sang open source với middleware TDDL và AliSQL (2010–2015) → tự phát triển X-DB (từ 2016). Incident bán vượt tồn kho năm 2012 dẫn tới vá hot row trong kernel và stress test toàn hệ thống bằng shadow table năm 2013 [[alibaba-2019-thap-ky-tien-hoa-database]].""", [
 (2005, "2. Tăng trưởng", "Thời database thương mại (IBM minicomputer, Oracle, EMC); một máy, không chịu thảm hoạ.", "alibaba-2019-thap-ky-tien-hoa-database"),
 (2010, "3. Quy mô lớn", "De-IOE: TDDL + AliSQL trên x86/SSD; scale out; active-active xuyên thành phố.", "alibaba-2019-thap-ky-tien-hoa-database"),
 (2012, "3. Quy mô lớn", "Double 11: DB tồn kho quá tải, NIC đầy, bán vượt tồn kho hàng loạt.", "alibaba-2019-thap-ky-tien-hoa-database"),
 (2013, "3. Quy mô lớn", "Vá hot row tồn kho (xếp hàng/kiểm soát đồng thời); full-link stress test bằng shadow table.", "alibaba-2019-thap-ky-tien-hoa-database"),
 (2016, "4. Điều chỉnh", "Tự phát triển X-DB; dùng ECS public cloud và chạy lẫn online/offline cho đỉnh tải.", "alibaba-2019-thap-ky-tien-hoa-database")]),
"eleme": ("Ele.me", """Nền tảng giao đồ ăn (sau thuộc Alibaba). Năm 2012 mọi module lõi nằm trong một ứng dụng Python tên Zeus. Năm 2015 team đơn hàng 4 người tách Zeus thành các service qua sáu bước, từ module trong repo chung tới deploy vật lý riêng (3/2016), không gây incident nào [[eleme-2020-tien-hoa-he-thong-giao-dich]].""", [
 (2012, "1. Khởi đầu", "Zeus: một ứng dụng Python gom đơn hàng, user, nhà hàng; commit đầu của module đơn hàng 9/2012.", "eleme-2020-tien-hoa-he-thong-giao-dich"),
 (2015, "2. Tăng trưởng", "Tách Zeus: module → proxy + registry chuyển traffic → tách repo → tách config → deploy riêng (3/2016).", "eleme-2020-tien-hoa-he-thong-giao-dich")]),
"canva": ("Canva", """Báo cáo incident công khai đầu tiên của Canva (2024): một deploy editor thường lệ, network CDN bị packet loss và cơ chế request coalescing của Cloudflare dồn 270.000 request rồi thả cùng lúc, cộng một bug lock trong telemetry, làm API Gateway sập toàn bộ khoảng 50 phút [[canva-2024-su-co-api-gateway]].""", [
 (2024, "3. Quy mô lớn", "Incident API Gateway: thundering herd 1,5 triệu req/s, OOM toàn bộ task; chặn ở CDN rồi mở dần.", "canva-2024-su-co-api-gateway")]),
"coinbase": ("Coinbase", """Năm 2026, mất một AZ của AWS us-east-1 (hỏng hệ làm lạnh) biến thành khoảng 8 giờ gián đoạn: matching engine Raft dồn trong một placement group mất quorum mà không có failover tự động, còn Kafka managed (MSK) không bầu lại leader được [[coinbase-2026-postmortem-thang-5]].""", [
 (2026, "3. Quy mô lớn", "Mất AZ use1-az4: matching engine mất quorum, MSK kẹt; khoảng 8 giờ gián đoạn, 12 giờ để hồi phục hết.", "coinbase-2026-postmortem-thang-5")]),
"expedia": ("Expedia", """Bài đánh giá (2018) vì sao chuyển từ Cassandra sang DynamoDB: đổi khả năng tinh chỉnh (latency dưới 1 ms) lấy vận hành và capacity planning đơn giản; kèm danh sách khi nào không nên chuyển [[expedia-2018-cassandra-sang-dynamodb]].""", [
 (2018, "3. Quy mô lớn", "So sánh Cassandra và DynamoDB: replica, consistency, partition, batch, vận hành, capacity planning.", "expedia-2018-cassandra-sang-dynamodb")]),
"goldman-sachs": ("Goldman Sachs", """Mảng Transaction Banking phải chứng minh với cơ quan quản lý rằng hệ thống chạy tiếp khi mất region. Với RDS Oracle và Aurora PostgreSQL, họ chọn ứng dụng active/passive, replication bất đồng bộ và tự xây công cụ failover không phụ thuộc region chính hay IaC, kèm sync secret giữa region [[goldmansachs-2021-multi-region-rds-aurora]].""", [
 (2021, "3. Quy mô lớn", "Failover đa region cho RDS/Aurora: Lambda điều phối, CNAME theo region, mô hình black/red, sync secret.", "goldmansachs-2021-multi-region-rds-aurora")]),
"inngest": ("Inngest", """Năm 2026 Inngest chuyển queue từ Valkey (trong RAM, single-threaded) sang FoundationDB: làm phẳng mô hình từ ba cấp xuống hai, shard logic khoảng 20.000 account, dời account giữa shard, công bằng giữa tenant bằng scan có trọng số [[inngest-2026-migrate-foundationdb]].""", [
 (2026, "3. Quy mô lớn", "Queue Valkey → FoundationDB: hai cấp, logical shard, dời account, weighted + sequential scan.", "inngest-2026-migrate-foundationdb")]),
"mozilla": ("Mozilla", """Postmortem incident add-on Firefox (2019): chứng chỉ trung gian hết hạn vì team tin sai rằng Firefox bỏ qua ngày hết hạn; bản vá phải đi qua kênh thí nghiệm gắn Telemetry vì là kênh nhanh nhất [[mozilla-2019-su-co-add-ons-chung-chi]].""", [
 (2019, "4. Điều chỉnh", "Chứng chỉ ký add-on hết hạn; 8 bản system add-on và 6 dot release để vá; cần kênh cập nhật nhanh riêng.", "mozilla-2019-su-co-add-ons-chung-chi")]),
"notion": ("Notion", """Một Postgres monolith chạy 5 năm tới khi vacuum kẹt và TXID wraparound đe doạ; năm 2021 Notion shard ở application layer theo workspace ID thành 480 shard logic trên 32 DB, migrate bằng audit log, chuyển trong 5 phút bảo trì [[notion-2021-shard-postgres]]. Chính khoá workspace ID và kiến trúc nhiều isolated network sau đó giúp họ làm data residency EU theo region [[notion-2026-multi-region-data]].""", [
 (2020, "2. Tăng trưởng", "Postgres monolith: vacuum kẹt, nguy cơ TXID wraparound; quyết định shard.", "notion-2021-shard-postgres"),
 (2021, "3. Quy mô lớn", "480 shard logic / 32 DB theo workspace ID; audit log + backfill + dark read; 5 phút bảo trì.", "notion-2021-shard-postgres"),
 (2025, "3. Quy mô lớn", "Data residency EU: data lake, search, AI, logging theo region; điều phối tập trung, lọc dữ liệu trước khi rời region.", "notion-2026-multi-region-data")]),
"planetscale": ("PlanetScale", """Nhà cung cấp DB managed (Vitess, Postgres). Trong incident AWS us-east-1 tháng 10/2025, tách control plane khỏi data plane giúp DB của khách chạy tiếp khi control plane sập [[planetscale-2025-su-co-aws-us-east-1]]. Bài lịch sử shard Postgres (2026) là góc nhìn của nhà cung cấp, dẫn tới sản phẩm Neki [[planetscale-2026-lich-su-shard-postgres]].""", [
 (2025, "3. Quy mô lớn", "Incident AWS us-east-1: control plane sập, data plane chạy tiếp; giữ máy, bin-pack vtgate, reparent tránh network partition.", "planetscale-2025-su-co-aws-us-east-1"),
 (2026, "4. Điều chỉnh", "Tổng quan lịch sử shard (Vitess, PL/Proxy, Citus, Spanner) và lập luận cho shard tường minh trên Postgres thật.", "planetscale-2026-lich-su-shard-postgres")]),
"reddit": ("Reddit", """Reddit chuyển service từ EC2 Auto Scaling Group (nhiều bản app mỗi VM + sidecar, Terraform/Puppet) sang Kubernetes, giữ nguyên các trừu tượng dev đã quen; mảng Ads tụt lại và chuyển sau, từng phụ thuộc một [[reddit-2020-chuyen-sang-kubernetes]].""", [
 (2020, "3. Quy mô lớn", "Chuyển sang Kubernetes: namespace theo service, sidecar trong pod, Starlark sinh manifest; chuyển Campaign Management.", "reddit-2020-chuyen-sang-kubernetes")]),
"render": ("Render", """Nền tảng PaaS sống sót incident AWS us-east-1 (10/2025) nhờ các quyết định nhiều năm: chỉ dùng dịch vụ AWS nền tảng, tự chạy Kubernetes với control plane ngoài us-east-1, và né us-east-1 cho hạ tầng lõi [[render-2025-song-sot-su-co-aws]].""", [
 (2025, "3. Quy mô lớn", "Incident AWS us-east-1: workload chạy tiếp; giữ min ASG, ưu tiên khách trả phí; thiếu kênh liên lạc dự phòng.", "render-2025-song-sot-su-co-aws")]),
"twilio": ("Twilio", """Năm 2014 Twilio tách dữ liệu cuộc gọi đang chạy khỏi dữ liệu đã xong, đặt service trước DB, rồi shard MySQL theo AccountSid (range + lookup), tất cả không downtime nhờ shadow proxy và account flag [[twilio-2014-thay-data-pipeline]].""", [
 (2014, "2. Tăng trưởng", "Tách in-flight/post-flight; service trước DB; shard MySQL theo AccountSid; shard mới làm slave rồi tách, ID chẵn/lẻ.", "twilio-2014-thay-data-pipeline")]),
"zig": ("Zig Software Foundation", """Chiều ngược với câu chuyện quen thuộc: năm 2024 ziglang.org rời S3 + CloudFront về một máy Hetzner 36 €/tháng, chấp nhận 99% uptime và dựa vào chữ ký + mirror cộng đồng [[zig-2024-aws-sang-tu-host]].""", [
 (2024, "4. Điều chỉnh", "AWS → một máy tự host; chấp nhận SLA thấp, artifact ký bằng public key để dùng mirror.", "zig-2024-aws-sang-tu-host")]),
"zomato": ("Zomato", """Năm 2016 Zomato chuyển Food Feed từ Redis (thiếu HA phân tán khi đó) sang Cassandra; lần đầu thất bại vì EBS giới hạn IO, rollback, chuyển sang ổ cục bộ rồi migrate không downtime [[zomato-2016-feed-redis-sang-cassandra]].""", [
 (2016, "2. Tăng trưởng", "Feed Redis → Cassandra (2 DC × 3 node, khoảng 60 triệu key); dual write; EBS là bottleneck.", "zomato-2016-feed-redis-sang-cassandra")]),
})
for k, add, story in [
 ("airbnb", [(2026, "4. Điều chỉnh", "Mussel (KV store): rate limit theo request unit, load shedding theo mức quan trọng, phát hiện hot key + cache 3 giây + request coalescing.", "airbnb-2026-adaptive-traffic-kv-store")],
  " Ở data layer, kho key-value Mussel đi từ quota QPS tĩnh sang quản lý traffic thích ứng: tính phí theo chi phí thật, cắt tải theo mức quan trọng, chặn hot key [[airbnb-2026-adaptive-traffic-kv-store]]."),
 ("gocardless", [(2020, "3. Quy mô lớn", "Sập 22 phút: chứng chỉ TLS của Vault đã gia hạn nhưng chưa được nạp; envconsul kéo chết app khi gia hạn lease thất bại.", "gocardless-2020-su-co-vault-tls")],
  " Năm 2020, một chứng chỉ TLS của Vault (phụ thuộc của gần mọi service) không được nạp lại sau khi gia hạn, kéo sập toàn bộ dịch vụ 22 phút [[gocardless-2020-su-co-vault-tls]]."),
 ("zalando", [(2025, "4. Điều chỉnh", "Join event quảng cáo tự viết → Flink (checkpoint 3 phút); shadow 4 tuần + A/B; chi phí EC2 từ khoảng 80 xuống khoảng 30 €/ngày.", "zalando-2026-chuyen-sang-flink")],
  " Năm 2026 họ thay join stream tự viết (không checkpoint, phải cấp dư pod) bằng Flink, giảm chi phí hơn một nửa [[zalando-2026-chuyen-sang-flink]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
# Đợt 4 (2026-10-17): phần còn lại của các series + Uber 2025, Vitess 2022, WarpStream 2025
C.update({
"vitess": ("Vitess (PlanetScale/CNCF)", """Dự án open source, sinh ra ở YouTube khoảng 2010 khi tầng định tuyến shard được tách khỏi ứng dụng [[planetscale-2026-lich-su-shard-postgres]]. Bài 2022 giải thích bước cut-over của online schema change: đệm query bằng ACL có hạn, đổi tên bảng để ghi trở nên bất khả, bắt kịp binlog, rồi đổi tên bảng mới vào; bước nào cũng quay lui được [[vitess-2022-cut-over-online-ddl]].""", [
 (2010, "2. Tăng trưởng", "YouTube tách tầng định tuyến shard khỏi ứng dụng thành Vitess (theo bài tổng quan của PlanetScale).", "planetscale-2026-lich-su-shard-postgres"),
 (2022, "3. Quy mô lớn", "Cut-over online DDL nhiều lớp: buffering ACL 10 giây, stall 100 ms, RENAME đục lỗ, bắt kịp binlog, audit để khôi phục.", "vitess-2022-cut-over-online-ddl")]),
"warpstream": ("WarpStream", """Kafka "diskless" trên object storage. Năm 2025 ra mắt cluster đa region: agent ghi quorum 3 bucket ở 3 region, control plane trên DynamoDB Global Tables hoặc Spanner đa region với một leader được bầu; mất trọn một region mà không mất record nào (RPO=0) [[warpstream-2025-chiu-su-co-region]].""", [
 (2025, "3. Quy mô lớn", "Multi-Region Cluster: quorum 3 bucket, control plane đa region strong consistency, leader theo latency; latency tăng 80–100 ms.", "warpstream-2025-chiu-su-co-region")]),
})
for k, add, story in [
 ("eleme", [
   (2015, "2. Tăng trưởng", "Shard DB đơn hàng 2 chiều × 120 shard (9/2015 → 3/2016, 10 phút chặn ghi); message broadcast bằng RabbitMQ; bản viết lại bị architecture review bác.", "eleme-2020-giao-dich-phan-2"),
   (2016, "2. Tăng trưởng", "Team test; Robot Framework + Jenkins; performance test Locust; diễn tập lỗi Kennel tìm ra timeout và cân tải sai.", "eleme-2020-giao-dich-phan-3"),
   (2016, "3. Quy mô lớn", "Bottleneck dời sang Redis: cache API polling vô dụng làm đầy cluster mới; pipeline cập nhật cache hỏng không ai biết.", "eleme-2020-giao-dich-phan-4"),
   (2016, "3. Quy mô lớn", "Incident RabbitMQ dùng chung (client sai prefetch) → cluster riêng 7 node cho đơn hàng; hệ đơn hàng ảo bảng cơ bản + mở rộng.", "eleme-2020-giao-dich-phan-5"),
   (2016, "4. Điều chỉnh", "Tách giao dịch thuận/nghịch (và team); gộp ToB/ToD sai lầm vào dữ liệu mở rộng; tác giả: một nửa tiến hoá do incident.", "eleme-2020-giao-dich-phan-6")],
  " Series 6 phần kể tiếp: shard DB đơn hàng và message broadcast [[eleme-2020-giao-dich-phan-2]], dựng test tự động và diễn tập lỗi [[eleme-2020-giao-dich-phan-3]], vấn đề Redis và polling [[eleme-2020-giao-dich-phan-4]], incident RabbitMQ dùng chung [[eleme-2020-giao-dich-phan-5]], tách giao dịch thuận/nghịch theo domain [[eleme-2020-giao-dich-phan-6]]. Theo tác giả, một nửa quá trình tiến hoá đến từ incident."),
 ("alibaba", [
   (2016, "3. Quy mô lớn", "Hot key ở cache Tair → băm hot key ra cả cluster; giám sát theo giây, thu toàn bộ SQL.", "alibaba-2019-thap-ky-database-phan-2"),
   (2017, "4. Điều chỉnh", "Làm ấm DB/cache/ứng dụng trước 00:00; tách compute khỏi storage (Ceph, Pangu 2.0), RDMA năm 2018.", "alibaba-2019-thap-ky-database-phan-2")],
  " Phần 2 kể hot key ở cache Tair, làm ấm hệ thống trước đỉnh tải và tách compute khỏi storage năm 2017–2018 [[alibaba-2019-thap-ky-database-phan-2]]."),
 ("inngest", [(2024, "3. Quy mô lớn", "Khoảng 2 năm vá Valkey (shard theo bậc giá, Constraint API, key queue v1/v2) trước khi quyết định đổi DB.", "inngest-2026-foundationdb-phan-1")],
  " Phần 1 kể vì sao: Valkey hết RAM là cả cluster sập, có thể mất dữ liệu, single-threaded nên không bảo đảm công bằng; họ đã vá khoảng 2 năm trước khi kết luận đó là bài toán storage engine [[inngest-2026-foundationdb-phan-1]]."),
 ("uber", [(2025, "4. Điều chỉnh", "Hội tụ về Kubernetes: chuyển phiên notebook DSW từ Peloton (Mesos) qua Federator; giữ package user bằng inotify + cài lại.", "uber-2025-compute-len-kubernetes")],
  " Năm 2025 Uber đang hội tụ từ Peloton (Mesos, tự xây) về Kubernetes, ví dụ chuyển hàng nghìn phiên notebook mà không gián đoạn [[uber-2025-compute-len-kubernetes]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
LABEL = {  # (slug, năm sắp xếp, nguồn) -> nhãn hiển thị
    ("linkedin", 2013, "linkedin-2014-galene"): "2013–2014", ("meta", 2011, "meta-2013-graph-search"): "2011–2013", ("grab", 2021, "grab-2022-search-revamp"): "2021",
    ("github", 2008, "github-2021-partitioning-mysql"): "trước 2011 (\"hơn 10 năm trước\")",
    ("slack", 2014, "slack-2020-vitess"): "(đầu, năm không nêu)",
    ("segment", 2015, "segment-2018-goodbye-microservices"): "trước 2018 (năm không nêu)",
    ("segment", 2017, "segment-2018-goodbye-microservices"): "trước 2018 (năm không nêu)",
    ("segment", 2017, "segment-2017-ksuid"): "~2017 (theo wiki)",
    ("allegro", 2008, "allegro-2015-tien-hoa-kien-truc"): "2008–2009",
}
# Đợt 5 (2026-10-17)
C.update({
"capitalone": ("CapitalOne", """Bài khái niệm (2020) của CapitalOne về active-active shared-nothing ở DB layer: khác với HA, đòi ứng dụng chịu được xung đột ghi và hỏng dữ liệu âm thầm, nên hợp với cache hay session state hơn là system of record [[capitalone-2020-active-active-shared-nothing]].""", [
 (2020, "3. Quy mô lớn", "Khung chọn active-active hay active/passive cho DB layer theo loại kho; năm mẫu thiết kế.", "capitalone-2020-active-active-shared-nothing")]),
"ebay": ("eBay", """Hai bài về nhất quán và độ bền ở eBay: protocol GRIT (2019) cho giao dịch ACID xuyên microservice và nhiều DB bằng OCC + log + áp bất đồng bộ [[ebay-2019-grit-giao-dich-phan-tan]]; và các phương án chạy Kafka đa region khi event phải đúng thứ tự (2020), trong đó không phương án nào miễn phí [[ebay-2020-kafka-dr]].""", [
 (2019, "3. Quy mô lớn", "GRIT: distributed transaction xuyên microservice (OCC, commit logic, áp bất đồng bộ); hiện thực cho JanusGraph.", "ebay-2019-grit-giao-dich-phan-tan"),
 (2020, "3. Quy mô lớn", "Kafka đa region có thứ tự: 4 phương án (mirror, ghi toàn cục, active/passive, sắp lại theo version).", "ebay-2020-kafka-dr")]),
"mercari": ("Mercari", """PaymentService của Merpay (2019) giữ nhất quán thanh toán qua nhiều service bằng cách tự làm ở application layer: chia pha + state machine, idempotency key bắt buộc, bù trừ kiểu TCC, đối soát và fault injection [[mercari-2019-giao-dich-thanh-toan]].""", [
 (2019, "3. Quy mô lớn", "Thanh toán trong microservices: state machine, idempotency, compensating transaction, reconciliation.", "mercari-2019-giao-dich-thanh-toan")]),
"openai": ("OpenAI", """Hạ tầng nghiên cứu của OpenAI chạy trên Kubernetes: từ 2.500 node (2018), nơi etcd, agent giám sát và ARP cache lần lượt vỡ [[openai-2018-kubernetes-2500-node]], lên một cluster 7.500 node (2021) với API server ngoài cluster, gang scheduling và health check GPU [[openai-2021-kubernetes-7500-node]]. Năm 2023, một bug trong thư viện redis-py làm lộ dữ liệu giữa user ChatGPT qua cache dùng chung [[openai-2023-su-co-chatgpt-20-3]].""", [
 (2018, "2. Tăng trưởng", "Kubernetes 2.500 node: etcd sang SSD cục bộ, giảm poll của agent, tách etcd cho Events, anti-affinity KubeDNS.", "openai-2018-kubernetes-2500-node"),
 (2021, "3. Quy mô lớn", "Một cluster 7.500 node: network pod native, 5 API server, EndpointSlices, preflight GPU, team taints, gang scheduling.", "openai-2021-kubernetes-7500-node"),
 (2023, "3. Quy mô lớn", "Incident ChatGPT 20/3: kết nối Redis bẩn khi request bị huỷ trả dữ liệu của user khác; thêm kiểm tra chủ sở hữu.", "openai-2023-su-co-chatgpt-20-3")]),
"stripe": ("Stripe", """Khoảng 2.000 shard MongoDB với hơn 40 kiểu bố trí; năm 2026 Stripe thay tự sửa dạng plugin bằng tìm đường (BFS rồi Dijkstra) trên state machine của shard, mô phỏng bằng chính code Temporal, giảm 30% số lần gọi on-call engineer [[stripe-2026-tu-sua-fleet-database]].""", [
 (2026, "4. Điều chỉnh", "Auto-remediation fleet MongoDB: đồ thị trạng thái + bất biến an toàn, BFS → Dijkstra, sửa một phần.", "stripe-2026-tu-sua-fleet-database")]),
"triggerdev": ("Trigger.dev", """Nền tảng background job chạy trên Postgres. Năm 2024 vacuum bị chặn vì xmin horizon kẹt làm bảng queue (Graphile Worker) đầy dead tuple và CPU 99%; failover mới gỡ được [[triggerdev-2024-xmin-horizon-vacuum]]. Năm 2026, để nâng cấp cluster Aurora 56 TB mà không downtime, họ để dữ liệu nguội ở lại, đưa run mới và control plane sang PlanetScale, định tuyến theo ID [[triggerdev-2026-nang-cap-db-56tb]].""", [
 (2024, "2. Tăng trưởng", "Incident CPU 99%: dead tuple trong queue trên Postgres, vacuum kẹt; failover dưới 60 giây.", "triggerdev-2024-xmin-horizon-vacuum"),
 (2026, "3. Quy mô lớn", "56 TB, 250 GB/ngày: tách nóng/lạnh, ID mới định tuyến, PgBouncer cutover (lần 1 thất bại, lần 2 thành công).", "triggerdev-2026-nang-cap-db-56tb")]),
"zerodha": ("Zerodha", """Công ty môi giới chứng khoán Ấn Độ, khách tăng hơn 3 lần trong một năm (2020–2021). Theo CTO, họ trụ được nhờ các nguyên tắc lẽ thường: interface ổn định, viết lại thường xuyên (ticker viết lại ít nhất 5 lần), đóng băng tính năng để dọn nợ, PubSub giữa phòng ban, tự host phần mềm open source [[zerodha-2021-scale-bang-le-thuong]].""", [
 (2015, "2. Tăng trưởng", "Ra mắt Kite (Python) với khoảng 1.000 user đồng thời; API sạch sau thành Kite Connect.", "zerodha-2021-scale-bang-le-thuong"),
 (2021, "3. Quy mô lớn", "Hơn 1 triệu user đồng thời; ticker và Console viết lại bằng Go; tự host FOSS.", "zerodha-2021-scale-bang-le-thuong")]),
})
for k, add, story in [
 ("cloudflare", [(2010, "1. Khởi đầu", "Ra mắt với một nhà cung cấp transit, reverse proxy cài bằng đổi nameserver.", "cloudflare-2026-500-tbps-16-nam"),
                 (2026, "3. Quy mô lớn", "500 Tbps ở hơn 330 thành phố; chống DDoS tự động bằng XDP/eBPF trên mọi server (chặn 31,4 Tbps năm 2025).", "cloudflare-2026-500-tbps-16-nam")],
  " Nhìn lại 16 năm: từ một transit provider (2010) tới 500 Tbps năng lực, chống DDoS tự động ngay trên từng server [[cloudflare-2026-500-tbps-16-nam]]."),
 ("twilio", [(2017, "3. Quy mô lớn", "Ratequeue (queue + rate limit trên Redis shard): failover tự động khoảng 1 phút, chaos test mỗi 4 giờ trên staging.", "twilio-2017-ratequeue")],
  " Năm 2017, hệ queue Ratequeue chuyển từ failover tay (20 phút trở lên) sang tự động khoảng 1 phút, kiểm chứng bằng chaos test định kỳ [[twilio-2017-ratequeue]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
# Đợt 6 (2026-10-17)
C.update({
"railway": ("Railway", """Nền tảng PaaS tự vận hành datacenter, mỗi site nối ít nhất ba nhà mạng Tier 1. Incident 2/7/2026: ngắt một nhà mạng hỏng làm một site thế hệ đầu (nhận default route từ nhà mạng) mất internet 20 phút; sau đó kết nối storage kẹt trên network quản trị chậm và hàng nghìn tunnel giữ địa chỉ sai dù network đã lành, kéo suy giảm thành khoảng 2 giờ [[railway-2026-su-co-us-east]].""", [
 (2026, "3. Quy mô lớn", "Incident US East: mất default route 20 phút; kết nối storage và tunnel kẹt trạng thái sai; chuyển site cũ sang tự sinh default route.", "railway-2026-su-co-us-east")]),
"walmart": ("Walmart", """Nhiều team ở Walmart dùng Cassandra làm nguồn chính (hàng chục tới hàng trăm nghìn ops/giây). Năm bài học (2017): shard key nhân tạo chống partition lệch, tách Solr khỏi Cassandra, không đọc/ghi cả hàng, cẩn thận với collection (tombstone), tinh chỉnh driver [[walmart-2017-scale-cassandra]].""", [
 (2017, "2. Tăng trưởng", "Năm cái bẫy khi scale Cassandra: shard key cho partition, SolrCloud riêng, ghi theo trường, Set thay List, driver.", "walmart-2017-scale-cassandra")]),
"riot-games": ("Riot Games", """Chat League of Legends (2015): cluster Erlang theo region, mỗi node tự trị, bảng định tuyến nhân bản trong Mnesia và tự lành sau netsplit; viết lại 10% phần nóng bằng C [[riotgames-2015-chat-phan-2-servers]]. Kho dữ liệu chuyển từ MySQL (chỉ scale dọc, SPOF, migration cần downtime) sang Riak đặt ngay trên máy chat, giải xung đột bằng CRDT [[riotgames-2015-chat-phan-3-persistence]].""", [
 (2015, "3. Quy mô lớn", "Server chat: Erlang + C, Mnesia nhân bản, tự lành sau netsplit; khoảng 1 tỷ event/ngày, năm số 9.", "riotgames-2015-chat-phan-2-servers"),
 (2015, "3. Quy mô lớn", "Lưu trữ chat: MySQL (primary/backup/ETL) sang Riak co-locate, CRDT; một nửa người chơi đã chuyển cuối 2015.", "riotgames-2015-chat-phan-3-persistence")]),
"yelp": ("Yelp", """Kafka của Yelp (hàng chục tỷ message/ngày) chuyển từ EC2 + Puppet lên PaaS nội bộ PaaSTA trên Kubernetes với operator tự viết và Cruise Control (2021) [[yelp-2021-kafka-on-paasta-phan-1]]; migration không downtime bằng cách gấp đôi broker rồi dời partition qua Cruise Control, darklaunch trước (2022) [[yelp-2022-kafka-on-paasta-phan-2]].""", [
 (2021, "3. Quy mô lớn", "Kafka on PaaSTA: broker thành pod với EBS gắn lại được, operator + Cruise Control; dựng cluster nhanh gấp đôi.", "yelp-2021-kafka-on-paasta-phan-1"),
 (2022, "3. Quy mô lớn", "Migrate từ EC2: hai đường vào, gấp đôi broker, remove_broker từng cái, rollback bằng git revert Terraform.", "yelp-2022-kafka-on-paasta-phan-2")]),
"line": ("LINE (LY Corp)", """Năm 2026 LY Corp thêm mã hoá đầu-cuối giữa producer và consumer cho một topic Kafka tới 1 triệu message/giây: mã hoá từng record qua interceptor, KEK dùng chung để header không phình, consumer hiểu cả hai định dạng deploy trước rồi producer bật dần 1% → 100% [[line-2026-e2ee-kafka]].""", [
 (2026, "3. Quy mô lớn", "E2EE cho Kafka: DEK/KEK, plaintext fallback, rollout theo tỉ lệ trong hai tuần, key rotation chồng lấn; CPU tăng dưới khoảng 1%.", "line-2026-e2ee-kafka")]),
"flyio": ("Fly.io", """Fly.io khởi đầu (2019) là nền tảng edge app không có lưu trữ bền, từ chối làm database hơn 300 ngày. Họ thêm volume rồi ra Fly Postgres (2021) như một "automated database": một app Postgres HA (Stolon + Consul) chạy trên chính nền tảng; Consul thành gót chân Achilles nên thay proxy bằng HAProxy hỏi thẳng từng node [[flyio-2022-fly-postgres]].""", [
 (2019, "1. Khởi đầu", "Nền tảng edge app không có lưu trữ bền; dữ liệu thật ở us-east-1.", "flyio-2022-fly-postgres"),
 (2021, "2. Tăng trưởng", "fly pg create: cluster Postgres 2 node với Stolon + Consul; sau đó HAProxy định tuyến theo health check, Consul đặt gần primary, backup bằng snapshot volume.", "flyio-2022-fly-postgres")]),
"neon": ("Neon", """Postgres serverless tách storage và compute, mỗi compute một pod Kubernetes. Incident 5/2025 ở us-east-1: compute rảnh không được tắt, subnet (cỡ nhỏ vì là region đời đầu) hết IP do hành vi giữ dư IP của AWS CNI; đổi cấu hình CNI giữa incident và revert sau đó tạo thêm lỗi [[neon-2025-aws-cni-outage]].""", [
 (2025, "3. Quy mô lớn", "Incident IP: 500 pod mới/phút, 12.000 IP; WARM_ENI_TARGET giữ dư, WARM_IP_TARGET=1 chặn tạo pod 30 giây sau mỗi lần xoá.", "neon-2025-aws-cni-outage")]),
"google": ("Google", """Năm 2020 Google Meet tăng 30 lần trong khoảng ba tháng vì COVID-19. SRE chạy một incident kéo dài cho rủi ro năng lực: năm workstream, dự báo thay cho xu hướng lịch sử, task "béo" hơn để giảm overhead, nút giảm chất lượng dựng sẵn, tự động hoá việc tăng năng lực [[google-2020-meet-30x]].""", [
 (2020, "3. Quy mô lớn", "Meet 30x: incident cho rủi ro năng lực, task cỡ 4x xử lý 1,8 lần request, HD→SD làm lối thoát, hơn 100 triệu người/ngày.", "google-2020-meet-30x")]),
})
for k, add, story in [
 ("canva", [(2026, "3. Quy mô lớn", "Worker Backpressure trong thư viện queue: tự lùi theo tỉ lệ lỗi so với set point; DLQ tăng 1 và 22 message trong hai incident.", "canva-2026-worker-backpressure")],
  " Năm 2026 họ dựng Worker Backpressure vào thư viện queue chung: worker tự giảm số message kéo về khi dependency lỗi và tự tăng lại khi hồi; qua hai incident thật DLQ gần như không tăng, không ai bị gọi [[canva-2026-worker-backpressure]]."),
 ("atlassian", [(2026, "3. Quy mô lớn", "StreamHub từ Kinesis sang Kafka (MSK) với Tiered Storage; 150 tỷ event/ngày; quota, quarantine, failover cluster, companion region.", "atlassian-2026-streamhub-kinesis-sang-kafka")],
  " Năm 2026, StreamHub từ khoảng 22 tỷ lên 150 tỷ event/ngày, chuyển từ Kinesis (giá theo shard) sang Kafka trên MSK với Tiered Storage, rồi gia cố sau nhiều incident của dịch vụ managed: headroom theo hottest broker, quota, runbook failover không phụ thuộc control plane [[atlassian-2026-streamhub-kinesis-sang-kafka]]."),
 ("monzo", [(2024, "3. Quy mô lớn", "Queue trên Kafka: client library cho 400+ service, dead letter + retry theo consumer group, song song trong partition.", "monzo-2024-queue-tren-kafka")],
  " Messaging chuyển từ NSQ (không bền) sang Kafka; một client library biến Kafka thành queue bằng cách bỏ thứ tự, có dead letter và xử lý song song trong partition (2024) [[monzo-2024-queue-tren-kafka]]."),
 ("zalando", [(2025, "3. Quy mô lớn", "Incident search: client nội bộ gửi aggregation trên SKU làm sập cluster Elasticsearch; tách thị trường, rate limit theo loại client.", "zalando-2025-query-tu-dos-search")],
  " Cũng năm 2025, một client nội bộ hợp lệ với vài chục query aggregation mỗi giây đã \"DoS\" cluster Elasticsearch của search [[zalando-2025-query-tu-dos-search]]."),
 ("allegro", [(2023, "4. Điều chỉnh", "Database Azure SQL 3 TB: export ra archive, shrink, rebuild index; chi phí từ gần €3.000 xuống khoảng €125/tháng.", "allegro-2023-3tb-xuong-100gb")],
  " Năm 2023, một database Azure SQL 3 TB (phần lớn dữ liệu lịch sử) được export sang tầng archive và thu nhỏ, giảm chi phí gần 30 lần [[allegro-2023-3tb-xuong-100gb]]."),
 ("wix", [(2022, "3. Quy mô lớn", "Thư viện cache xuyên region: DynamoDB Global Table + CDC qua Kafka cập nhật cache trong pod ở mọi region.", "wix-2022-cache-cross-region")],
  " Năm 2022, sau khi bỏ cách dựng cache từ Kafka compact topic (khởi động pod quá chậm), họ làm thư viện cache chung trên DynamoDB Global Table với CDC phát qua Kafka [[wix-2022-cache-cross-region]]."),
 ("inngest", [(2026, "3. Quy mô lớn", "Incident 18/9: hard delete cascade + retry giữ lock làm cạn PgBouncer dùng chung; chuyển sang soft delete, cô lập pool.", "inngest-2026-su-co-thang-9")],
  " Tháng 9/2026, một lệnh hard delete account cascade qua hàng chục bảng cùng các retry đã làm cạn PgBouncer dùng chung, cả nền tảng mất DB hai đợt [[inngest-2026-su-co-thang-9]]."),
 ("coinbase", [(2026, "3. Quy mô lớn", "Incident 14/7: config trùng tên resource làm sập Istio ingress gateway khoảng 50 phút; rollback vướng circular dependency.", "coinbase-2026-postmortem-thang-7")],
  " Tháng 7/2026, một thay đổi cấu hình trùng tên resource làm sập ingress gateway của cluster Kubernetes dùng chung khoảng 50 phút; công cụ deploy cũng đi qua gateway đó nên rollback phải dùng đường break-glass [[coinbase-2026-postmortem-thang-7]]."),
 ("mozilla", [(2022, "3. Quy mô lớn", "Firefox treo gần 2 giờ: GCP âm thầm bật HTTP/3 mặc định, lộ bug header chữ thường trong ngăn xếp network.", "mozilla-2022-firefox-outage")],
  " Năm 2022, GCP âm thầm đổi mặc định sang HTTP/3 làm lộ một bug lặp vô hạn trong ngăn xếp network, Firefox treo toàn cầu gần 2 giờ [[mozilla-2022-firefox-outage]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
# Đợt 7 (2026-10-17)
C.update({
"salesforce": ("Salesforce", """Cloud Atlas là kho dữ liệu định danh toàn cầu phía sau phần lớn việc xác thực của Salesforce, mục tiêu five nines. Năm 2026 họ bỏ rate limit theo từng instance (sai khi autoscale, không thấy tổng tải của khách) và tránh rate limit tập trung (thêm điểm hỏng), chuyển sang load shedding theo queue time và quota toàn cục không cần coordinator [[salesforce-2026-load-shedding-tier-0]].""", [
 (2026, "3. Quy mô lớn", "Load shedding theo queue time, ưu tiên đăng nhập; quota toàn cục chia sẻ giữa server, chống noisy neighbor.", "salesforce-2026-load-shedding-tier-0")]),
"algolia": ("Algolia", """Search-as-a-service đặt mục tiêu 99,9999%. Năm 2015 họ coi DNS là điểm hỏng: API client tự viết dùng hai tên miền ở hai nhà cung cấp DNS và hai TLD, chỉ dùng đường phụ khi đường chính lỗi [[algolia-2015-dns-fallback]].""", [
 (2015, "2. Tăng trưởng", "DNS fallback trong API client: algolia.net (NSONE) chính, algolianet.com (Route53) dự phòng.", "algolia-2015-dns-fallback")]),
"booking": ("Booking.com", """Booking.com scale đọc bằng hàng nghìn slave MySQL (2014). Crash-safe replication của MySQL 5.6 tải lại binlog từ master sau mỗi lần khởi động, đè lên network card của master; họ đặt Binlog Server cục bộ trên slave để phục hồi không chạm master [[booking-2014-crash-safe-replication]].""", [
 (2014, "2. Tăng trưởng", "Hàng nghìn slave MySQL; Binlog Server cục bộ để relay log recovery không tải lại từ master.", "booking-2014-crash-safe-replication")]),
"trivago": ("trivago", """Service PSE-kafka đẩy giá khách sạn sang dịch vụ Ads bị consumer lag kéo dài (19 incident P1) dù CPU chỉ 10%. Năm 2026 một đợt điều tra tìm ra ba bottleneck cùng lúc (consumer tự viết từ 2019, độ trễ cố ý trong RAM, pool gRPC nhỏ); sửa cả ba thì pod từ 60 xuống 6 [[trivago-2026-kafka-consumer-chi-phi]].""", [
 (2019, "2. Tăng trưởng", "Thêm consume Kafka cho PSE-kafka bằng consumer reactive tự viết (reactor-kafka chưa ổn định).", "trivago-2026-kafka-consumer-chi-phi"),
 (2026, "4. Điều chỉnh", "Sửa lag: reactor-kafka, bỏ delay 75 giây, nới pool gRPC; 60 → 6 pod, khởi động 60 → 10 giây.", "trivago-2026-kafka-consumer-chi-phi")]),
"zillow": ("Zillow", """Dữ liệu bất động sản trước nằm trong SQL Server với cache tự làm. Năm 2016 Zillow chuyển sang nghĩ theo event stream: một producer tự viết full extract rồi lấy phần thay đổi mỗi giây, đẩy qua Kinesis Firehose vào data lake S3 [[zillow-2016-streaming-data]].""", [
 (2016, "2. Tăng trưởng", "Từ bảng SQL Server sang event stream: Kinesis Firehose → S3 data lake, delta có checkpoint trong DynamoDB.", "zillow-2016-streaming-data")]),
"upstash": ("Upstash", """Nhà cung cấp Redis serverless. Sau vụ mất một AZ của AWS tháng 5/2026, họ mô tả failover multi-AZ: bầu replica có số thứ tự ghi cao nhất, từ chối promote bản thiếu, trộn sau split-brain, backpressure lên ghi khi replica trễ, read-your-writes khi đọc replica [[upstash-2026-redis-khi-mat-az]].""", [
 (2026, "3. Quy mô lớn", "Multi-AZ Redis: bầu theo sequence, tạm dừng ghi nếu không có bản đủ mới, DNS biết HA, đọc cục bộ theo AZ.", "upstash-2026-redis-khi-mat-az")]),
"redpanda": ("Redpanda", """Streaming tương thích Kafka, Redpanda Cloud chạy BYOC trên ba cloud. Trong incident GCP 12/6/2025, theo Redpanda, hàng trăm cluster không bị ảnh hưởng vì không có metadata hay dịch vụ quan trọng nằm ngoài cluster (cell-based); chỉ alerting thuê ngoài mất thông báo [[redpanda-2025-su-co-gcp]].""", [
 (2025, "3. Quy mô lớn", "Incident GCP: cell-based, NVMe cục bộ, RF ≥ 3; một cluster staging mất node; observability tự host.", "redpanda-2025-su-co-gcp")]),
"doximity": ("Doximity", """Mọi app Rails dùng Kafka qua gem nội bộ dox-messaging. Năm 2022 họ thay ruby-kafka (heartbeat chung thread, gây rebalancing storm) bằng rdkafka trên librdkafka mà giữ nguyên interface; qua đợt segfault khi rollout, throughput consumer tăng vài lần [[doximity-2022-ruby-kafka]].""", [
 (2022, "2. Tăng trưởng", "dox-messaging: ruby-kafka → rdkafka; producer registry lazy-load; consumer tối thiểu 400.000 message/phút.", "doximity-2022-ruby-kafka")]),
})
for k, add, story in [
 ("atlassian", [(2026, "3. Quy mô lớn", "Events rail giao webhook: hơn 10 tỷ event/tháng, matching và delivery tách bằng queue, công bằng bốn lớp.", "atlassian-2026-events-rail-webhook")],
  " Cùng năm, events rail giao webhook tới app Forge (hơn 10 tỷ event/tháng, tăng khoảng 18%/tháng) tách matching khỏi delivery bằng queue và dựng công bằng giữa tenant theo nhiều lớp [[atlassian-2026-events-rail-webhook]]."),
 ("notion", [(2026, "3. Quy mô lớn", "DLQ Explorer: query dead task bằng Athena trên S3 theo cell, re-enqueue có lý do và lịch sử.", "notion-2026-dlq-explorer")],
  " Với job queue nền, họ dựng DLQ Explorer để xem và replay task chết mà không cần quyền S3 trực tiếp (2026) [[notion-2026-dlq-explorer]]."),
 ("wix", [(2020, "3. Quy mô lớn", "Phần 1 của sáu mẫu event-driven trên Kafka (hơn 1.400 microservice): consume and project, event-driven tới trình duyệt, KV trong RAM bằng compacted topic.", "wix-2020-6-event-driven-patterns-phan-1"),
          (2020, "3. Quy mô lớn", "Phần 2: schedule and forget, events in transactions (exactly-once), atomic KV store đếm batch.", "wix-2020-6-event-driven-patterns-phan-2")],
  " Năm 2020, team data-streams tổng kết sáu mẫu event-driven trên Kafka cho hơn 1.400 microservice [[wix-2020-6-event-driven-patterns-phan-1]] [[wix-2020-6-event-driven-patterns-phan-2]]."),
 ("inngest", [(2024, "2. Tăng trưởng", "Tháng 10/2024: bảy incident khi nâng cấp queue (Key Queues, NATS, hot queue shard); dời account giữa shard.", "inngest-2024-queue-retrospective-thang-10")],
  " Trước đó, tháng 10/2024, một loạt nâng cấp queue cho ra bảy incident; họ shard queue và dời account giữa shard theo lô [[inngest-2024-queue-retrospective-thang-10]]."),
 ("neon", [(2026, "4. Điều chỉnh", "Sau hai incident control plane: chuẩn postmortem Databricks, hơn 30 bản sửa, điểm rủi ro cho mỗi thay đổi.", "neon-2026-cai-thien-do-tin-cay")],
  " Năm 2026, sau hai incident control plane trong một tuần, Neon áp chuẩn postmortem của Databricks và gắn điểm rủi ro cho mọi thay đổi [[neon-2026-cai-thien-do-tin-cay]]."),
 ("cloudflare", [(2025, "4. Điều chỉnh", "Workers KV: sau incident nhà cung cấp 12/6, thêm backend riêng (distributed DB + R2), ghi đua hai bên, đối soát ba lớp.", "cloudflare-2025-workers-kv-thiet-ke-lai")],
  " Cùng năm, Workers KV (vừa rút về một nhà cung cấp lưu trữ) sập theo nhà cung cấp đó ngày 12/6/2025; họ dựng backend thứ hai trên hạ tầng của mình [[cloudflare-2025-workers-kv-thiet-ke-lai]]."),
 ("monzo", [(2020, "3. Quy mô lớn", "Autoscaling: ba chế độ ghép VPA/HPA trong công cụ nền tảng; rate limit eviction, PDB.", "monzo-2020-autoscaling")],
  " Năm 2020, nền tảng tự lo kích thước service bằng VPA và HPA với ba chế độ [[monzo-2020-autoscaling]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
# Đợt 8 (2026-10-17)
C.update({
"grammarly": ("Grammarly", """Hạ tầng AWS ban đầu một region, mỗi team một tài khoản và một VPC, nối bằng peering. Năm 2021, để đưa model và API gần user và đạt chuẩn tuân thủ, họ chuyển sang mỗi tài khoản một môi trường của một project, Transit Gateway với route tổng hợp theo region, tài khoản tạo tự động trong khoảng hai giờ [[grammarly-2021-aws-nhieu-region]].""", [
 (2021, "3. Quy mô lớn", "Từ tài khoản theo team, một region sang tài khoản theo môi trường/project, Transit Gateway, sẵn sàng cho ít nhất 5 region.", "grammarly-2021-aws-nhieu-region")]),
"instacart": ("Instacart", """Năm 2020, để bật mã hoá at-rest cho RDS Postgres vài TB mà không downtime nhiều giờ, Instacart dựng replica logic từ snapshot (đẩy vị trí replication khớp LSN của snapshot) thay vì copy toàn bộ; cách này về sau dùng cho nâng cấp, đổi schema lớn và tạo shard logic [[instacart-2020-logical-replica-tu-snapshot]].""", [
 (2020, "3. Quy mô lớn", "Replica logic từ snapshot RDS: không copy lại, hơn hai chục lần dùng (mã hoá, nâng cấp, shard logic).", "instacart-2020-logical-replica-tu-snapshot")]),
})
for k, add, story in [
 ("atlassian", [(2026, "3. Quy mô lớn", "AOSC: resharding và đổi mapping OpenSearch online (backfill + changes snapshot + alias), hơn 300 cluster, 1,7 PB.", "atlassian-2026-opensearch-aosc")],
  " Phía search, hơn 300 cluster OpenSearch (1,7 PB) được đổi shard và mapping online bằng plugin AOSC tự viết, chặn ghi chỉ vài giây [[atlassian-2026-opensearch-aosc]]."),
 ("github", [(2026, "4. Điều chỉnh", "Search HA cho GitHub Enterprise Server: bỏ cluster Elasticsearch trải hai node, dùng cluster một node + Cross Cluster Replication.", "github-2026-search-ha-ghes")],
  " Năm 2026, bản tự host GitHub Enterprise Server bỏ cluster Elasticsearch trải qua primary và replica (gây khoá khi bảo trì) để dùng Cross Cluster Replication [[github-2026-search-ha-ghes]]."),
 ("gocardless", [(2020, "3. Quy mô lớn", "Nandi: DSL migration chỉ cho thao tác an toàn về lock, phân tích tĩnh, gần 600 migration.", "gocardless-2020-postgres-migration-rails")],
  " Bài học về queue lock dẫn tới Nandi (khoảng 2020), một compiler migration chỉ cho phép thao tác an toàn [[gocardless-2020-postgres-migration-rails]]."),
 ("inngest", [(2023, "2. Tăng trưởng", "Workflow engine: step bền, sleep, waitForEvent, cancelOn; mỗi hàm hai queue, worker shared-nothing.", "inngest-2023-durable-workflow-khong-can-queue")],
  " Bài khái niệm năm 2023 mô tả workflow engine giấu queue khỏi developer [[inngest-2023-durable-workflow-khong-can-queue]]."),
 ("pinterest", [(2021, "3. Quy mô lớn", "Ads streaming: hai pipeline Kafka Streams hot-hot, Health Monitor, chuyển tự động có grace period.", "pinterest-2021-ads-streaming-ha")],
  " Mảng quảng cáo chạy hai pipeline Kafka Streams hot-hot cho ngân sách và pacing, tự chuyển theo health (2021) [[pinterest-2021-ads-streaming-ha]]."),
 ("quora", [(2013, "2. Tăng trưởng", "Cron từ một máy sang worker phân tán giữ chỗ job trong bảng trung tâm, tự đặt lại job mồ côi.", "quora-2013-distributed-cron")],
  " Từ sớm (khoảng 2013), cron chạy trên một máy được thay bằng hệ cron phân tán dựa trên một bảng trung tâm [[quora-2013-distributed-cron]]."),
 ("railway", [(2022, "2. Tăng trưởng", "Logs V2: bỏ polling Docker mỗi 2 giây; Vector + GCS, gRPC stream tới frontend.", "railway-2022-logs-v2")],
  " Trước đó (2022), log của hơn 500.000 deployment chuyển từ polling Docker sang một log service tập trung [[railway-2022-logs-v2]]."),
 ("soundcloud", [(2016, "3. Quy mô lớn", "Circuit breaker từ n lỗi liên tiếp cho cả service sang tỉ lệ trong cửa sổ, theo từng instance (Finagle).", "soundcloud-2016-lessons-in-resilience")],
  " Ở tầng RPC, circuit breaker được làm lại trên Finagle để theo từng instance và tỉ lệ lỗi (khoảng 2016) [[soundcloud-2016-lessons-in-resilience]]."),
 ("upstash", [(2026, "3. Quy mô lớn", "QStash: pool Redis, process đối xứng; dừng fetch khi gần OOM, HostBlocker, log SQLite → Elasticsearch.", "upstash-2026-qstash-tin-cay")],
  " QStash (2026) thêm backpressure theo bộ nhớ và chặn tạm endpoint treo của khách [[upstash-2026-qstash-tin-cay]]."),
 ("yelp", [(2020, "3. Quy mô lớn", "Operator Cassandra trên Kubernetes: reconcile, scale từng pod, etcd lock giữa region.", "yelp-2020-cassandra-kubernetes-operator"),
           (2021, "3. Quy mô lớn", "Failover hai region: mỗi service luôn đủ container cho 2x traffic, autotuned defaults.", "yelp-2021-failover-strategy")],
  " Trước Kafka, Cassandra đã lên Kubernetes bằng operator (2020) [[yelp-2020-cassandra-kubernetes-operator]]; failover giữa hai region dựa trên năng lực dư nằm sẵn trong mọi container và tài nguyên tự chỉnh (2021) [[yelp-2021-failover-strategy]]."),
 ("planetscale", [(2025, "3. Quy mô lớn", "Bài khái niệm: logical slot của Postgres ràng buộc failover với CDC; GTID của MySQL thì không.", "planetscale-2025-postgres-ha-cdc")],
  " Một bài khái niệm khác (2025) so sánh CDC và HA giữa Postgres và MySQL [[planetscale-2025-postgres-ha-cdc]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
# Đợt 9 (2026-10-17)
C.update({
"yahoo": ("Yahoo", """Yahoo tạo BookKeeper năm 2009 làm WAL cho HDFS: một kho log tuần tự nhân bản theo quorum trên phần cứng phổ thông, metadata trong ZooKeeper. Đến 2015 nó là lớp lưu bền cho Cloud Messaging Service đa tenant (hơn 60 ứng dụng, khoảng 10 tỷ message/ngày, hơn 10 data center) [[yahoo-2015-bookkeeper]].""", [
 (2009, "2. Tăng trưởng", "BookKeeper: log nhân bản theo quorum, ban đầu làm WAL cho HDFS.", "yahoo-2015-bookkeeper"),
 (2015, "3. Quy mô lớn", "Cloud Messaging Service trên BookKeeper: 10 tỷ message/ngày, 250+ server, 25.000 queue.", "yahoo-2015-bookkeeper")]),
"dream11": ("Dream11", """Fantasy sports với hơn 100 triệu user, traffic dồn theo từng trận đấu nhanh hơn autoscaling phản ứng. Dream11 dự báo concurrency theo giờ, kiểm năng lực bằng game day, rồi scale chủ động theo bậc trước, trong và sau trận; theo bài chi phí hạ tầng giảm một nửa [[dream11-2021-scale-in-scale-out]].""", [
 (2021, "3. Quy mô lớn", "Scale theo dự báo (XGBoost) và bậc sự kiện thay cho autoscaling; 5,5 triệu user đồng thời.", "dream11-2021-scale-in-scale-out")]),
"medium": ("Medium", """Năm 2015 Medium gặp throttle trên DynamoDB dù tổng capacity còn dư, vì capacity bị chia cho các partition ẩn; họ tự dựng access log qua ELK để tìm hot key [[medium-2015-hotspot-dynamodb]].""", [
 (2015, "2. Tăng trưởng", "Phát hiện hot key trên DynamoDB bằng access log tự ghi + ELK.", "medium-2015-hotspot-dynamodb")]),
"achievers": ("Achievers", """Để mở rộng sang nhiều region với data residency và có failover giữa các cluster GKE, Achievers chuyển từ Kong sang Istio làm cả gateway lẫn service mesh (migration xong cuối 2020) và gặp một loạt vấn đề do sidecar [[achievers-2022-service-mesh-phan-1]].""", [
 (2019, "2. Tăng trưởng", "Bắt đầu dùng Kubernetes với Kong làm API gateway.", "achievers-2022-service-mesh-phan-1"),
 (2020, "3. Quy mô lớn", "Istio multi-cluster thay Kong: locality failover, mTLS; sửa thứ tự sidecar, ngưỡng HPA, 503 do SIGTERM.", "achievers-2022-service-mesh-phan-1")]),
})
for k, add, story in [
 ("vitess", [(2022, "3. Quy mô lớn", "VTOrc: orchestrator gốc của Vitess, dùng topology server và shard lock.", "vitess-2022-vtorc"),
             (2026, "4. Điều chỉnh", "EmergencyReparentShard v25: bỏ qua tablet không thể thắng, sắp theo quan hệ trội GTID, split-brain do người chọn.", "vitess-2026-emergency-reparent")],
  " Failover tự động do VTOrc đảm nhận từ 2022 [[vitess-2022-vtorc]]; năm 2026 ERS được làm cứng để không thất bại vì một replica trễ và không tự chọn bên khi split-brain [[vitess-2026-emergency-reparent]]."),
 ("alibaba", [(2026, "3. Quy mô lớn", "Bài nhà cung cấp: HA của PolarDB-X (Paxos, 2 replica + logger), topology theo mức rủi ro.", "alibaba-2026-polardb-x-ha")],
  " Bài năm 2026 của Alibaba Cloud mô tả HA của PolarDB-X theo mức rủi ro và RPO/RTO [[alibaba-2026-polardb-x-ha]]."),
 ("allegro", [(2024, "3. Quy mô lớn", "Circuit breaker theo phương thức thanh toán, nuôi bằng event, tự ẩn phương thức hỏng.", "allegro-2024-circuit-breaker")],
  " Năm 2024, circuit breaker được dùng cho quyết định nghiệp vụ: tự ẩn phương thức thanh toán đang hỏng [[allegro-2024-circuit-breaker]]."),
 ("zalando", [(2024, "3. Quy mô lớn", "es-operator kẹt khi scale Elasticsearch theo lịch: retry không huỷ được, node zombie.", "zalando-2024-autoscale-elasticsearch")],
  " Năm 2024, việc scale Elasticsearch theo lịch bị kẹt ba sáng liên tiếp vì hai bug của operator [[zalando-2024-autoscale-elasticsearch]]."),
 ("twilio", [(2011, "2. Tăng trưởng", "Nguyên tắc HA: five nines cần tự phục hồi; lưu trữ dữ liệu là bài toán khó nhất.", "twilio-2011-ha-cloud")],
  " Từ 2011 Twilio đã nêu nguyên tắc: five nines nghĩa là người không thể nằm trong vòng khắc phục, và lưu trữ dữ liệu là phần khó nhất [[twilio-2011-ha-cloud]]."),
 ("neon", [(2024, "3. Quy mô lớn", "Bài khái niệm: database-per-user với môi trường cô lập cho từng khách.", "neon-2024-database-per-user")],
  " Một bài khái niệm năm 2024 bàn database-per-user với môi trường cô lập cho từng khách [[neon-2024-database-per-user]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
# Đợt 10 (2026-10-17)
C.update({
"deno": ("Deno", """Deno chạy code ở nhiều region qua Deno Deploy, và theo Deno, compute phân tán thì dữ liệu cũng phải phân tán. Năm 2023 họ dựng Deno KV trên FoundationDB, thêm một transaction layer chỉ có giao dịch không tương tác và thực thi suy đoán [[deno-2023-deno-kv-internals]]. Cùng năm, một đợt DDoS vào website làm sập luôn registry module chạy chung chỗ, cho thấy coupling giữa website và hạ tầng của cả hệ sinh thái [[deno-2023-deploy-postmortem]].""", [
 (2023, "2. Tăng trưởng", "DDoS vào deno.com kéo sập registry deno.land/x 90 phút; isolation giữa deployment giữ tenant khác an toàn.", "deno-2023-deploy-postmortem"),
 (2023, "2. Tăng trưởng", "Deno KV trên FoundationDB: transaction layer sequencer → evaluator → writer, giao dịch không tương tác.", "deno-2023-deno-kv-internals")]),
"gojek": ("Gojek", """Dịch vụ tìm tài xế của Gojek đi từ Postgres (không chịu được vị trí cập nhật liên tục) sang Redis, rồi khi GoFood và Logistics tăng trưởng thì phải scale ngang: đẩy đọc sang replica nhờ lệnh EVAL_RO họ đề xuất cho Redis, chia query geo cho nhiều node, chấp nhận kết quả một phần khi hết timeout [[gojek-2022-geo-search-10x]].""", [
 (2022, "2. Tăng trưởng", "Geo-search scale ngang trên Redis Cluster: EVAL_RO, scatter-gather, best effort; 600k ghi + 200k tìm/phút.", "gojek-2022-geo-search-10x")]),
"tigerbeetle": ("TigerBeetle", """TigerBeetle là database chỉ cho OLTP kiểu debit/credit. Bài 2026 (bản viết của một talk) lập luận rằng scale là khả năng sống sót, rằng sharding thua scale dọc khi có tranh chấp, và đề xuất "diagonal scaling": replicated state machine nhỏ, nóng, cộng object storage cho cold data để giới hạn thời gian hồi phục [[tigerbeetle-2026-trillion-transactions]].""", [
 (2026, "3. Quy mô lớn", "Demo một nghìn tỷ giao dịch: RSM + LSM + object storage để MTTR có trần.", "tigerbeetle-2026-trillion-transactions")]),
})
for k, add, story in [
 ("railway", [(2026, "3. Quy mô lớn", "Cấu hình CDN sai bật cache cho domain đã tắt CDN, lộ dữ liệu giữa user 52 phút; rollout CDN chia shard.", "railway-2026-su-co-cache-du-lieu-user")],
  " Tháng 3/2026, một thay đổi cấu hình CDN làm response của user này bị trả cho user khác trong 52 phút [[railway-2026-su-co-cache-du-lieu-user]]."),
 ("render", [(2024, "2. Tăng trưởng", "HA cho Postgres managed: standby bất đồng bộ, failover tự động sau 30 giây.", "render-2024-ha-postgresql")],
  " Năm 2024 Render thêm HA cho Postgres managed: standby bất đồng bộ trên phần cứng tách biệt, failover tự động dưới một phút [[render-2024-ha-postgresql]]."),
 ("triggerdev", [(2026, "3. Quy mô lớn", "Incident ClickHouse: nâng cấp managed + giới hạn merge hard-code; tách instance đọc, cảnh báo số part.", "triggerdev-2026-su-co-runs-list"),
                 (2026, "3. Quy mô lớn", "Sync Vercel ghi đè biến môi trường bằng chuỗi rỗng (121 tổ chức); khôi phục từ bản sao DB.", "triggerdev-2026-su-co-vercel-env")],
  " Năm 2026 có hai postmortem: ClickHouse managed tự nâng cấp làm runs list và log suy giảm sáu tiếng (đường thực thi không bị ảnh hưởng) [[triggerdev-2026-su-co-runs-list]], và một tính năng mới làm lộ bug sync khiến biến môi trường bị xoá [[triggerdev-2026-su-co-vercel-env]]."),
 ("planetscale", [(2026, "3. Quy mô lớn", "Database Traffic Control: chặn query trước khi chạy theo budget, leaky bucket đảo ngược.", "planetscale-2026-traffic-control")],
  " Năm 2026 PlanetScale thêm Traffic Control: load shedding ngay trong extension Postgres [[planetscale-2026-traffic-control]]."),
 ("cloudflare", [(2026, "3. Quy mô lớn", "Incident DNSSEC của .de: serve stale cầm cự, tắt xác thực riêng cho .de sau gần 3 giờ.", "cloudflare-2026-dnssec-de-tld")],
  " Tháng 5/2026, incident DNSSEC của TLD `.de` cho thấy một dependency theo cấp bậc mà Cloudflare chỉ có thể giảm tác động [[cloudflare-2026-dnssec-de-tld]]."),
 ("capitalone", [(2019, "4. Điều chỉnh", "Đánh giá Aurora Global, Aurora Multi-Master, DynamoDB để bỏ failover Postgres 10–15 phút.", "capitalone-2021-dynamodb-resiliency"),
                 (2021, "4. Điều chỉnh", "Chuyển sang DynamoDB Global Tables qua chế độ hai database; failover giảm 99%.", "capitalone-2021-dynamodb-resiliency")],
  " Một team khác chuyển từ PostgreSQL sang DynamoDB Global Tables để bỏ hẳn failover database chéo region [[capitalone-2021-dynamodb-resiliency]]."),
 ("trivago", [(2026, "4. Điều chỉnh", "KEDA scale sink Kafka về 0 theo consumer lag: 50 → 1–2 replica-giờ/region/ngày.", "trivago-2026-keda-kafka-sinks")],
  " Cũng năm 2026, các sink Kafka nuôi materialized view được scale về 0 theo consumer lag bằng KEDA [[trivago-2026-keda-kafka-sinks]]."),
 ("zerodha", [(2013, "1. Khởi đầu", "Dùng PostgreSQL từ khi bắt đầu xây stack; nhiều năm chỉ một cặp master-replica.", "zerodha-2021-working-with-postgresql"),
              (2020, "3. Quy mô lớn", "Shard DB Console (gần 20 TB) theo năm tài chính bằng postgres_fdw trong dưới 2 giờ; Postgres làm hot cache.", "zerodha-2021-working-with-postgresql")],
  " Theo bài 2021, Console chạy trên Postgres từ 2013, một cặp master-replica nhiều năm, rồi đầu năm 2020 được shard theo năm tài chính bằng `postgres_fdw`; một Postgres khác làm hot cache cho báo cáo [[zerodha-2021-working-with-postgresql]]."),
 ("alibaba", [(2021, "3. Quy mô lớn", "Bài nhà cung cấp: DR từ cold backup tới multi-active, unitization, chặn ghi khi chuyển.", "alibaba-2021-multi-active-dr")],
  " Bài 2021 của Alibaba Cloud mô tả hệ multi-active DR dựa trên kinh nghiệm nội bộ [[alibaba-2021-multi-active-dr]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
# Đợt 11 (2026-10-17)
C.update({
"clickhouse": ("ClickHouse", """ClickHouse Cloud có thêm Postgres managed, và với dịch vụ đó WAL archival là thứ bảo đảm khôi phục được. Năm 2026, khi đưa Postgres vào môi trường ít tài nguyên, họ viết lại WAL-G (Go) thành WAL-RUS (Rust) để bộ nhớ dự đoán được, giữ tương thích hai chiều với WAL-G; đây là bài của nhà cung cấp và số liệu do họ tự đo [[clickhouse-2026-wal-rus]].""", [
 (2026, "4. Điều chỉnh", "WAL-RUS: viết lại WAL-G bằng Rust cho bộ nhớ dự đoán được, tương thích archive hai chiều.", "clickhouse-2026-wal-rus")]),
})
for k, add, story in [
 ("uber", [(2026, "4. Điều chỉnh", "Odin cấp CPU lai: core riêng + core chia sẻ cấp vượt, cpu.shares khi tranh chấp, scale tại chỗ.", "uber-2026-hybrid-core-allocation")],
  " Cũng năm 2026, Odin (điều phối workload stateful) chuyển từ cấp trọn core sang cấp lai core riêng và core chia sẻ để giảm cấp thừa cho workload bùng nổ [[uber-2026-hybrid-core-allocation]]."),
 ("gitlab", [(2019, "2. Tăng trưởng", "Lỗi SSH chập chờn do cron đầu phút vượt MaxStartups; tăng ngưỡng, rate limit HAProxy, đổi sang leastconn.", "gitlab-2019-tyranny-of-the-clock")],
  " Cùng năm, một lỗi SSH chập chờn hoá ra là \"tyranny of the clock\": job định kỳ của người dùng cùng chạy đầu phút làm sshd từ chối kết nối [[gitlab-2019-tyranny-of-the-clock]]."),
 ("dropbox", [(2021, "3. Quy mô lớn", "Quy trình SEV: tự khai báo incident availability, kiểm tra on-call bắt buộc, luật 20 phút cho kịch bản phục hồi.", "dropbox-2021-incident-management")],
  " Năm 2021 Dropbox mô tả quy trình xử lý incident để giữ mục tiêu 99,95%: tự khai báo SEV, chuẩn hoá on-call, và loại bỏ các kịch bản phục hồi lâu hơn 20 phút [[dropbox-2021-incident-management]]."),
 ("soundcloud", [(2014, "2. Tăng trưởng", "Stream từ fan-out on write trên Cassandra sang fan-in on read; Roshi (CRDT trên Redis ZSET).", "soundcloud-2014-roshi"),
                 (2018, "3. Quy mô lớn", "Bộ đếm lượt nghe: Lambda Architecture tăng dần trên Cassandra, Memcached xoá hằng ngày với TTL ngẫu nhiên.", "soundcloud-2018-keeping-counts-in-sync")],
  " Ở data layer, năm 2014 stream được dựng lại theo fan-in on read với Roshi, một kho CRDT tự viết trên Redis [[soundcloud-2014-roshi]]; năm 2018 hệ đếm lượt nghe vẫn giữ Lambda Architecture trên Cassandra sau khi thử nhiều phương án khác [[soundcloud-2018-keeping-counts-in-sync]]."),
 ("zig", [(2025, "4. Điều chỉnh", "Incident đầu tiên: bot tải một tarball hơn 1 triệu lần; chặn bot, dựa vào mirror cộng đồng, thêm giới hạn timeout.", "zig-2025-first-outage")],
  " Năm 2025, incident đầu tiên (một bot crawl điên cuồng) là lần đầu kiểm chứng thiết kế mirror cộng đồng: chạy được, nhưng mirror retry quá lâu nên phải thêm giới hạn timeout [[zig-2025-first-outage]]."),
 ("disney-hotstar", [(2018, "2. Tăng trưởng", "EC2 Spot cho service stateless, task node EMR và máy tạo tải; tiết kiệm 75–80%.", "hotstar-2018-ec2-spot")],
  " Từ 2018 Hotstar đã chạy phần không giữ trạng thái (service stateless, task node EMR, máy load test) trên EC2 Spot để giảm chi phí [[hotstar-2018-ec2-spot]]."),
 ("walmart", [(2019, "3. Quy mô lớn", "DR cho fulfillment microservice: replication async, replay Entity Mutation Log, GSLB, app chịu gián đoạn.", "walmart-2019-bcdr-microservices")],
  " Năm 2019, hệ fulfillment được thiết kế DR theo Ring: replication async, replay log thay đổi để về trạng thái nhất quán, app chịu được backend gián đoạn [[walmart-2019-bcdr-microservices]]."),
 ("booking", [(2017, "3. Quy mô lớn", "Quy trình incident cho gần 2.000 người: escalations are cheap, Incident Leader, RFO không đổ lỗi.", "booking-2017-incidents-day-after")],
  " Năm 2017, khi bộ phận đã gần 2.000 người, Booking.com viết lại quy trình xử lý incident quanh nguyên tắc \"escalations are cheap\" [[booking-2017-incidents-day-after]]."),
 ("line", [(2026, "4. Điều chỉnh", "Flava DBaaS: operator trên Kubernetes, infra operator tách IaaS, công cụ migrate tự phục vụ.", "line-2026-flava-dbaas")],
  " Sau sáp nhập, LY Corp gộp hai private cloud thành Flava; DBaaS mới dựng theo operator pattern và coi migration là sản phẩm tự phục vụ [[line-2026-flava-dbaas]]."),
 ("alibaba", [(2025, "4. Điều chỉnh", "Bài nhà cung cấp: PolarDB failover qua lease trên storage chia sẻ, giao dịch chạy tiếp qua proxy.", "alibaba-2025-polardb-smooth-switchover")],
  " Bài 2025 về PolarDB (bản storage chia sẻ) mô tả failover bằng lease và I/O fence trên storage, giữ cả giao dịch đang chạy qua proxy [[alibaba-2025-polardb-smooth-switchover]]."),
 ("coinbase", [(2026, "4. Điều chỉnh", "Hơn 300 namespace Temporal tự host sang Temporal Cloud: drain and switch, dual workers, định tuyến theo %.", "coinbase-2026-temporal-cloud")],
  " Cũng năm 2026, Coinbase chuyển hơn 300 namespace Temporal từ một cluster tự host dùng chung sang Temporal Cloud, qua một pha trung gian tự vận hành [[coinbase-2026-temporal-cloud]]."),
 ("twitter", [(2023, "3. Quy mô lớn", "Dịch vụ quản lý ràng buộc làm trọng tài cho thao tác bảo trì cluster; chặn under-replication Kafka.", "twitter-2023-constraint-management")],
  " Năm 2023 Twitter mô tả dịch vụ quản lý ràng buộc làm trọng tài cho mọi thao tác bảo trì trên cluster, sau nhiều lần Kafka thiếu replica do người và automation va nhau [[twitter-2023-constraint-management]]."),
 ("upstash", [(2026, "3. Quy mô lớn", "Giám sát từ bên ngoài: check từng replica mỗi phút từ 18 nơi, benchmark latency, QStash check bằng message thật.", "upstash-2026-uptime-monitoring")],
  " Upstash cũng mô tả lớp giám sát từ bên ngoài: mỗi replica một check, và incident chỉ đóng khi check bên ngoài xanh lại [[upstash-2026-uptime-monitoring]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
# Đợt 12 (2026-10-17)
C.update({
"paypal": ("PayPal", """Nguồn duy nhất của PayPal trong wiki là về tổ chức chứ không về kiến trúc: các team sản phẩm tự chủ cao, không có cơ quan trung tâm quy định quy trình. Từ cuối 2019 một nhóm tình nguyện liên phòng ban định nghĩa thế nào là incident, mức nghiêm trọng, phân loại, và lập cổng báo cáo chung tự đăng lên kênh Slack công khai để thấy mẫu lặp giữa các incident [[paypal-2021-incident-process]].""", [
 (2019, "3. Quy mô lớn", "Quy trình incident chung cho các team tự chủ: định nghĩa incident và mức nghiêm trọng, cổng báo cáo, kênh Slack công khai.", "paypal-2021-incident-process")]),
})
for k, add, story in [
 ("airbnb", [(2022, "3. Quy mô lớn", "Bot Slack incident management cho hơn 1.000 microservice: ticket, kênh, page qua PagerDuty, timeline; Log4j page hơn 300 team.", "airbnb-2022-incident-management-slack")],
  " Với hơn một nghìn microservice do hàng trăm team giữ, năm 2022 Airbnb gom quy trình incident vào một bot Slack; khi có Log4j, bot gọi hơn 300 team trong vài phút [[airbnb-2022-incident-management-slack]]."),
 ("shopify", [(2018, "3. Quy mô lớn", "IMOC theo Incident Command System; bot Spy (ChatOps) gắn incident vào #war-room, chạy failover và deploy lock từ chat.", "shopify-2018-chatops-incident")],
  " Cùng năm 2018, Shopify mô tả vai IMOC (trực để điều phối, không để sửa) và bot Spy cho phép chạy thao tác giảm thiểu như failover data center ngay từ kênh incident [[shopify-2018-chatops-incident]]."),
 ("monzo", [(2021, "3. Quy mô lớn", "On-call 3.0: bỏ tầng trực primary chung, alert định tuyến thẳng tới team sở hữu, thêm technical incident manager.", "monzo-2022-scaling-on-call"),
            (2022, "3. Quy mô lớn", "Hơn 100 deploy/ngày, hơn 2.000 service: một review là deploy, guardrail tự động, service tier.", "monzo-2022-deploy-100-lan-ngay")],
  " Cách tổ chức cũng đi theo kiến trúc nhiều service: từ đầu 2021 mỗi team tự trực cho service của mình trên nền tảng alert chung [[monzo-2022-scaling-on-call]], và năm 2022 Monzo (148 → 232 engineer) deploy hơn 100 lần mỗi ngày, kiểm soát rủi ro bằng guardrail thay vì người phê duyệt [[monzo-2022-deploy-100-lan-ngay]]."),
 ("linkedin", [(2017, "3. Quy mô lớn", "Project STAR*: lịch on-call app flagship (600+ engineer) sinh tự động từ commit, on-call tính vào đánh giá.", "linkedin-2018-project-star-on-call")],
  " Ở phía vận hành, từ đầu 2017 LinkedIn tự động hoá lịch on-call cho app flagship hơn 600 engineer và gắn on-call vào đánh giá năng lực [[linkedin-2018-project-star-on-call]]."),
 ("dream11", [(2022, "3. Quy mô lớn", "OneClick: blue-green chuyển dần qua Route53 weighted, làm ấm LB, khoá giữa các automation, hạ blue về 0.", "dream11-2022-oneclick-blue-green")],
  " Trên cùng nền tảng dự đoán concurrency, OneClick (2022) tự động hoá deploy blue-green chuyển traffic dần, lấy infrastructure lock để không va với Scaler, và hạ stack cũ về 0 để tiết kiệm [[dream11-2022-oneclick-blue-green]]."),
 ("google", [(2021, "4. Điều chỉnh", "Bài InfoQ của một SRE Google: tăng trưởng không đồng đều, cô lập miền lỗi, lập SLO từ SLO các backend.", "google-2021-microservice-dependency")],
  " Năm 2021, một SRE của Google viết về quản lý phụ thuộc giữa microservice (bằng ví dụ hư cấu): tăng trưởng không đồng đều giữa vùng, cô lập miền lỗi, và lập SLO từ SLO của mọi backend [[google-2021-microservice-dependency]]."),
 ("tinder", [(2022, "3. Quy mô lớn", "TAG: gateway chung trên Spring Cloud Gateway thay nhiều gateway bên thứ ba; mỗi team dựng instance bằng cấu hình.", "tinder-2022-api-gateway")],
  " Ở rìa hệ thống, năm 2022 hơn 500 microservice được gom sau TAG, một framework gateway chung thay cho các gateway bên thứ ba mỗi team một kiểu [[tinder-2022-api-gateway]]."),
 ("walmart", [(2019, "2. Tăng trưởng", "Member Transaction History: lớp đọc đơn hàng chia truy vấn cho Cosmos DB, Azure Search, Databricks.", "walmart-2019-member-transaction-history")],
  " Cũng năm 2019, lớp đọc lịch sử đơn hàng (MTH) chọn mỗi hình dạng truy vấn một kho trên Azure [[walmart-2019-member-transaction-history]]."),
 ("trivago", [(2018, "2. Tăng trưởng", "Tách ứng dụng PHP kéo metric CDN thành các exporter Go cho Prometheus (đề tài luận văn).", "trivago-2018-tach-monitoring-monolith")],
  " Một ví dụ nhỏ hơn từ 2018: công cụ monitoring CDN viết bằng PHP được tách thành các exporter Go cho Prometheus [[trivago-2018-tach-monitoring-monolith]]."),
 ("canva", [(2026, "3. Quy mô lớn", "Thu hồi session: bỏ nạp từ MySQL khi deploy, khối 30 phút trên S3, mảng 16 byte, PUT/GET có điều kiện.", "canva-2026-session-revocations")],
  " Cũng năm 2026, danh sách thu hồi session ở gateway được chuyển từ MySQL sang S3 vì mỗi lần deploy hàng trăm pod cùng nạp hơn một triệu bản ghi [[canva-2026-session-revocations]]."),
 ("warpstream", [(2026, "4. Điều chỉnh", "Orbit Auto Migration: proxy chuyển tiếp produce về cluster Kafka cũ, cutover từng topic bằng state machine và lease.", "warpstream-2026-orbit-kafka-migration")],
  " Năm 2026 WarpStream mô tả cách chuyển producer từ Kafka sang không downtime: Agent làm proxy về cluster cũ, rồi cutover từng topic trong vài giây (bài nhà cung cấp) [[warpstream-2026-orbit-kafka-migration]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
# Đợt 13 (2026-10-17)
for k, add, story in [
 ("stack-overflow", [(2009, "1. Khởi đầu", "Hai tầng, hai web server và một SQL Server 48 GB RAM cho 16 triệu page view/tháng; scale up thay vì scale out (qua HighScalability).", "stackoverflow-2009-architecture")],
  " Ảnh chụp sớm hơn bảy năm cho thấy lựa chọn này có từ đầu: năm 2009, với 16 triệu page view mỗi tháng, Stack Overflow chạy hai web server và một SQL Server, khi chạm giới hạn thì nâng RAM; theo Jeff Atwood, phần cứng rẻ còn lập trình viên đắt [[stackoverflow-2009-architecture]]."),
 ("medium", [(2018, "2. Tăng trưởng", "Monolith Node.js (từ 2012) chuyển có hệ thống sang microservice: không dùng chung storage, Istio, gRPC, BBFD.", "medium-2018-microservice-architecture"),
             (2020, "2. Tăng trưởng", "Email digest chạm trần queue SQS: tách queue, chỉ sinh cho user hoạt động, rải tải tới service gợi ý.", "medium-2020-email-digest")],
  " Đầu 2018 Medium chuyển monolith Node.js có từ 2012 sang microservice một cách có hệ thống, với nguyên tắc mỗi loại dữ liệu chỉ một service sở hữu và một nền tảng chung lo network, RPC, deploy, observability [[medium-2018-microservice-architecture]]. Hai năm sau, email digest hằng ngày chạm trần queue; sửa bằng cách tách queue, bỏ việc vô ích, và rải đều tải tới service gợi ý của team khác [[medium-2020-email-digest]]."),
 ("netflix", [(2020, "3. Quy mô lớn", "CORE: SRE trung tâm không sở hữu service, trực alert trên KPI kinh doanh, làm Incident Manager.", "netflix-2020-centralized-sre")],
  " Về tổ chức vận hành, năm 2020 Netflix mô tả team CORE: các team tự vận hành service của mình, còn CORE canh KPI kinh doanh, incident commander liên team và postmortem [[netflix-2020-centralized-sre]]."),
 ("mercari", [(2021, "4. Điều chỉnh", "SRE nhúng vào team sản phẩm: SLO/error budget cho service Item, Istio, chuyển monolith PHP từ GCE sang GKE (1% → 100%, xong 2/2022).", "mercari-2022-embedded-sre")],
  " Ba năm sau, monolith PHP còn lại vẫn chạy trên GCE trong khi microservice chạy GKE; một SRE nhúng vào team chuyển nó sang GKE theo phần trăm traffic, xong 2/2022, và đưa SLO thành điều kiện release cho service Item [[mercari-2022-embedded-sre]]."),
 ("zalando", [(2019, "3. Quy mô lớn", "Gom playbook incident (chuẩn bị Cyber Week); đến 2023 hơn 1.200 playbook giảm cấp được duyệt trước.", "zalando-2023-incident-playbooks")],
  " Ở phía vận hành, từ 2019 Zalando gom playbook incident (thủ tục giảm cấp được chủ sở hữu kinh doanh duyệt trước) về một chỗ; đến 2023 có hơn 1.200 playbook cho 100+ team trực [[zalando-2023-incident-playbooks]]."),
 ("booking", [(2019, "3. Quy mô lớn", "Reliability Collaboration Model: ba mức hỗ trợ giữa team reliability và team sản phẩm, Ownership Map.", "booking-2019-reliability-va-product-team")],
  " Năm 2019, với 50.000+ server, Booking.com mô tả cách chia việc vận hành giữa team reliability và team sản phẩm theo ba mức hỗ trợ, do lãnh đạo sản phẩm chọn theo độ quan trọng; developer luôn ở trong lịch on-call [[booking-2019-reliability-va-product-team]]."),
 ("redpanda", [(2026, "3. Quy mô lớn", "Shadow link: asynchronous replication giữ offset cho DR, active-passive (bài nhà cung cấp).", "redpanda-2026-shadow-linking"),
               (2026, "3. Quy mô lớn", "Stretch cluster: một cluster Raft trải nhiều region (RPO = 0); probe trước/sau restart broker (bài nhà cung cấp).", "redpanda-2026-stretch-cluster")],
  " Năm 2026 Redpanda giới thiệu hai cách chịu mất region: shadow link asynchronous replication giữ nguyên offset [[redpanda-2026-shadow-linking]] và stretch cluster một cluster Raft trải nhiều region, kèm probe để rolling restart theo trạng thái replica thật [[redpanda-2026-stretch-cluster]]."),
 ("quora", [(2018, "3. Quy mô lớn", "Tự động đổi convertible Reserved Instance hằng ngày; chênh dưới 0,6% so với lý tưởng, bớt 6 giờ/tuần việc tay.", "quora-2018-ec2-reserved-instances")],
  " Về chi phí, năm 2018 Quora tự động hoá việc đổi Reserved Instance cho khớp mức dùng EC2 thật [[quora-2018-ec2-reserved-instances]]."),
 ("uber", [(2023, "4. Điều chỉnh", "Bắt đầu đưa máy Arm (Ampere, OCI) vào đội x86: gỡ circular dependency của công cụ build, ảnh đa kiến trúc.", "uber-2025-arm-bootstrapping"),
           (2025, "4. Điều chỉnh", "Hơn 2.800 service Go chạy trên Arm, gần 20% dung lượng OCI; chuyển theo tier, zone, tự động bằng goal-state.", "uber-2025-arm-multi-architecture")],
  " Cùng lúc lên cloud (từ 2/2023), Uber đưa máy Arm vào đội x86: phải gỡ circular dependency giữa công cụ build, CI và nền tảng stateful để build được ảnh đa kiến trúc [[uber-2025-arm-bootstrapping]], rồi chuyển hơn 2.800 service theo tier và zone bằng một hệ goal-state tự revert [[uber-2025-arm-multi-architecture]]."),
 ("twitter", [(2023, "3. Quy mô lớn", "Data Platform Cluster Operator: service tự động hoá thêm/gỡ host Hadoop qua workflow engine.", "twitter-2023-cluster-operator-hadoop")],
  " Cũng năm 2023, SRE Data Platform thay các thao tác tay trên cluster Hadoop bằng một service điều khiển chạy qua workflow engine [[twitter-2023-cluster-operator-hadoop]]."),
 ("gojek", [(2020, "3. Quy mô lớn", "Quy trình nâng cấp GKE mỗi quý: regional cluster, surge upgrade, PDB, luân phiên người, tự động hoá dần.", "gojek-2020-nang-cap-kubernetes-gke")],
  " Trước đó, năm 2020, team Engineering Platform mô tả cách theo kịp nhịp nâng cấp Kubernetes mỗi quý trên GKE bằng playbook, luân phiên người và tự động hoá dần [[gojek-2020-nang-cap-kubernetes-gke]]."),
 ("railway", [(2023, "2. Tăng trưởng", "Replica cho service: deployment instance, orchestrator trên Temporal, control plane network theo sự kiện (bài ra mắt tính năng).", "railway-2023-horizontal-scaling")],
  " Ở giữa hai mốc đó, năm 2023 Railway thêm scale ngang: orchestrator riêng trên Temporal và control plane network đẩy endpoint mới tới proxy và DNS trong vài mili giây [[railway-2023-horizontal-scaling]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 14 (2026-10-18)
C.update({
"cockroach-labs": ("Cockroach Labs", """Bài 2026 của Cockroach Labs nói về bên trong storage engine Pebble của CockroachDB: từ v25.4 (bật trong benchmark nightly cuối 6/2025), value lớn được tách khỏi key ra blob file để compaction chỉ chép handle; theo Cockroach Labs, workload value 4 KiB tăng khoảng 47% throughput trên cùng phần cứng. Đây là bài của nhà cung cấp và số liệu do họ tự đo [[cockroach-2026-pebble-value-separation]].""", [
 (2025, "4. Điều chỉnh", "Value separation trong Pebble (v25.4): blob file, value handle, giới hạn reference depth, blob file rewrite (bài nhà cung cấp, đăng 1/2026).", "cockroach-2026-pebble-value-separation")]),
"spotify": ("Spotify", """Hiện mới có một nguồn, về tổ chức nền tảng: khi team hạ tầng giữ cluster Kubernetes ở nhiều region và team tính năng chỉ deploy lên, năm 2021 Spotify viết plugin Kubernetes cho Backstage (developer portal nội bộ, nay open source) để người sở hữu service xem trạng thái service của mình trên mọi cluster ở một chỗ [[spotify-2021-kubernetes-cho-developer]].""", [
 (2021, "3. Quy mô lớn", "Plugin Kubernetes cho Backstage: góc nhìn theo service, gom trạng thái từ nhiều cluster/region vào service catalog.", "spotify-2021-kubernetes-cho-developer")]),
"fastly": ("Fastly", """Nguồn duy nhất của Fastly trong wiki là về capacity planning ở edge: mỗi POP chạy lẫn nhiều loại tải trên phần cứng nhiều đời nên không có một con số capacity. Năm 2026 Fastly mô tả mô hình đã chạy production hơn một năm, dùng hệ số Gini của traffic theo khách để dự đoán cache hit, rồi CPU, rồi headroom theo kịch bản; theo Fastly nó chính xác hơn các mô hình ML lớn và còn dẫn tới việc cố ý dồn traffic cho phần cứng cũ [[fastly-2026-gini-edge-capacity]].""", [
 (2026, "3. Quy mô lớn", "Capacity planning POP: hệ số Gini → cache hit → CPU → headroom theo kịch bản; sai số khoảng 5%.", "fastly-2026-gini-edge-capacity")]),
"miro": ("Miro", """Hiện mới có một nguồn: năm 2020 Miro mô tả cách làm HA cho Prometheus bằng hai bản giống hệt cùng scrape, chia nhiều nhóm nhỏ theo phần hạ tầng, và tách lưu dài hạn sang VictoriaMetrics trên đĩa cloud rẻ [[miro-2020-prometheus-ha]].""", [
 (2020, "2. Tăng trưởng", "Prometheus HA bằng cặp giống hệt, Alertmanager cluster, PushGateway active/passive; lưu dài hạn VictoriaMetrics.", "miro-2020-prometheus-ha")]),
})
for k, add, story in [
 ("alibaba", [(2026, "4. Điều chỉnh", "Bài giới thiệu paper FSE 2026: RocketMQ failover không thêm bản sao, rào ghi bằng NVMe PR trên đĩa Multi-Attach, lease trên đĩa chung.", "alibaba-2026-rocketmq-ha")],
  " Cùng hướng đó ở tầng messaging, năm 2026 team RocketMQ giữ một replica trên cloud disk và chỉ thiết kế lại đường failover bằng rào ghi ở storage layer, theo Alibaba từ vài phút xuống vài giây [[alibaba-2026-rocketmq-ha]]."),
 ("warpstream", [(2026, "4. Điều chỉnh", "Lightning Topics (ack trước khi sắp thứ tự, theo LazyLog) và Ripcord Mode (nhận produce khi Control Plane sập).", "warpstream-2026-delayed-sequencing")],
  " Cũng năm 2026, WarpStream bỏ bước commit ở Control Plane khỏi đường ack của producer (Lightning Topics), và dùng cùng cơ chế để Agent tiếp tục nhận ghi khi Control Plane sập (Ripcord Mode) [[warpstream-2026-delayed-sequencing]]."),
 ("zig", [(2025, "4. Điều chỉnh", "Chuyển git hosting từ GitHub sang Codeberg vì CI tắc; repo cũ read-only, issue mới đánh số từ 30000.", "zig-2025-github-sang-codeberg")],
  " Cuối 2025, Zig rời nốt GitHub sang Codeberg, theo Zig vì GitHub Actions làm CI tắc; issue cũ để nguyên ở GitHub, issue mới đánh số từ 30000 [[zig-2025-github-sang-codeberg]]."),
 ("airbnb", [(2026, "3. Quy mô lớn", "Gỡ circular dependency của metrics platform: cluster riêng, ingress Envoy ngoài service mesh, meta-monitoring, dead man's switch.", "airbnb-2026-monitoring-reliably")],
  " Năm 2026 team Observability gỡ circular dependency giữa metrics platform và chính hạ tầng nó quan sát (Kubernetes, Istio) [[airbnb-2026-monitoring-reliably]]."),
 ("meta", [(2025, "3. Quy mô lớn", "DrP: playbook điều tra thành code, tự chạy khi alert bắn; 300+ team, 50.000 phân tích/ngày, MTTR giảm 20–80% (theo Meta).", "meta-2025-drp-root-cause")],
  " Ở phía vận hành, năm 2025 Meta mô tả DrP, nền tảng biến playbook điều tra incident thành code chạy tự động khi alert bắn [[meta-2025-drp-root-cause]]."),
 ("salesforce", [(2017, "3. Quy mô lớn", "Pipeline log mới trên Kafka: đo độ đầy đủ toàn fleet, từ khoảng 25% (12/2016) lên 99,99999% (9/2017).", "salesforce-2017-log-pipeline")],
  " Một mốc sớm hơn nhiều: năm 2017 Salesforce đưa pipeline log trên Kafka từ khoảng 25% lên 99,99999% độ đầy đủ bằng cách đo toàn fleet và sửa từng chặng [[salesforce-2017-log-pipeline]]."),
 ("expedia", [(2020, "3. Quy mô lớn", "Bài hướng dẫn HPA: target utilization, spike bị trung bình che, trễ khởi động, maxReplicas.", "expedia-2020-hpa")],
  " Năm 2020, một bài hướng dẫn nội bộ giải thích vì sao bật HPA trên Kubernetes chưa đồng nghĩa có autoscaling chạy được [[expedia-2020-hpa]]."),
 ("grammarly", [(2023, "3. Quy mô lớn", "Tổng quan hệ billing/payment: nhiều PSP, outbox, idempotency, circuit breaker, alert theo chỉ số kinh doanh.", "grammarly-2023-billing-platform")],
  " Năm 2023 Grammarly mô tả tổng quan hệ billing/payment cho hơn 30 triệu người dùng mỗi ngày, chủ yếu là danh sách pattern chịu lỗi [[grammarly-2023-billing-platform]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 15 (2026-10-18)
C.update({
"amazon": ("Amazon", """Hiện mới có một nguồn, về deploy: khi chuyển sang service-oriented architecture với các team nhỏ tự chủ, deploy thành bottleneck, và Amazon dựng Apollo làm dịch vụ deploy dùng chung cho cả fleet nhiều data center (rolling update, chia đều theo data center, tự dừng khi số máy lỗi vượt ngưỡng). Theo bài của Werner Vogels năm 2014, Apollo chạy 50 triệu lần deploy trong 12 tháng, hơn một lần mỗi giây [[amazon-2014-apollo-deployment]].""", [
 (2014, "3. Quy mô lớn", "Apollo: dịch vụ deploy chung sau khi chuyển sang SOA; rolling update, ngưỡng tự dừng, 50 triệu deploy/12 tháng (năm Apollo ra đời không nêu).", "amazon-2014-apollo-deployment")]),
"anthropic": ("Anthropic", """Nguồn đầu tiên của Anthropic trong wiki là một postmortem về hạ tầng phục vụ model: tháng 8–9/2025, ba lỗi hạ tầng độc lập (định tuyến sai pool context, cấu hình sai trên TPU, lỗi compiler XLA bị một workaround cũ che) cùng làm giảm chất lượng câu trả lời; một thay đổi load balancing thường lệ khuếch đại lỗi định tuyến từ 0,8% lên 16% request. Theo Anthropic, phát hiện chậm vì eval không bắt được và triệu chứng khác nhau theo nền tảng [[anthropic-2025-postmortem-ba-su-co]].""", [
 (2025, "3. Quy mô lớn", "Postmortem ba lỗi hạ tầng (8–9/2025): routing sticky sai pool, cấu hình TPU, lỗi XLA approximate top-k; thêm eval chất lượng liên tục trên production.", "anthropic-2025-postmortem-ba-su-co")]),
})
for k, add, story in [
 ("achievers", [(2022, "3. Quy mô lớn", "Observability cho developer: dashboard và alert mặc định theo golden signals, chỉ gửi metric chọn lọc lên New Relic, SLO với product owner, canary tự rollback.", "achievers-2022-observability-phan-2")],
  " Phần 2 của series (2022) kể bước tiếp theo khi engineer bắt đầu tự sở hữu service: SRE sinh sẵn dashboard và alert mặc định từ metric Istio, đặt SLO cùng product owner và dùng cùng metric cho canary tự rollback [[achievers-2022-observability-phan-2]]."),
 ("clickhouse", [(2025, "3. Quy mô lớn", "LogHouse lên 100 PB: thay OpenTelemetry bằng SysEx (pull system tables, chép byte nguyên bản) cho nguồn lớn nhất; wide event (bài nhà cung cấp).", "clickhouse-2025-observability-100pb")],
  " Một năm trước đó (2025), ClickHouse kể về hệ log nội bộ LogHouse của chính họ: lên hơn 100 PB, nguồn lớn nhất chuyển từ OpenTelemetry sang một scraper riêng, theo ClickHouse xử lý gấp 20 lần sự kiện với dưới 10% CPU [[clickhouse-2025-observability-100pb]]."),
 ("ebay", [(2026, "3. Quy mô lớn", "Minerva: giám sát hệ tính phí theo chỉ số kinh doanh; queue cục bộ có giới hạn, enrich bất đồng bộ, ClickHouse, alert theo phân đoạn.", "ebay-2026-minerva-observability")],
  " Năm 2026, team Monetization dựng Minerva để giám sát hệ tính phí theo chỉ số kinh doanh mà không thêm latency hay rủi ro vào đường thu tiền [[ebay-2026-minerva-observability]]."),
 ("expedia", [(2016, "2. Tăng trưởng", "Pipeline xử lý ảnh lên AWS: SQS visibility timeout gây xử lý trùng, S3 không có thư mục thật, rời DynamoDB sang Aurora vì tải đột biến.", "expedia-2016-aws-data-pipeline")],
  " Sớm hơn cả hai, năm 2016 team Media Services kể bài học sau một năm đưa pipeline xử lý ảnh lên AWS, trong đó có việc rời DynamoDB sang Aurora vì tải đột biến, chiều ngược lại với câu chuyện 2018 [[expedia-2016-aws-data-pipeline]]."),
 ("linkedin", [(2019, "3. Quy mô lớn", "Giám sát pipeline ingest Hadoop: sự kiện Gobblin, lag/loss/availability theo dataset, tương quan alert và auto-remediation bằng Nurse.", "linkedin-2019-data-pipeline-monitoring")],
  " Ở phía dữ liệu, năm 2019 LinkedIn chuyển giám sát pipeline ingest vào Hadoop từ trạng thái pass/fail của job sang lag, độ đầy đủ và độ sẵn sàng theo dataset, kèm tự khắc phục [[linkedin-2019-data-pipeline-monitoring]]."),
 ("meta", [(2021, "3. Quy mô lớn", "Phát hiện và khắc phục tự động lỗi PCIe trên hàng triệu linh kiện: ngưỡng theo nền tảng, khắc phục theo bậc, rate limit.", "meta-2021-pcie-faults")],
  " Ở tầng phần cứng, năm 2021 Facebook mô tả cách tự phát hiện và khắc phục lỗi PCIe trên hàng triệu linh kiện, với rate limit để automation không rút máy hàng loạt [[meta-2021-pcie-faults]]."),
 ("notion", [(2026, "3. Quy mô lớn", "Spark từ EMR trên EC2 cố định sang EMR on EKS, Karpenter, bin packing; Spot Balancer giữ tỉ lệ spot theo job, chi phí giảm 60–90% (theo Notion).", "notion-2026-spark-kubernetes-chi-phi")],
  " Cũng năm 2026, Notion kể cách giảm 60–90% chi phí Spark bằng một nền Kubernetes chung và Spot Balancer giữ tỉ lệ spot/on-demand theo từng job [[notion-2026-spark-kubernetes-chi-phi]]."),
 ("planetscale", [(2026, "3. Quy mô lớn", "Bài giải thích backup Postgres: pg_dump, file system, continuous archiving (wal-g, full page write); backup mỗi 12 giờ trên node dùng một lần; Neki backup theo shard.", "planetscale-2026-postgres-backups")],
  " Năm 2026 PlanetScale còn giải thích cách họ backup Postgres (continuous archiving mỗi 12 giờ, chụp trên node dùng một lần) và vì sao chia shard cũng để restore nhanh [[planetscale-2026-postgres-backups]]."),
 ("trivago", [(2021, "4. Điều chỉnh", "Postmortem: xoá nhầm security group Azure AD, sync SCIM gỡ toàn bộ nhân viên khỏi GitHub org trong 1 giờ 19 phút.", "trivago-2021-postmortem-xoa-user-github")],
  " Năm 2021 trivago công bố một postmortem blameless: xoá nhầm security group trong một thao tác tay lặp lại khiến sync SCIM gỡ toàn bộ nhân viên khỏi GitHub organization [[trivago-2021-postmortem-xoa-user-github]]."),
 ("mercari", [(2022, "3. Quy mô lớn", "Bài giới thiệu mô hình SRE nhúng: tách Platform (80%) khỏi SRE (20%), luân chuyển mỗi hai quý, đánh giá bằng khảo sát EM/TL.", "mercari-2022-gioi-thieu-embedded-sre")],
  " Bài giới thiệu đi kèm (2/2022) giải thích mô hình từ góc nhìn quản lý: SRE tách khỏi Platform, nhúng tạm thời rồi luân chuyển mỗi hai quý, mục tiêu là team tự vận hành được khi SRE rời đi [[mercari-2022-gioi-thieu-embedded-sre]]."),
 ("grab", [(2026, "4. Điều chỉnh", "Data lake từ Hive Parquet sang Apache Iceberg từng bảng; UnifiedSparkCatalog chuyển hướng theo định dạng; S3 API giảm tới 95% ở một bảng (theo Grab).", "grab-2026-data-lake-iceberg")],
  " Ở data layer phân tích, năm 2026 Grab chuyển data lake từ Hive Parquet sang Apache Iceberg từng bảng, với một catalog chuyển hướng để truy vấn không vỡ khi bảng đổi định dạng [[grab-2026-data-lake-iceberg]]."),
 ("slack", [(2023, "3. Quy mô lớn", "Chuyển khoảng 60.000 EC2 sang IMDSv2: đo theo instance, module Terraform chung với danh sách ngoại lệ, SCP, EventBridge và tự khắc phục.", "slack-2023-migrate-imdsv2")],
  " Ở tầng hạ tầng, năm 2023 Slack chuyển khoảng 60.000 instance EC2 sang IMDSv2 bằng module Terraform chung, danh sách ngoại lệ co dần, chặn ở tầng tổ chức và tự khắc phục [[slack-2023-migrate-imdsv2]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 16 (2026-10-18)
for k, add, story in [
 ("google", [(2006, "3. Quy mô lớn", "Chubby (paper OSDI 2006, qua tóm tắt của Adrian Colyer): dịch vụ lock thô bằng Paxos, thành name service chính; lease + invalidation; bài học về client retry vô hạn.", "google-2006-chubby")],
  " Mốc sớm nhất của Google trong wiki là Chubby (paper 2006, đọc qua tóm tắt của Adrian Colyer): thay cơ chế bầu primary tự chế bằng một dịch vụ lock dùng chung, rồi dịch vụ này thành name service chính của Google [[google-2006-chubby]]."),
 ("vitess", [(2015, "3. Quy mô lớn", "Vitess 2.0 trên Kubernetes: shard theo khoảng keyspace ID, resharding trong suốt bằng filtered replication, cutover khoảng một giây.", "vitess-2015-cloud-native-sharding")],
  " Gốc của Vitess là YouTube: năm 2015, khi đưa Vitess lên Kubernetes, bài giới thiệu cách shard theo khoảng keyspace ID và resharding trong suốt mà theo Vitess YouTube đã dùng cho gần như mọi database MySQL [[vitess-2015-cloud-native-sharding]]."),
 ("dream11", [(2019, "2. Tăng trưởng", "Analytics và alert thời gian thực: CDC từ Aurora (Debezium, JDBC) → Kafka → KSQL → Elasticsearch → ElastAlert; khoảng 40.000 sự kiện/giây.", "dream11-2019-realtime-analytics-alerting"),
              (2021, "3. Quy mô lớn", "Tối ưu tầng GraphQL (từ 2017) trước IPL 2021: GC, Fastify, cache parse/validate, bớt LB; ít hơn 80% instance, chi phí ngày giảm 60% (theo Dream11).", "dream11-2021-graphql-at-scale")],
  " Hai bài khác lấp hai phía: năm 2019 là pipeline CDC từ Aurora sang Elasticsearch để alert theo chỉ số kinh doanh gần thời gian thực [[dream11-2019-realtime-analytics-alerting]]; năm 2021 là tối ưu tầng GraphQL đứng trước mọi microservice, từ service đắt nhất xuống ngang các service khác [[dream11-2021-graphql-at-scale]]."),
 ("github", [(2026, "4. Điều chỉnh", "Làm lại hạ tầng Git cho tải agent: tách độ bền (Azure Blob) khỏi năng lực đọc (worker có cache), thu nhỏ critical path của push; ghi tới 35 lần (benchmark nội bộ).", "github-2026-git-cho-agent")],
  " Cuối 2026, GitHub bắt đầu làm lại chính hạ tầng Git (Spokes) vì tải từ agent: tách durable layer khỏi read serving layer để ghi và đọc scale độc lập [[github-2026-git-cho-agent]]."),
 ("gitlab", [(2019, "3. Quy mô lớn", "Bật Elasticsearch trên GitLab.com: index tốn khoảng 66% dung lượng repo, ngõ cụt forcemerge/NGram, chuyển sang cải thiện quản trị.", "gitlab-2019-elasticsearch-phan-1"),
             (2019, "3. Quy mô lớn", "Index chọn lọc theo group; bật cho gitlab-org (24/6/2019) sau production readiness review; tự động backfill.", "gitlab-2019-elasticsearch-phan-2")],
  " Cùng năm 2019, GitLab kể hai bước đưa Elasticsearch lên GitLab.com: index quá lớn (khoảng 66% dung lượng repo) nên chuyển sang index chọn lọc theo group và tự dogfood [[gitlab-2019-elasticsearch-phan-1]] [[gitlab-2019-elasticsearch-phan-2]]."),
 ("grab", [(2021, "3. Quy mô lớn", "Làm lại search Deliveries: boosting → multi-recall → ranking, trộn vertical trong search, framework + plugin (bài đăng 5/2022).", "grab-2022-search-revamp")],
  " Ở search, nửa cuối 2021 Grab làm lại kiến trúc từ khớp văn bản sang nhiều tầng recall và xếp hạng, với framework của nền tảng và plugin của các team [[grab-2022-search-revamp]]."),
 ("linkedin", [(2013, "3. Quy mô lớn", "Galene: bỏ các lớp đắp trên Lucene (Sensei, Zoie...), index dựng offline trên Hadoop + live update theo field, static rank; typeahead nhanh gấp đôi với một phần ba phần cứng.", "linkedin-2014-galene")],
  " Trước đó, năm 2014 LinkedIn đã thay hẳn stack search đắp dần trên Lucene bằng Galene, một framework thống nhất với index dựng offline trên Hadoop [[linkedin-2014-galene]]; bài 2018 về federation là bước gộp tiếp ở tầng giữa."),
 ("meta", [(2011, "3. Quy mô lớn", "Unicorn mở rộng thành search engine (2011), mọi backend search cũ chuyển sang trước khi ra Graph Search (bài 3/2013); cạnh đồ thị làm từ khoá, static rank.", "meta-2013-graph-search")],
  " Một mốc sớm hơn: năm 2011–2013 Facebook gom các backend search riêng về Unicorn, một inverted index trên đồ thị xã hội, làm nền cho Graph Search [[meta-2013-graph-search]]."),
 ("shopify", [(2022, "3. Quy mô lớn", "Airflow đa tenant (hơn 10.000 DAG): NFS thay GCSFuse, giữ metadata 28 ngày, manifest + DAG policy, lịch ngẫu nhiên deterministic, pool và worker riêng.", "shopify-2022-airflow")],
  " Ở phía dữ liệu, năm 2022 Shopify chia sẻ cách chạy Airflow đa tenant với hơn 10.000 DAG, trong đó có lịch ngẫu nhiên deterministic để san tải [[shopify-2022-airflow]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 17 (2026-10-18)
for k, add, story in [
 ("alibaba", [(2018, "3. Quy mô lớn", "PolarDB (bài giới thiệu của nhà cung cấp): tách compute khỏi storage dùng chung, một writer nhiều reader, replication vật lý bằng redo log, failover dưới 30 giây (theo Alibaba).", "alibaba-2018-polardb-tien-hoa")],
  " Gốc của PolarDB được kể năm 2018: từ các bản RDS MySQL (cơ bản, HA qua binlog, tài chính với Raft) sang kiến trúc storage dùng chung theo hướng Aurora, để thêm read node không phải copy dữ liệu [[alibaba-2018-polardb-tien-hoa]]."),
 ("allegro", [(2024, "2. Tăng trưởng", "Copy Postgres → BigQuery bằng batch theo khoảng thời gian, load idempotent qua bảng tạm, đối chiếu số dòng; bỏ outbox + Debezium.", "allegro-2024-db-sang-data-warehouse")],
  " Cuối 2024, Allegro kể cách đưa dữ liệu chỉ thêm từ Postgres sang BigQuery bằng batch có đối chiếu thay vì CDC, vì yêu cầu không được mất dòng nào [[allegro-2024-db-sang-data-warehouse]]."),
 ("github", [(2023, "2. Tăng trưởng", "Search của GitHub Docs: từ index trong bộ nhớ Node.js sang Elasticsearch; một query với ma trận boost và độ phổ biến.", "github-2023-docs-search")],
  " Ở quy mô nhỏ hơn, năm 2023 search của GitHub Docs rời index trong bộ nhớ tiến trình sang Elasticsearch khi nhân 8 ngôn ngữ × 5 phiên bản [[github-2023-docs-search]]."),
 ("grab", [(2026, "3. Quy mô lớn", "Data mesh phần 3: hợp đồng dữ liệu, incident dữ liệu (DPI) tự mở, tự giao chủ, tự sửa; 86,9% DPI tự giải quyết.", "grab-2026-data-mesh-dpi")],
  " Cũng năm 2026, Grab biến chất lượng dữ liệu trong data mesh thành quy trình incident tự động dựa trên hợp đồng dữ liệu [[grab-2026-data-mesh-dpi]]."),
 ("instacart", [(2023, "4. Điều chỉnh", "Dự đoán còn hàng: từ batch chấm mọi item mỗi 2–4 giờ sang lịch phân tầng theo độ nóng và real-time; chi phí tính toán giảm khoảng 80%.", "instacart-2023-item-availability-ml"),
               (2023, "4. Điều chỉnh", "Phục vụ điểm còn hàng: full sync từ Snowflake + lazy refresh khi item hiện trong search (giảm 2/3 tải ingest); mỗi model một cột để thử song song.", "instacart-2023-item-availability-kien-truc")],
  " Năm 2023, sau đại dịch, Instacart làm lại hệ dự đoán còn hàng: chấm điểm theo độ nóng thay vì đồng loạt [[instacart-2023-item-availability-ml]], và đưa điểm vào DB phục vụ bằng full sync cộng làm mới theo lượt search [[instacart-2023-item-availability-kien-truc]]."),
 ("instagram", [(2015, "3. Quy mô lớn", "Đầu 2015 chuyển search từ Elasticsearch sang Unicorn của Facebook; Firehose best-effort + base build từ Hive; media search cho Explore.", "instagram-2015-search-unicorn")],
  " Năm 2015, Instagram chuyển toàn bộ search sang Unicorn của Facebook, dùng luồng sự kiện best-effort cộng dựng lại định kỳ từ snapshot DB [[instagram-2015-search-unicorn]]."),
 ("mozilla", [(2021, "1. Khởi đầu", "Autocomplete của MDN chạy hoàn toàn ở trình duyệt: 11.690 tiêu đề, khoảng 144 KB nén, tải khi focus ô search.", "mozilla-2021-mdn-autocomplete-search")],
  " Ngoài incident, năm 2021 MDN kể một lựa chọn kiến trúc nhỏ: autocomplete search chạy hẳn ở client vì dữ liệu đủ nhỏ và phải chạy cả trên bản preview tĩnh [[mozilla-2021-mdn-autocomplete-search]]."),
 ("pinterest", [(2014, "2. Tăng trưởng", "Analytics cho doanh nghiệp: pipeline Hadoop MapReduce hằng ngày (khoảng 100 job, từng mất 19 giờ) ghi vào HBase gộp sẵn.", "pinterest-2014-analytics-pipeline")],
  " Mốc sớm nhất trong wiki là năm 2014: pipeline analytics batch hằng ngày trên Hadoop ghi vào HBase đã gộp sẵn [[pinterest-2014-analytics-pipeline]]."),
 ("riot-games", [(2021, "2. Tăng trưởng", "CI/CD của Legends of Runeterra: nhánh phân cấp, môi trường test theo nhánh, build plan theo hash, Iteration vs Merge Readiness; 50 dependency ≈ 60% tin cậy.", "riotgames-2021-runeterra-cicd")],
  " Năm 2021, Riot kể pipeline build/test/deploy của Legends of Runeterra, nơi chi phí một build hỏng đẩy việc kiểm tra xuống từng nhánh [[riotgames-2021-runeterra-cicd]]."),
 ("salesforce", [(2019, "2. Tăng trưởng", "Giám sát sản phẩm ghép từ microservice: khả dụng từ trên xuống, synthetic transaction cho ETL, outbound/inbound monitoring, cardinality cao để trong log.", "salesforce-2019-monitoring-microservices")],
  " Năm 2019, một team Salesforce kể cách trả lời \"sản phẩm có dùng được không\" khi nó ghép từ nhiều microservice [[salesforce-2019-monitoring-microservices]]."),
 ("tinder", [(2019, "3. Quy mô lớn", "Elasticsearch plugin nạp jar lúc chạy cho hàm relevance, phát hành qua canary và dark run; latency 500 → dưới 400 ms.", "tinder-2019-elasticsearch-plugins-phan-1"),
             (2019, "3. Quy mô lớn", "Danh sách bỏ qua dạng RoaringBitmap thay terms query: latency giảm khoảng 80%, CPU giảm 35–50%.", "tinder-2019-elasticsearch-plugins-phan-2")],
  " Cùng năm 2019, hệ gợi ý trên Elasticsearch được tối ưu bằng plugin nạp lúc chạy rồi bằng bitmap nén cho danh sách bỏ qua [[tinder-2019-elasticsearch-plugins-phan-1]] [[tinder-2019-elasticsearch-plugins-phan-2]]."),
 ("trivago", [(2018, "4. Điều chỉnh", "Hạ tầng ảnh: data center → AWS (2018) → một phần GCP, rồi thiết kế lại trên GCP (2022–2024); đổi ảnh chính từ khoảng một ngày xuống vài giây.", "trivago-2024-image-migration-gcp")],
  " Bài 2024 kể ba lần dời hạ tầng ảnh (2018 sang AWS, rồi GCP hai lần) và vì sao lần cuối phải thiết kế lại thay vì dời tiếp [[trivago-2024-image-migration-gcp]]."),
 ("walmart", [(2018, "2. Tăng trưởng", "Dashboard còn hàng dạng lambda: Kafka → Spark Streaming → Cassandra, Spark batch 6 giờ → Parquet → Tableau.", "walmart-2018-item-availability-analytics")],
  " Năm 2018, Walmart dựng nền tảng analytics còn hàng theo dạng lambda trên Kafka, Spark và Cassandra [[walmart-2018-item-availability-analytics]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
LABEL[("trivago", 2018, "trivago-2024-image-migration-gcp")] = "2018→2024"

# Đợt 18 (2026-10-18)
C.update({
"kubernetes": ("Kubernetes", """Hai nguồn đầu của dự án Kubernetes trong wiki kể quyết định kiến trúc nằm bên trong nền tảng mà nhiều công ty khác dựng lên trên. Năm 2018, kube-proxy dùng iptables (danh sách luật vốn cho firewall) là bottleneck thật của cluster 5.000 node dù control plane đã hỗ trợ cỡ đó; chế độ IPVS dùng hash table lên GA ở bản 1.11 [[kubernetes-2018-ipvs-load-balancing]]. Bài năm 2026 giải thích vì sao controller không làm sập API server: mọi lần đọc đi vào cache cục bộ dựng bằng list + watch, ghi mới đi thẳng server; cái giá là đọc có thể cũ và bộ nhớ phải được giới hạn chủ động [[kubernetes-2026-controller-runtime-cache]].""", [
 (2018, "3. Quy mô lớn", "kube-proxy chế độ IPVS lên GA (1.11): hash table thay cho danh sách luật iptables, vốn là bottleneck ở cluster 5.000 node.", "kubernetes-2018-ipvs-load-balancing"),
 (2026, "3. Quy mô lớn", "Giải thích cache của controller-runtime: list + watch theo resourceVersion, RealFIFO, index ngược, đọc cache/ghi server, kiểm soát bộ nhớ.", "kubernetes-2026-controller-runtime-cache")]),
"prometheus": ("Prometheus", """Nguồn đầu tiên của dự án Prometheus trong wiki là thay đổi giao thức remote read ở bản 2.13 (2019): thay vì gom toàn bộ kết quả chưa nén vào một message protobuf (tới 2,5 GB mỗi bên cho 10.000 series), server stream từng frame khoảng 1 MB chứa chính chunk nén của TSDB, nên bộ nhớ mỗi request gần như không đổi; Thanos là bên hưởng lợi chính [[prometheus-2019-remote-read-streaming]].""", [
 (2019, "3. Quy mô lớn", "Remote read dạng stream (STREAMED_XOR_CHUNKS): bộ nhớ khoảng 50 MB/request không đổi, latency giảm khoảng 2,5 lần; tương thích hai chiều.", "prometheus-2019-remote-read-streaming")]),
})
for k, add, story in [
 ("allegro", [(2024, "3. Quy mô lớn", "Migrate code tự động trên hơn 2.000 repo: Dependabot + GitHub App chạy OpenRewrite, hạn chót và force-merge PR build xanh.", "allegro-2024-tu-dong-migrate-code")],
  " Cũng năm 2024, với hơn 2.000 service, Allegro chuyển việc sửa breaking change của thư viện nội bộ sang PR tự động do chính người giữ thư viện viết recipe [[allegro-2024-tu-dong-migrate-code]]."),
 ("clickhouse", [(2025, "2. Tăng trưởng", "(Bài sản phẩm) CDC từ Postgres/TimescaleDB sang ClickHouse: snapshot song song theo ctid, xử lý chunk của hypertable, theo dõi replication slot.", "clickhouse-2025-cdc-timescale")],
  " Năm 2025, ClickHouse quảng bá connector CDC từ TimescaleDB, cho migrate từng bước hay cho hai kho cùng tồn tại [[clickhouse-2025-cdc-timescale]]."),
 ("ebay", [(2022, "3. Quy mô lớn", "Release hơn 3.000 thư viện sau khi bỏ Ant: DAG phụ thuộc + priority queue; Jenkins đổi từ push (2–3 ngày) sang pull (khoảng 2 giờ).", "ebay-2022-library-releases")],
  " Ở mảng công cụ, năm 2022 eBay kể cách release hàng nghìn thư viện theo DAG phụ thuộc, với worker tự kéo việc thay vì bị đẩy job [[ebay-2022-library-releases]]."),
 ("gocardless", [(2019, "2. Tăng trưởng", "Query LIMIT 1 trên bảng gần nửa tỉ dòng đột ngột chậm: n_distinct ước thiếu hai bậc do ANALYZE lấy mẫu theo page; tăng statistics target lên 5.000.", "gocardless-2019-postgres-query-planner")],
  " Năm 2019, khi DB khoảng 2 TB, một incident hiệu năng dẫn GoCardless vào bên trong query planner: thống kê sai làm planner chọn quét cả bảng [[gocardless-2019-postgres-query-planner]]."),
 ("grab", [(2024, "3. Quy mô lớn", "Data mesh phần 1 (Signals Marketplace, từ 2024): chủ theo domain, hợp đồng, chứng nhận; 75% query vào bảng chứng nhận, bảng P80 giảm hơn 58%.", "grab-2025-data-mesh-signals-marketplace"),
           (2026, "3. Quy mô lớn", "Data mesh phần 2: catalog Hubble tính chứng nhận từ event metadata, Genchi chạy test khi pipeline xong, registry hợp đồng giữ tham chiếu.", "grab-2026-data-mesh-certification")],
  " Hai phần đầu của series data mesh kể phần tổ chức (chủ sở hữu, chứng nhận, chỉ số chung) [[grab-2025-data-mesh-signals-marketplace]] và các công cụ tính chứng nhận theo event [[grab-2026-data-mesh-certification]]."),
 ("medium", [(2016, "2. Tăng trưởng", "Data source Spark cho DynamoDB: scan song song có rate limiting, backup ra S3 rồi nạp Redshift/Databricks.", "medium-2016-dynamodb-spark")],
  " Năm 2016, Medium open source công cụ đưa dữ liệu DynamoDB sang Spark để backup và nạp warehouse mà không ăn hết capacity của bảng production [[medium-2016-dynamodb-spark]]."),
 ("netflix", [(2020, "4. Điều chỉnh", "App Studio dùng kiến trúc lục giác để sống cạnh monolith đang bị tách; đổi nguồn đọc sang service mới bằng một dòng cấu hình trong 2 giờ.", "netflix-2020-hexagonal")],
  " Ở mảng Studio, năm 2020 một app mới đặt ranh giới repository để đổi nguồn dữ liệu từ monolith sang service mới mà không đụng logic [[netflix-2020-hexagonal]]."),
 ("render", [(2024, "2. Tăng trưởng", "DB nội bộ: query join theo trường JSON chạy hàng giờ vì thiếu thống kê trên biểu thức; CREATE STATISTICS đưa về dưới 1 ms.", "render-2024-postgres-stats"),
             (2026, "1. Khởi đầu", "Pipeline dữ liệu nội bộ (team 2 người): sentinel thay đoán giờ, chia model dbt theo phụ thuộc, ba chế độ chạy; ước tiết kiệm 100 nghìn USD/năm.", "render-2026-workflows-data-pipeline")],
  " Hai bài về hệ nội bộ: gỡ một query chậm bằng thống kê mở rộng của Postgres (2024) [[render-2024-postgres-stats]], và pipeline dữ liệu chờ tín hiệu thật thay vì chạy lại theo giờ (2026) [[render-2026-workflows-data-pipeline]]."),
 ("slack", [(2024, "4. Điều chỉnh", "Bỏ SSH khỏi hơn 700 job Airflow trên EMR (8 region, 3 quý): nộp job qua gateway Quarry → YARN, lệnh shell qua YARN Distributed Shell.", "slack-2026-emr-ssh-sang-rest")],
  " Ở data platform, lối tắt SSH vào master EMR từ khoảng 2017 lan tới hơn 700 job; năm 2024 Slack chuyển hết sang nộp job qua REST, mở đường cho Spark on Kubernetes [[slack-2026-emr-ssh-sang-rest]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
LABEL[("grab", 2024, "grab-2025-data-mesh-signals-marketplace")] = "2024→2025"
LABEL[("slack", 2024, "slack-2026-emr-ssh-sang-rest")] = "2017→2024"

# Đợt 19 (2026-10-18)
C.update({
"tigerdata": ("Tiger Data", """Tiger Data (trước là Timescale) là nhà cung cấp Postgres cho time-series; cả hai nguồn trong wiki là bài hướng dẫn kiêm quảng bá, nên mọi nhận định là theo Tiger Data. Chủ đề chung là **mặt ghi của index**: trên Postgres 16 mặc định, bảng 3 index sinh 4 bản ghi WAL mỗi dòng, khoảng 345 byte WAL cho dòng 40 byte, và khoảng 70% WAL là bảo trì index [[tigerdata-2026-chi-phi-mot-insert]]. Bài thứ hai biến điều đó thành quy trình quyết định: đo lợi ích bằng số buffer trong EXPLAIN, đo chi phí theo cột đầu của index (rải chèn hay dồn chèn), rồi so trần ingest có index với đỉnh tải [[tigerdata-2026-composite-index-chi-phi-ghi]]. Cả hai kết thúc bằng lời giới thiệu engine cột và hypertable của họ.""", [
 (2026, "2. Tăng trưởng", "(Nhà cung cấp) Đo write amplification của một insert: 4 bản ghi WAL/dòng với 3 index, khoảng 70% WAL là bảo trì index; bốn cách giảm theo rủi ro.", "tigerdata-2026-chi-phi-mot-insert"),
 (2026, "2. Tăng trưởng", "(Nhà cung cấp) Composite index có đáng chi phí ghi: buffer tiết kiệm vs mật độ lá 57,6%, WAL thêm, trần ingest −7,8%; so với đỉnh ingest.", "tigerdata-2026-composite-index-chi-phi-ghi")]),
"etcd": ("etcd", """Nguồn duy nhất của etcd trong wiki là hướng dẫn thiết kế triển khai trên AWS EC2 (đăng 2017, chuyển từ tài liệu cũ). Điểm chính theo etcd: kho đồng thuận mạnh thêm node là thêm độ bền nhưng ghi chậm đi, nên scale dọc chứ không scale ngang; ASG dùng để giữ số node chứ không để co giãn; tối thiểu 3 thành viên trên 2 AZ; EBS bền hơn nhưng chậm và dao động hơn instance store [[etcd-2017-trien-khai-tren-aws]].""", [
 (2017, "3. Quy mô lớn", "Hướng dẫn chạy etcd trên EC2: scale dọc, ASG để tự chữa lành, 3 thành viên/2 AZ, snapshot lên S3, EBS vs instance store.", "etcd-2017-trien-khai-tren-aws")]),
})
for k, add, story in [
 ("render", [(2024, "2. Tăng trưởng", "Phần 1 câu chuyện query chậm: deploy staging tắc vì migration chờ lock sau một query ad-hoc chạy 4 giờ; tìm bằng pg_stat_activity, pg_blocking_pids.", "render-2024-postgres-query-don-gian")],
  " Phần đầu của câu chuyện đó (2024) kể cách tìm ra query: một query ad-hoc từ `psql` giữ lock làm migration của mọi lần deploy chồng lên nhau [[render-2024-postgres-query-don-gian]]."),
 ("booking", [(2015, "3. Quy mô lớn", "Đo parallel replication (MariaDB 10.0) trên workload production: chỉ 1,3–2,1 lần; theo Booking không phải lời giải để tránh sharding.", "booking-2015-parallel-replication-benchmark"),
              (2016, "3. Quy mô lớn", "Optimistic parallel replication (MariaDB 10.1): tốt hơn kiểu bảo thủ, tốt nhất 3,78 lần nhờ prefetch IO; DDL dày đặc làm tắc pipeline.", "booking-2016-optimistic-parallel-replication")],
  " Năm 2015–2016, Booking đo parallel replication của MySQL/MariaDB trên chính workload production để xem có nâng được trần ghi của master hay không: kiểu bảo thủ chỉ 1,3–2,1 lần [[booking-2015-parallel-replication-benchmark]], kiểu lạc quan tới 3,78 lần nhưng vẫn xa mức mong muốn [[booking-2016-optimistic-parallel-replication]]."),
 ("redpanda", [(2023, "2. Tăng trưởng", "(Bài khách, Equal Experts) Hệ cảnh báo thị trường đổi Kafka managed sang Redpanda tự host trên Graviton để đạt latency vài chục ms.", "redpanda-2023-equal-experts-kafka-sang-redpanda")],
  " Trước đó, một bài khách năm 2023 kể dự án FinTech đổi từ Kafka managed sang Redpanda tự host vì latency, giữ nguyên client Kafka [[redpanda-2023-equal-experts-kafka-sang-redpanda]]."),
 ("warpstream", [(2025, "3. Quy mô lớn", "(Bài của Grafana Labs) Mimir tách write/read path qua Kafka; Grafana Cloud chọn WarpStream để chạy đa AZ không phí giữa AZ.", "warpstream-2025-grafana-labs-kien-truc"),
                 (2025, "3. Quy mô lớn", "(Case study Robinhood) Log từ Kafka trên EBS sang WarpStream: migration hai pha, HPA theo AZ, rẻ hơn 45%.", "warpstream-2025-robinhood-logging")],
  " Hai case study năm 2025 cho thấy ai dùng Kafka trên object storage và vì sao: Grafana Labs tách write path khỏi read path của Mimir và tránh phí giữa AZ [[warpstream-2025-grafana-labs-kien-truc]]; Robinhood chuyển log theo giờ giao dịch, rẻ hơn 45% [[warpstream-2025-robinhood-logging]]."),
 ("alibaba", [(2026, "3. Quy mô lớn", "(Nhà cung cấp) Kafka × OSS Tables: bỏ job Flink chỉ để chép vào Iceberg, đưa schema, CDC upsert, file nhỏ, commit vào sát broker.", "alibaba-2026-kafka-sang-iceberg")],
  " Cùng năm 2026, team Messaging quảng bá việc đổ dữ liệu Kafka thẳng vào bảng Iceberg trên object storage, bỏ job ETL trung gian cho trường hợp chỉ cần chép [[alibaba-2026-kafka-sang-iceberg]]."),
 ("kubernetes", [(2026, "4. Điều chỉnh", "Storage version migration GA (1.37): controller tự ghi lại object cũ sang storage version mới, cần trước khi gỡ version CRD hay sau khi bật mã hoá.", "kubernetes-2026-storage-version-migration"),
                 (2026, "4. Điều chỉnh", "Viết lại kpromo qua chín pha, không đổi giao diện: pipeline bảy pha tuần tự hết lỗi rate limit, code nhỏ đi 20%, 17 giờ → 15 phút.", "kubernetes-2026-viet-lai-image-promoter")],
  " Năm 2026 còn có hai thay đổi ở tầng vận hành của chính dự án: API khai báo để ghi lại toàn bộ object cũ khi đổi storage version [[kubernetes-2026-storage-version-migration]], và việc viết lại công cụ promote image mà mọi bản phát hành phụ thuộc, theo từng pha, không ai nhận ra [[kubernetes-2026-viet-lai-image-promoter]]."),
 ("disney-hotstar", [(2020, "3. Quy mô lớn", "CI/CD: Jenkins → GoCD trên Kubernetes; elastic agent lấy secret từ Vault, pipeline và cấu hình GoCD là code, tự viết backup và exporter.", "hotstar-2020-gocd-tren-kubernetes")],
  " Cũng năm 2020, Platform Team đổi CI/CD sang GoCD trên Kubernetes để biết chính xác artifact nào đang ở production [[hotstar-2020-gocd-tren-kubernetes]]."),
 ("prometheus", [(2026, "4. Điều chỉnh", "Feature flag use-uncached-io: ghi chunk lúc compaction bằng direct I/O, page cache giảm 20–50%.", "prometheus-2026-uncached-io")],
  " Năm 2026, Prometheus thêm chế độ ghi bỏ qua page cache cho compaction, để bộ nhớ của container dễ đoán hơn [[prometheus-2026-uncached-io]]."),
 ("neon", [(2026, "3. Quy mô lớn", "(Nhà cung cấp) Restore = tạo branch tại một LSN trên storage bất biến (safekeeper, pageserver, object storage), tính bằng giây.", "neon-2026-restore-theo-branch")],
  " Cùng năm, Neon giải thích vì sao kiến trúc tách compute khỏi storage biến restore từ việc chép dữ liệu hàng giờ thành thao tác metadata [[neon-2026-restore-theo-branch]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 20 (2026-10-18)
C.update({
"bytedance": ("ByteDance", """ByteDance đưa Go vào năm 2014 cho push service giữ nhiều kết nối, rồi để Go lan ra bằng framework chung: Kite (RPC) và Ginex (HTTP) năm 2016. Kite gắn chặt Thrift nên từ nửa sau 2019 họ viết lại thành **Kitex** cùng thư viện network Netpoll; tới 9/2021 hơn 30.000 microservice chạy Kitex, và bộ middleware được open source thành CloudWeGo theo nguyên tắc một bộ code cho trong và ngoài [[bytedance-2022-cloudwego-middleware]]. Bài 2024 tổng kết tối ưu cả chuỗi của một RPC: codec sinh code rồi JIT, network zero-copy, bộ nhớ chia sẻ tới sidecar mesh, pod affinity để biến gọi khác máy thành cùng máy, tune GC và hiểu đúng giới hạn CPU của container [[bytedance-2024-kitex-performance]].""", [
 (2014, "2. Tăng trưởng", "Go cho push service (2014), Kite/Ginex (2016); viết lại thành Kitex + Netpoll từ 2019, nội bộ 10/2020, hơn 30.000 microservice (9/2021); open source CloudWeGo.", "bytedance-2022-cloudwego-middleware"),
 (2019, "3. Quy mô lớn", "Tối ưu Kitex 2019–2023: FastThrift/JIT (codec 3,58% → 0,78% CPU), Netpoll, ShmIPC tới sidecar, pod affinity, gctuner, CPU throttling của cgroup.", "bytedance-2024-kitex-performance")]),
"scylladb": ("ScyllaDB", """Nguồn duy nhất của ScyllaDB trong wiki là bài tổng kết series điều tra hiệu năng I/O trên instance NVMe (AWS i7i, 2026): firmware báo sai sector vật lý làm công cụ đo đánh giá thấp đĩa và IO Scheduler dùng đĩa như model kém hơn; XFS block 1K trên NVMe 4K gây read-modify-write; và ở application layer, kích thước request cùng số request đang bay quyết định có bão hoà được thiết bị hay không [[scylladb-2026-storage-io-pitfalls]].""", [
 (2026, "3. Quy mô lớn", "(Nhà cung cấp) Checklist I/O ba tầng: sector size báo sai (−25% IOPS đọc, −42% ghi), XFS 4K, fallocate/truncate, Little's Law, request 128K.", "scylladb-2026-storage-io-pitfalls")]),
"redis": ("Redis", """Nguồn duy nhất của Redis (công ty) trong wiki là bài về atomic slot migration ở Redis 8.4: Redis Cluster dời hash slot giữa shard bằng cách chép snapshot của cả slot kèm luồng delta rồi chuyển quyền một lần, thay cho việc `MIGRATE` từng key với redirect, lệnh nhiều key lỗi và trạng thái lơ lửng khi hỏng giữa chừng; theo benchmark của Redis, nhanh tới 30 lần [[redis-2026-atomic-slot-migration]].""", [
 (2026, "3. Quy mô lớn", "(Nhà cung cấp) Atomic slot migration (Redis 8.4): chép cả slot + delta, chuyển quyền nguyên tử; scale 3 → 4 shard trong 6,4 giây, nhanh tới 30 lần.", "redis-2026-atomic-slot-migration")]),
})
for k, add, story in [
 ("booking", [(2015, "3. Quy mô lớn", "Parallel replication lấy song song từ binlog group commit; intermediate master chia độ song song 2 đến gần 4 lần, thay bằng Binlog Server.", "booking-2015-better-parallel-replication"),
              (2015, "3. Quy mô lớn", "Slave group commit (MariaDB 10.0) cho intermediate master trên đĩa dùng chung với sync_binlog=1: chia chi phí fsync cho cả nhóm, theo kịp master.", "booking-2015-slave-group-commit")],
  " Hai phần đầu của series (3/2015) giải thích cơ chế: độ song song lấy từ group commit của master bị intermediate master làm rơi mất, nên phải thay bằng Binlog Server [[booking-2015-better-parallel-replication]]; và group commit trên slave chia chi phí fsync cho intermediate master ở DC xa nằm trên đĩa dùng chung [[booking-2015-slave-group-commit]]."),
 ("tigerbeetle", [(2024, "2. Tăng trưởng", "(Nhà cung cấp) Lý do ra đời: payments switch tốn 10–20 câu SQL mỗi giao dịch trong khi giữ row lock; debit/credit là primitive, 8000 giao dịch/request.", "tigerbeetle-2024-transaction-processing")],
  " Bài 2024 kể lý do ra đời: theo nhà sáng lập, row lock giữ qua network round-trip và vài tài khoản nội bộ nóng làm database đa dụng không scale được ghi sổ kép, nên TigerBeetle gom tới 8000 giao dịch vào một request và bỏ row lock [[tigerbeetle-2024-transaction-processing]]."),
 ("cloudflare", [(2026, "3. Quy mô lớn", "Security Insights tăng throughput quét hơn 10 lần: consumer Kafka theo lô, làn nhanh/chậm, UNNEST/COPY, API active-passive theo DB, scheduler có jitter và rate limit thích ứng.", "cloudflare-2026-scaling-security-scans")],
  " Cũng năm 2026, hệ quét Security Insights tăng throughput hơn 10 lần mà không thêm partition hay máy: đọc Kafka theo lô và tách làn chậm, ghi Postgres theo lô, đưa API về cạnh database chính, và rải đều lịch quét [[cloudflare-2026-scaling-security-scans]]."),
 ("yahoo", [(2015, "3. Quy mô lớn", "Khoảng 2.300 node Storm; tự viết benchmark streaming (Kafka → Redis, cửa sổ 10 giây): Storm, Flink latency dưới giây, Spark micro-batch bậc thang.", "yahoo-2015-streaming-benchmark")],
  " Cũng năm 2015, team Storm của Yahoo (khoảng 2.300 node) tự viết benchmark gần tải thật để so Storm với Flink và Spark Streaming [[yahoo-2015-streaming-benchmark]]."),
 ("warpstream", [(2025, "4. Điều chỉnh", "(Nhà cung cấp) Schema Linking: reconcile liên tục schema registry nguồn sang WarpStream, giữ nguyên schema ID, control plane chỉ thấy metadata.", "warpstream-2025-schema-linking")],
  " Để khách chuyển sang, WarpStream migrate cả schema registry bằng vòng reconcile liên tục giữ nguyên schema ID (2025) [[warpstream-2025-schema-linking]]."),
 ("planetscale", [(2026, "3. Quy mô lớn", "Bài giải thích: operator Postgres/MySQL là feedback controller level-triggered; snapshot quan sát, status ghi cuối, sự kiện qua ngưỡng, resync.", "planetscale-2026-k8s-feedback-loops")],
  " Một bài 2026 giải thích operator của họ như vòng điều khiển: sự kiện chỉ để đánh thức, quyết định dựa trên trạng thái hiện tại [[planetscale-2026-k8s-feedback-loops]]."),
 ("kubernetes", [(2024, "3. Quy mô lớn", "(Bài khách, Cozystack) Extension API server qua aggregation layer: kind động theo tên Helm chart, proxy hai chiều sang HelmRelease, RBAC theo kind.", "kubernetes-2024-cozystack-api-server")],
  " Một bài khách năm 2024 (Cozystack) cho thấy cách mở rộng khác CRD: extension API server không dùng etcd, dịch resource công khai sang HelmRelease nội bộ [[kubernetes-2024-cozystack-api-server]]."),
 ("prometheus", [(2026, "4. Điều chỉnh", "Hướng tới lưu mẫu phức hợp cho mọi loại metric (NHCB, native summary), OpenMetrics 2.0, Remote Write 2.0, kèm chế độ tương thích lúc đọc.", "prometheus-2026-composite-samples")],
  " Cùng năm, một maintainer mô tả hướng bỏ dần mô hình chỉ lưu float: histogram và các kiểu phức hợp lưu nguyên tử, query cũ vẫn chạy nhờ dịch ngược lúc đọc [[prometheus-2026-composite-samples]]."),
 ("anthropic", [(2026, "3. Quy mô lớn", "Managed Agents: tách session log, harness, sandbox khỏi một container; container và harness thành cattle, TTFT p50 −60%, p95 −90%.", "anthropic-2026-managed-agents")],
  " Bài 2026 kể việc tách hạ tầng chạy agent dài hạn: từ một container chứa tất cả (pet) sang log phiên bền đứng ngoài, harness stateless và sandbox cấp khi cần [[anthropic-2026-managed-agents]]."),
 ("neon", [(2025, "2. Tăng trưởng", "(Nhà cung cấp, ví dụ giả định) Event trigger cho DDL + bảng outbox + LISTEN/NOTIFY: thay đổi schema thành sự kiện at-least-once trong Postgres.", "neon-2025-postgres-as-platform")],
  " Một bài hướng dẫn năm 2025 dùng event trigger, outbox và LISTEN/NOTIFY để biến thay đổi schema thành sự kiện ngay trong Postgres [[neon-2025-postgres-as-platform]]."),
 ("flyio", [(2024, "2. Tăng trưởng", "Object storage qua đối tác Tigris: S3-compatible, FoundationDB cho metadata, NVMe làm cache, phân phối object tới region có nhu cầu.", "flyio-2024-tigris-object-storage")],
  " Năm 2024, thay vì tự làm object storage, Fly.io hợp tác với Tigris: storage tương thích S3 tự phân phối object tới region có nhu cầu [[flyio-2024-tigris-object-storage]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 21 (2026-10-18)
C.update({
"duckdb": ("DuckDB Labs", """Nguồn duy nhất của DuckDB Labs trong wiki là bài về data inlining của DuckLake (2026): vì catalog là một database, thay đổi nhỏ (dưới 10 dòng) được ghi thẳng vào catalog thay vì thành file Parquet trên object storage, rồi flush thành một file khi checkpoint; theo benchmark của họ, streaming vào lake nhanh hơn Iceberg hai bậc vì không sinh file nhỏ [[duckdb-2026-ducklake-data-inlining]].""", [
 (2026, "3. Quy mô lớn", "(Nhà cung cấp) Data inlining: ghi nhỏ vào database catalog, flush ra Parquet khi checkpoint; chèn 5,2 lần, aggregation 926 lần nhanh hơn không inline.", "duckdb-2026-ducklake-data-inlining")]),
"snowflake": ("Snowflake", """Nguồn duy nhất của Snowflake trong wiki là bài về write path của Adaptive Warehouses (2026): micro-partition bất biến làm sửa nhỏ thành viết lại lớn, nên họ ghi delta + bitmap, dùng lại thống kê cột, rồi chồng I/O với CPU khi chờ I/O lộ ra; một MERGE từ 6 phút 28 giây còn 28 giây, theo Snowflake có phần nhờ phần cứng mới [[snowflake-2026-adaptive-warehouses]].""", [
 (2026, "3. Quy mô lớn", "(Nhà cung cấp) Adaptive write path: ghi delta, dùng lại thống kê, prefetch + cache metadata, xếp cột theo workload; byte ghi giảm 545 lần trong một MERGE.", "snowflake-2026-adaptive-warehouses")]),
"memsql": ("MemSQL (SingleStore)", """MemSQL (sau đổi tên SingleStore) do hai cựu kỹ sư Facebook lập năm 2011. Bài phỏng vấn trên HighScalability năm 2012 kể thiết kế của bản đầu: dữ liệu vừa RAM, lock-free mọi nơi, skip list thay B-tree, MVCC, SQL biên dịch sang C++, độ bền bằng group commit + snapshot; phân tán theo aggregator/leaf shared-nothing, chưa có giao dịch xuyên shard [[memsql-2012-kien-truc]].""", [
 (2011, "1. Khởi đầu", "Lập công ty (1/2011), 14 tháng ẩn danh; khách đầu tiên qua Y Combinator lên 1 triệu user trong 6 tuần.", "memsql-2012-kien-truc"),
 (2012, "2. Tăng trưởng", "Bản đầu: in-memory, lock-free, skip list, MVCC, codegen SQL → C++, group commit; replication theo dòng; phân tán aggregator/leaf sắp ra.", "memsql-2012-kien-truc")]),
})
C["scylladb"] = (C["scylladb"][0], """ScyllaDB trong wiki là các bài kỹ thuật năm 2026 của nhà cung cấp. Series ba phần về I/O trên instance NVMe (AWS i7i): một giá trị mặc định `INT_MAX` trong IO Scheduler bóp băng thông ở khoảng 8,5 GB/s [[scylladb-2026-bigger-instances-khong-scale]]; sau khi sửa, throughput ghi lại giảm vì XFS block 1K (do script cài đặt đặt) làm request căn lệch và đĩa phải read-modify-write [[scylladb-2026-ghi-xuong-dia-xfs]]; phần tổng kết gom thành checklist ba tầng đĩa, filesystem, ứng dụng [[scylladb-2026-storage-io-pitfalls]]. Từ việc giám sát IO stack, họ đề xuất integrated gauge (tích phân giá trị theo thời gian) cho các đại lượng dao động nhanh như độ dài queue [[scylladb-2026-integrated-gauges-io]]. Một driver Rust cho API tương thích DynamoDB cân tải phía client thay vì dồn vào một endpoint như SDK của AWS [[scylladb-2026-rust-driver-dynamodb]].""", C["scylladb"][2] + [
 (2026, "3. Quy mô lớn", "(Nhà cung cấp, phần 1) IOTune đo thiếu trên i7i lớn: `INT_MAX` mặc định vào công thức fair queue khi không cấu hình, trần khoảng 8,5 GB/s; sửa một dòng.", "scylladb-2026-bigger-instances-khong-scale"),
 (2026, "3. Quy mô lớn", "(Nhà cung cấp, phần 2) Ghi giảm khoảng 10%: firmware báo sai sector, XFS block 1K làm request 128K căn lệch → read-modify-write; format XFS 4K.", "scylladb-2026-ghi-xuong-dia-xfs"),
 (2026, "3. Quy mô lớn", "(Nhà cung cấp) Integrated gauge cho độ dài queue IO của Seastar: cộng dồn giá trị × thời gian, `rate()` ra trung bình.", "scylladb-2026-integrated-gauges-io"),
 (2026, "3. Quy mô lớn", "(Nhà cung cấp) Driver Rust cho Alternator: cân tải phía client (round-robin/key affinity), bỏ header thừa; throughput hơn SDK AWS khoảng 58%.", "scylladb-2026-rust-driver-dynamodb")])
C["spotify"] = (C["spotify"][0], """Hai nguồn của Spotify trong wiki đều về nền tảng nội bộ Backstage. Năm 2021, khi team hạ tầng giữ cluster Kubernetes ở nhiều region và team tính năng chỉ deploy lên, Spotify viết plugin Kubernetes cho Backstage để người sở hữu service xem service của mình trên mọi cluster ở một chỗ [[spotify-2021-kubernetes-cho-developer]]. Năm 2025–2026, lineage trong Backstage và công cụ Fleet Management (cùng coding agent Honk) được dùng để chuyển khoảng 1.800 pipeline khỏi hai dataset bị khai tử; phần không chuẩn hoá hoặc thiếu test thì tự động hoá không với tới [[spotify-2026-honk-migrate-dataset]].""", C["spotify"][2] + [
 (2025, "3. Quy mô lớn", "Khai tử hai dataset (khoảng 1.800 pipeline phụ thuộc): lineage Backstage + Fleetshift + coding agent, 240 PR tự động; bỏ Scio vì không chuẩn hoá.", "spotify-2026-honk-migrate-dataset")])
for k, add, story in [
 ("bytedance", [(2021, "3. Quy mô lớn", "Framework HTTP: lớp bọc Gin → Hertz trên Netpoll (1.0 nội bộ 7/2021); hơn 10.000 service, đỉnh hơn 40 triệu QPS (2022); đã open source.", "bytedance-2022-hertz-http-framework")],
  " Phía HTTP đi cùng đường: lớp bọc Gin được thay bằng Hertz trên Netpoll năm 2021, tới 2022 chạy hơn 10.000 service [[bytedance-2022-hertz-http-framework]]."),
 ("kubernetes", [(2024, "4. Điều chỉnh", "Streaming của kubectl (exec/attach/cp/port-forward) đổi SPDY → WebSocket qua feature gate từ v1.29, mặc định ở v1.31.", "kubernetes-2024-spdy-sang-websockets")],
  " Cũng năm 2024, streaming của `kubectl` rời SPDY (proxy hiện đại không hỗ trợ) sang WebSocket, bật dần qua ba bản [[kubernetes-2024-spdy-sang-websockets]]."),
 ("deno", [(2023, "2. Tăng trưởng", "Deno Queues trên Deno KV: enqueue trong cùng giao dịch với ghi KV, at-least-once, retry 5 lần rồi bỏ.", "deno-2023-deno-queues")],
  " Trên Deno KV họ dựng tiếp Deno Queues, cho phép phát việc trong cùng giao dịch với lệnh ghi [[deno-2023-deno-queues]]."),
 ("mercari", [(2026, "3. Quy mô lớn", "CI tự host trên GKE: ARC sang Kubernetes mode để cache image trên node; device plugin `runner-quota` sửa `OutOfPods` và autoscaler; pipeline nhanh hơn 30–40%.", "mercari-2026-cache-ci-image-runner-tam")],
  " Năm 2026, team Platform làm CI nhanh hơn 30–40% bằng cách để image cache trên node và dùng một tài nguyên giả (device plugin) để scheduler và autoscaler hiểu ràng buộc của runner [[mercari-2026-cache-ci-image-runner-tam]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 22 (2026-10-18)
C.update({
"postman": ("Postman", """Nguồn duy nhất của Postman trong wiki: service Sync (một trong những service đầu tiên) ôm cả WebSocket lẫn giao dịch DB, phình thành monolith nhiều team cùng sửa; năm 2019, gần 1 triệu kết nối đồng thời, mỗi lần deploy là một đợt kết nối lại mất 6–8 giờ mới hồi. Họ tách gateway Bifrost (giữ kết nối, ít deploy) khỏi API (logic), chuyển dần qua service bootstrap mà không phát hành client mới [[postman-2020-trieu-ket-noi-dong-thoi]].""", [
 (2019, "3. Quy mô lớn", "Sync gần 1 triệu WebSocket; deploy gây kết nối lại hàng loạt 6–8 giờ; tách gateway Bifrost (Fastify + Redis) và API; chuyển dần qua Godserver (2019–2020).", "postman-2020-trieu-ket-noi-dong-thoi")]),
})
C["etcd"] = (C["etcd"][0], """Hai nguồn của etcd trong wiki. Hướng dẫn triển khai trên AWS EC2 (đăng 2017): theo etcd, kho đồng thuận mạnh thêm node là thêm độ bền nhưng ghi chậm đi, nên scale dọc chứ không scale ngang; ASG dùng để giữ số node chứ không để co giãn; EBS bền hơn nhưng chậm hơn instance store [[etcd-2017-trien-khai-tren-aws]]. Năm 2025, nâng cấp v3.5 → v3.6 hỏng vì membership ghi ở hai kho và một bug từ 2021 chỉ ghi promote learner vào kho cũ; lỗi ngủ yên tới khi kho mới thành source of truth, và bản sửa đầu sót trường hợp learner nhận snapshot sai từ máy cũ [[etcd-2025-loi-nang-cap-3-5-len-3-6]].""", C["etcd"][2] + [
 (2021, "4. Điều chỉnh", "Bug từ v3.5.1: promote learner chỉ ghi v2store; lộ ra khi nâng v3.6 (v3store là source of truth); sửa v3.5.20, rồi v3.5.24 cho ca snapshot từ máy cũ (2025).", "etcd-2025-loi-nang-cap-3-5-len-3-6")])
for k, add, story in [
 ("linkedin", [(2015, "3. Quy mô lớn", "inCapacity: call graph realtime từ trace (Samza/Kafka), pagekey, self-latency, tìm root cause tự động, chi phí và capacity theo trang.", "linkedin-2015-real-time-distributed-tracing")],
  " Ở mảng quan sát, năm 2015 họ dựng call graph realtime từ tracing phân tán, gắn trang khởi phát vào trace để tìm root cause và tính chi phí theo trang [[linkedin-2015-real-time-distributed-tracing]]."),
 ("pinterest", [(2010, "1. Khởi đầu", "1 MySQL nhỏ trên Rackspace (3/2010) → EC2, MySQL + slave, MongoDB cho counter (1/2011).", "pinterest-2013-tu-0-den-hang-chuc-ty-pageview"),
                (2011, "2. Tăng trưởng", "Gấp đôi mỗi 1,5 tháng: 5 công nghệ DB (Cassandra, Membase, Mongo...) hỏng đủ kiểu; kiến trúc lại về MySQL shard + Redis + Memcache + Solr (1/2012).", "pinterest-2013-tu-0-den-hang-chuc-ty-pageview"),
                (2012, "3. Quy mô lớn", "Preshard 8 máy × 512 DB, ID 64 bit nhúng shard ID; chuyển dữ liệu 4–5 tháng có feature freeze; 88 MySQL, 200 Memcache, 40 kỹ sư (10/2012).", "pinterest-2013-tu-0-den-hang-chuc-ty-pageview"),
                (2017, "3. Quy mô lớn", "Pintrace: tracing Python/Java qua framework chung, lấy mẫu 0,3%, collector Spark Streaming → Elasticsearch, open source vào OpenZipkin.", "pinterest-2017-distributed-tracing")],
  " Trước đó, theo talk được HighScalability tóm tắt (2013), họ đi từ một MySQL (2010) qua giai đoạn năm công nghệ DB cùng hỏng tới MySQL shard thủ công với ID nhúng shard (2012) [[pinterest-2013-tu-0-den-hang-chuc-ty-pageview]]; năm 2017 họ dựng tracing phân tán Pintrace [[pinterest-2017-distributed-tracing]]."),
 ("stripe", [(2019, "3. Quy mô lớn", "Canonical log line: một dòng mỗi request mỗi service; schema protobuf, Kafka → S3 → Redshift/Presto, nuôi Developer Dashboard.", "stripe-2019-canonical-log-lines")],
  " Năm 2019, họ kể kỹ thuật canonical log line: mỗi request phát một dòng log gom mọi thông tin chính, dùng cho cả điều tra incident, analytics và dashboard của khách [[stripe-2019-canonical-log-lines]]."),
 ("discord", [(2026, "3. Quy mô lớn", "Tracing cho Elixir: Envelope mang trace context qua message passing; lấy mẫu theo kích thước fan-out; bỏ giải context của request không lấy mẫu.", "discord-2026-tracing-elixir")],
  " Năm 2026 họ thêm tracing vào stack Elixir: bọc message để mang trace context, lấy mẫu theo số người nhận của fan-out và cắt overhead của chính tracing [[discord-2026-tracing-elixir]]."),
 ("clickhouse", [(2024, "3. Quy mô lớn", "(Khách LinkedIn) Tracing trên ClickHouse: 0,8 nghìn tỉ span/ngày ở 1% mẫu; 2025–2026 gom metadata 13 tỉ metric từ ba hệ về một shard sau gateway.", "clickhouse-2026-linkedin-tracing-sang-metric")],
  " Một bài 2026 kể lại hệ của khách hàng LinkedIn: tracing rồi metadata metric trên ClickHouse, migrate trong suốt nhờ gateway [[clickhouse-2026-linkedin-tracing-sang-metric]]."),
 ("disney-hotstar", [(2019, "3. Quy mô lớn", "Pub/sub MQTT (EMQX) cho Social Feed IPL: tách node publish, ELB pre-warm, reverse bridge thay cluster; 50 triệu kết nối với 200 node.", "hotstar-2019-pubsub-50m-ket-noi")],
  " Cùng năm 2019, Social Feed realtime cần pub/sub cho 50 triệu kết nối: họ bỏ cơ chế cluster của broker MQTT, để mỗi node subscribe tự kéo tin từ node publish [[hotstar-2019-pubsub-50m-ket-noi]]."),
 ("triggerdev", [(2025, "3. Quy mô lớn", "Realtime: replication slot Postgres qua ElectricSQL + long poll thay WebSocket; JWT có scope; rate limit Redis Lua; 20.000 cập nhật/giây.", "triggerdev-2025-realtime-20000-update")],
  " Năm 2025 họ dựng realtime bằng chính WAL của Postgres (replication slot qua ElectricSQL) và long poll thay vì WebSocket [[triggerdev-2025-realtime-20000-update]]."),
 ("netflix", [(2021, "3. Quy mô lớn", "Prodicle Distribution chuyển workflow bất đồng bộ (watermark) lên nền tảng Cosmos có cổng quan sát Nirvana (1–4/2021).", "netflix-2021-observability-async-workflow")],
  " Năm 2021 một team sản phẩm của Studio chuyển workflow bất đồng bộ lên nền tảng nội bộ Cosmos để có observability sẵn [[netflix-2021-observability-async-workflow]]."),
 ("flyio", [(2020, "2. Tăng trưởng", "Nền tảng ban đầu: proxy Rust + driver Nomad (Firecracker).", "flyio-2023-tach-scheduler-khoi-orchestrator"),
            (2023, "4. Điều chỉnh", "Bỏ Nomad: orchestrator `flyd` kiểu thị trường, mỗi worker là source of truth (BoltDB), trạng thái toàn hệ qua Corrosion, chính sách đẩy ra client.", "flyio-2023-tach-scheduler-khoi-orchestrator")],
  " Năm 2023 họ thay Nomad bằng orchestrator tự viết `flyd`: không bin packing, không đồng thuận, thất bại nhanh và sync để scale từ 0 theo request [[flyio-2023-tach-scheduler-khoi-orchestrator]]."),
 ("alibaba", [(2022, "4. Điều chỉnh", "(Blog Apache Dubbo) Thay HSF bằng Dubbo3: hơn 2.000 ứng dụng, 400.000 node trước Double 11 2022; Ele.me thay hệ tự xây; service discovery theo ứng dụng.", "alibaba-2023-dubbo3-thay-hsf2")],
  " Ở tầng microservice, framework RPC nội bộ HSF và hệ của Ele.me hội tụ về Dubbo3 open source năm 2021–2022 [[alibaba-2023-dubbo3-thay-hsf2]]."),
 ("slack", [(2026, "4. Điều chỉnh", "Xây lại preference thông báo: trường mới + backfill + diễn giải dữ liệu cũ lúc đọc thay vì viết lại tại chỗ.", "slack-2026-xay-lai-notifications")],
  " Năm 2026, khi xây lại thông báo, họ đổi nghĩa preference của hàng triệu user bằng trường mới và diễn giải lúc đọc để giữ đường rollback [[slack-2026-xay-lai-notifications]]."),
 ("stack-overflow", [(2025, "4. Điều chỉnh", "Ingress-NGINX bị khai tử (11/2025): đánh giá ba Gateway API bằng test từ cấu hình production, chọn Istio (bài 5/2026).", "stackoverflow-2026-thay-ingress-nginx")],
  " Năm 2026, khi Ingress-NGINX bị khai tử, họ đánh giá và chọn Istio làm Gateway API cho các cluster Kubernetes [[stackoverflow-2026-thay-ingress-nginx]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 23 (2026-10-18)
C.update({
"nubank": ("Nubank", """Nguồn duy nhất của Nubank trong wiki (2019): thay vì mỗi team nhỏ (2–8 người) tự trực, họ gộp nhiều team vào một lịch on-call chung để mỗi on-call engineer ít ngày hơn, với điều kiện mọi alert có runbook thử với người ngoài team và không còn alert chập chờn; team sở hữu là lớp hai best-effort [[nubank-2019-on-call-dung-chung]].""", [
 (2019, "3. Quy mô lớn", "Lịch on-call chung cho nhiều team: 5 ca/tuần, runbook bắt buộc, không alert chập chờn, lớp hai best-effort; dọn alert trước khi gộp.", "nubank-2019-on-call-dung-chung")]),
"loveholidays": ("Loveholidays", """Nguồn duy nhất của Loveholidays trong wiki (2021): với văn hoá "you build it, you run it", team Platform cấp sẵn rule alert Prometheus chung, còn việc định tuyến tới đúng team dựa vào nhãn `team` gắn trên resource Kubernetes và được kéo vào alert bằng `kube_*_labels` [[loveholidays-2021-alert-routing-theo-team]].""", [
 (2021, "3. Quy mô lớn", "Định tuyến alert theo nhãn team trên resource (kube_*_labels + group_right); hơn 1 triệu time series, 10 TB Prometheus.", "loveholidays-2021-alert-routing-theo-team")]),
"memgraph": ("Memgraph", """Memgraph là công ty graph database. Năm 2026 họ bỏ colocation tự giữ máy cho CI và benchmark sang thuê Hetzner, chi phí giảm khoảng một nửa; CI chạy trên vCPU dùng chung, benchmark trên bare metal để giảm nhiễu [[memgraph-2026-chuyen-sang-hetzner]].""", [
 (2026, "4. Điều chỉnh", "Colocation → Hetzner: chi phí −50%, build nhanh hơn 35%, benchmark trên bare metal (phương sai thấp hơn hơn 10 lần so với vCPU dùng chung).", "memgraph-2026-chuyen-sang-hetzner")]),
})
for k, add, story in [
 ("monzo", [(2019, "3. Quy mô lớn", "On-call hai tuyến: primary + shadow (trả £500/tuần) và specialist theo mảng (£300/tuần); alert có chủ gọi thẳng specialist; công cụ Response.", "monzo-2019-tien-hoa-on-call")],
  " Trước bước chuyển 2022, năm 2019 họ đã thêm tuyến specialist theo mảng sau tuyến primary/shadow và bắt đầu gọi thẳng team sở hữu khi alert có chủ rõ [[monzo-2019-tien-hoa-on-call]]."),
 ("soundcloud", [(2019, "3. Quy mô lớn", "Alert theo SLO: multiwindow multi-burn-rate trên tỉ lệ 5xx ở HAProxy; page/ticket; định tuyến sinh từ registry sở hữu.", "soundcloud-2019-alert-theo-slo")],
  " Năm 2019 họ chuyển alert sang SLO: page theo tốc độ đốt error budget đo ở tầng HAProxy, định tuyến tới team sở hữu bằng cấu hình sinh tự động [[soundcloud-2019-alert-theo-slo]]."),
 ("mercari", [(2022, "3. Quy mô lớn", "Giám sát pipeline log bảo mật (SOAR): Error Reporting, alert vắng event, tỉ lệ lỗi, backlog Pub/Sub; module Terraform.", "mercari-2022-giam-sat-he-giam-sat")],
  " Cùng năm 2022, team Security giám sát chính pipeline log của mình bằng alert vắng event và module Terraform trong template service [[mercari-2022-giam-sat-he-giam-sat]]."),
 ("doximity", [(2026, "3. Quy mô lớn", "CDC (Debezium → Kafka → Snowflake) bên cạnh snapshot batch: khởi tạo từ snapshot, view base + delta, delete tổng hợp cho cascade; 95% sự kiện dưới 8 phút.", "doximity-2026-batch-sang-near-real-time")],
  " Năm 2026 họ thêm CDC để dữ liệu warehouse tươi trong vài phút mà vẫn giữ snapshot batch làm mốc khởi tạo, phục hồi và đối chiếu [[doximity-2026-batch-sang-near-real-time]]."),
 ("netflix", [(2022, "3. Quy mô lớn", "Data Mesh: từ CDC cho Studio thành nền tảng di chuyển/xử lý dữ liệu chung (connector, Flink processor, Kafka, schema Avro bắt buộc).", "netflix-2022-data-mesh-platform")],
  " Năm 2022 nền tảng Data Mesh mở rộng từ CDC thành đường mặc định để di chuyển và xử lý dữ liệu giữa các hệ [[netflix-2022-data-mesh-platform]]."),
 ("spotify", [(2019, "3. Quy mô lớn", "20.000 pipeline batch/ngày trên Luigi/Flo (thư viện) → dịch vụ điều phối Flyte với SDK mỏng (quyết định 2019, bài 2022).", "spotify-2022-doi-data-orchestration")],
  " Trước đó, từ 2019, nền tảng dữ liệu chuyển điều phối 20.000 pipeline mỗi ngày từ thư viện Luigi/Flo sang dịch vụ Flyte để nâng cấp tập trung và nhìn được workflow [[spotify-2022-doi-data-orchestration]]."),
 ("salesforce", [(2026, "3. Quy mô lớn", "Data 360: khoảng 8 triệu lần chạy Spark/ngày; telemetry qua gateway DPC, right-size theo bằng chứng (executor 0 task); chi phí compute tuần −31%.", "salesforce-2026-toi-uu-spark-8-trieu-job")],
  " Cũng năm 2026, mảng Data 360 giảm 31% chi phí compute của Spark bằng cách thu telemetry ở gateway nộp job và chỉnh tài nguyên theo bằng chứng [[salesforce-2026-toi-uu-spark-8-trieu-job]]."),
 ("slack", [(2024, "3. Quy mô lớn", "Chef cho hàng chục nghìn EC2: một stack → nhiều stack, Chef Librarian phiên bản hoá cookbook, promote có công tắc chặn.", "slack-2024-chef-infrastructure"),
            (2025, "3. Quy mô lớn", "Tách prod thành 6 môi trường theo AZ: canary prod-1 mỗi giờ, release train prod-2..6; Chef chạy theo tín hiệu.", "slack-2025-chef-an-toan"),
            (2026, "4. Điều chỉnh", "Shipyard: EC2 bất biến (AMI phân lớp, bake/provision, Gondola, Reaper thay máy quá tuổi hoặc bị SSH vào).", "slack-2026-shipyard-ec2")],
  " Ở tầng EC2, chuỗi ba bài kể đường đi từ một stack Chef cập nhật mọi nơi cùng lúc, qua shard và phiên bản hoá cookbook [[slack-2024-chef-infrastructure]], tách prod theo AZ với canary và release train [[slack-2025-chef-an-toan]], tới nền tảng EC2 bất biến Shipyard [[slack-2026-shipyard-ec2]]."),
 ("dropbox", [(2022, "3. Quy mô lớn", "Phần cứng tự thiết kế thế hệ 6: bốn loại máy (storage hơn 2 PB/máy, database, compute 1U, edge) thay vì máy riêng cho 100+ service.", "dropbox-2022-phan-cung-the-he-6")],
  " Năm 2022 họ ra thế hệ phần cứng tự thiết kế thứ 6, giữ chỉ bốn loại máy đa dụng thay vì cấu hình riêng cho từng service [[dropbox-2022-phan-cung-the-he-6]]."),
 ("triggerdev", [(2026, "3. Quy mô lớn", "Broker warm start Node.js → Bun: bỏ SQLite trong RAM, dọn hot path, binary biên dịch; 5 lần throughput; leak do Promise<Response> không settle.", "triggerdev-2026-node-sang-bun")],
  " Cũng năm 2026, broker warm start chuyển từ Node.js sang Bun sau bốn vòng profile, gấp 5 lần throughput, kèm một memory leak chỉ có ở mô hình HTTP của Bun [[triggerdev-2026-node-sang-bun]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 24 (2026-10-18)
for k, add, story in [
 ("ebay", [(2019, "3. Quy mô lớn", "CAL Ingress gom khoảng 2,5 PB log/ngày qua 1 triệu kết nối: tách đọc/xử lý (Netty), off-heap, nén theo lô, ghi lười qua ring buffer.", "ebay-2019-cal-logging-tap-trung"),
           (2020, "3. Quy mô lớn", "Prefetch trang item từ kết quả tìm kiếm vào memcached (fail-open, TTL vài phút): phủ 70% traffic, nhanh hơn khoảng 400 ms.", "ebay-2020-prefetch-cache-item")],
  " Ở tầng vận hành và tốc độ, CAL gom khoảng 2,5 PB log mỗi ngày với yêu cầu đọc kịp để client không bỏ dữ liệu [[ebay-2019-cal-logging-tap-trung]], và trang item được prefetch vào cache ngay khi user còn ở trang tìm kiếm [[ebay-2020-prefetch-cache-item]]."),
 ("flyio", [(2020, "2. Tăng trưởng", "Log: 7 server Graylog tập trung → Vector trên mọi server gửi thẳng Elasticsearch, schema ECS.", "flyio-2020-logging")],
  " Cùng năm 2020, pipeline log bỏ cluster Graylog tập trung, xử lý log ngay trên từng server bằng Vector [[flyio-2020-logging]]."),
 ("gitlab", [(2020, "4. Điều chỉnh", "Khung 5 giai đoạn tối ưu chi phí GCP: billing export, label theo service, lifecycle backup (−900 TB), runner tải thẳng từ GCS.", "gitlab-2020-toi-uu-chi-phi-ha-tang")],
  " Năm 2020 họ công bố khung 5 giai đoạn kiểm soát chi phí cloud, từ gán chi phí theo service tới cảnh báo chi tiêu bất thường [[gitlab-2020-toi-uu-chi-phi-ha-tang]]."),
 ("goldman-sachs", [(2020, "4. Điều chỉnh", "SecDb (hơn 10.000 DB trong RAM): TSDB + email → Prometheus/Alertmanager qua probe ngoài, metric server trong DB, Prometheus khu vực (khoảng 2020–2023).", "goldmansachs-2023-secdb-observability")],
  " Ở nền tảng giao dịch 30 năm tuổi SecDb, họ chuyển giám sát từ TSDB và email batch sang Prometheus theo từng bước, bắt đầu bằng probe không đụng vào DB [[goldmansachs-2023-secdb-observability]]."),
 ("grab", [(2018, "3. Quy mô lớn", "Logging ELK tự vận hành: 25 TB/ngày, hơn 400 node; field data cache, segment memory, analyzer; ghim index theo zone vì phí giữa AZ khoảng 30%.", "grab-2019-logging-stack")],
  " Trước đó (bài 2019), họ dựng cluster ELK cho log cỡ PB và phát hiện phí traffic giữa AZ chiếm khoảng 30% chi phí cluster [[grab-2019-logging-stack]]."),
 ("zillow", [(2018, "2. Tăng trưởng", "Index Elasticsearch lệch DB: event logging có ngữ cảnh + job đối chiếu tìm ra job chạy trước commit và đọc replica trễ.", "zillow-2018-event-logging-race-condition")],
  " Năm 2018, sau khi chuyển dữ liệu căn hộ từ MongoDB sang SQL, index tìm kiếm lệch với DB vì job phát trước commit; họ tìm ra bằng event logging có ngữ cảnh [[zillow-2018-event-logging-race-condition]]."),
 ("shopify", [(2020, "3. Quy mô lớn", "Incident khi deploy refactor: cache Marshal chứa tên class; chuyển cache monolith sang MessagePack có tiền tố phiên bản (khoảng 6 tháng song song).", "shopify-2022-cache-khong-marshal-phan-1"),
              (2021, "3. Quy mô lớn", "Migrate cache: ghi MessagePack, fallback Marshal kèm log, 95% ngay, long tail bằng type packable, rồi bỏ Marshal.", "shopify-2022-cache-khong-marshal-phan-2")],
  " Một refactor đúng đắn từng gây incident vì cache Marshal của monolith chứa tên class; họ chuyển cache sang MessagePack để dữ liệu không hiểu được chỉ thành cache miss [[shopify-2022-cache-khong-marshal-phan-1]] [[shopify-2022-cache-khong-marshal-phan-2]]."),
 ("spotify", [(2021, "3. Quy mô lớn", "Fleet Management: fleet-first, hơn 80% component được quản lý; Log4j tới 80% backend trong 9 giờ; framework mới tới 70% service dưới 7 ngày.", "spotify-2023-fleet-management-phan-1"),
              (2021, "3. Quy mô lớn", "Hạ tầng khai báo trên Kubernetes CRD (hơn 3.000 project GCP, khoảng 20 operator) thay cấu hình theo máy sau lift and shift.", "spotify-2023-fleet-management-phan-2"),
              (2022, "3. Quy mô lớn", "Fleetshift + automerger + Fleetsweep + BOM: hơn 270.000 PR năm 2022, 77% tự merge; rollout theo cohort.", "spotify-2023-fleet-management-phan-3")],
  " Từ 2021, Fleet Management biến thay đổi xuyên suốt thành việc của cả fleet: hạ tầng khai báo trên Kubernetes, BOM và Fleetshift gửi PR tự merge tới hàng nghìn repo [[spotify-2023-fleet-management-phan-1]] [[spotify-2023-fleet-management-phan-2]] [[spotify-2023-fleet-management-phan-3]]."),
 ("stripe", [(2025, "3. Quy mô lớn", "Analytics Billing: batch trễ 24 giờ → Flink state tăng dần + Pinot engine đa tầng; dưới 15 phút, query dưới 300 ms.", "stripe-2025-realtime-analytics-billing")],
  " Năm 2025, analytics của Stripe Billing chuyển từ batch tính lại toàn lịch sử sang stream có state, kèm quy trình đổi định nghĩa metric mà vẫn nhất quán [[stripe-2025-realtime-analytics-billing]]."),
 ("uber", [(2026, "4. Điều chỉnh", "Giám sát internal network: hệ thương mại → Telegraf + Prometheus/Thanos, cấu hình sinh từ inventory, tầng nhập alert gom trùng.", "uber-2026-monitoring-sang-observability")],
  " Cùng năm, internal network công ty chuyển sang stack giám sát open source với cấu hình sinh từ inventory [[uber-2026-monitoring-sang-observability]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 25 (2026-10-19)
C["duckdb"] = (C["duckdb"][0],
  "DuckDB Labs có ba nguồn trong wiki, đều năm 2026 và đều là nhà cung cấp viết về format lakehouse. Lập luận chung: metadata của lake nên nằm trong một database (catalog) thay vì rải thành file trên object storage. Data inlining ghi thay đổi nhỏ (dưới 10 dòng) thẳng vào catalog rồi flush thành một file khi checkpoint; theo benchmark của họ, streaming vào lake nhanh hơn Iceberg hai bậc [[duckdb-2026-ducklake-data-inlining]]. DuckLake 1.0 (4/2026), một năm sau manifesto, cam kết tương thích ngược; 68 trên 108 PR để lên 1.0 là sửa tính đúng dưới ghi đồng thời và các đường dọn dẹp [[duckdb-2026-ducklake-1-0]]. Một bài giải phẫu bảng Iceberg cho thấy phía bên kia: mọi file bất biến, catalog chỉ giữ con trỏ, mỗi commit thêm manifest nên ghi nhỏ nhiều làm chậm đọc [[duckdb-2026-ben-trong-bang-iceberg]].",
  C["duckdb"][2] + [(2026, "3. Quy mô lớn", "DuckLake 1.0: spec ổn định, inlining mặc định cho cả delete/update, sorted tables, bucket partitioning; 68/108 PR là sửa tính đúng.", "duckdb-2026-ducklake-1-0"),
                    (2026, "3. Quy mô lớn", "Giải phẫu bảng Iceberg: catalog giữ con trỏ, metadata → manifest list → manifest → Parquet và file xoá; commit là dời con trỏ có điều kiện.", "duckdb-2026-ben-trong-bang-iceberg")])
for k, add, story in [
 ("clickhouse", [(2022, "2. Tăng trưởng", "DWH nội bộ: batch theo giờ qua S3, không CDC, ReplacingMergeTree + insert_quorum=3, một DAG chính; khoảng 40.000 query/ngày, 13 TB nén (2023).", "clickhouse-2023-internal-data-warehouse"),
                 (2024, "2. Tăng trưởng", "DWH một năm sau: 19 nguồn, 470 TB nén; dbt, tách DAG lớn thành 9 tiến trình; thêm dữ liệu gần thời gian thực; định tách compute theo workload.", "clickhouse-2024-data-warehouse-mot-nam-sau"),
                 (2025, "3. Quy mô lớn", "kubenetmon: đo lưu lượng từng kết nối bằng conntrack, gắn nhãn Kubernetes ở server stateless, SummingMergeTree; tìm ra egress và cross-AZ đắt.", "clickhouse-2025-kubenetmon"),
                 (2026, "3. Quy mô lớn", "ClickStack: benchmark cố định rồi đổi primary key (bucket 5 phút), text index thay bloom filter, index cho Map, rollup autocomplete; query nhanh hơn 5 lần.", "clickhouse-2026-clickstack-nhanh-5-lan")],
  " Về hệ nội bộ, DWH của chính ClickHouse bắt đầu năm 2022 bằng batch theo giờ, ghi idempotent và insert đủ quorum [[clickhouse-2023-internal-data-warehouse]]; một năm sau nó lên 470 TB nén, thêm dbt, tách DAG khổng lồ và dữ liệu gần thời gian thực [[clickhouse-2024-data-warehouse-mot-nam-sau]]. Năm 2025 họ tự viết kubenetmon để đo chi phí network theo workload vì không công cụ nào có cả số byte lẫn ngữ cảnh [[clickhouse-2025-kubenetmon]]. Năm 2026, schema log/trace thừa hưởng từ OpenTelemetry của ClickStack được làm lại theo benchmark lặp lại được [[clickhouse-2026-clickstack-nhanh-5-lan]]."),
 ("deno", [(2024, "3. Quy mô lớn", "Deno Deploy: control plane/data plane, deployment bất biến vendor dependency, nhân bản lên bucket toàn cầu, Postgres ngoài request path, isolate V8 trong runner.", "deno-2024-nen-tang-multi-tenant")],
  " Năm 2024 Deno mô tả kiến trúc Deno Deploy: deployment là artifact bất biến được nhân bản sẵn, Postgres quản trị nằm ngoài request path, và mỗi tenant chạy trong isolate V8 với nhiều lớp cách ly [[deno-2024-nen-tang-multi-tenant]]."),
 ("discord", [(2025, "3. Quy mô lớn", "Osprey (open source 2026): rule engine khoảng 400 triệu action/ngày, gRPC sync + queue bất đồng bộ, Coordinator ưu tiên sync, luật phân phối qua etcd.", "discord-2026-osprey-rule-engine")],
  " Ngoài tầng tin nhắn, rule engine safety Osprey xử lý khoảng 400 triệu action mỗi ngày (12/2025), nhận cả synchronous request lẫn event bất đồng bộ và được tách khỏi phụ thuộc nội bộ để open source năm 2026 [[discord-2026-osprey-rule-engine]]."),
 ("etcd", [(2023, "4. Điều chỉnh", "Hướng dẫn debug DB quá lớn: quota 2–8 GB, compaction + defrag offline từng member (defrag online 3.5 có thể mất nhất quán), tách Kubernetes event ra cluster riêng.", "etcd-2023-debug-db-qua-lon")],
  " Năm 2023, maintainer etcd hướng dẫn xử lý DB vượt quota: compaction rồi defrag offline từng member vì bản online của 3.5 có thể mất nhất quán khi crash, và tách Kubernetes event ra cluster etcd riêng [[etcd-2023-debug-db-qua-lon]]."),
 ("netflix", [(2014, "3. Quy mô lớn", "Presto trên DW 10 PB ở S3: khoảng 250 worker, 2.500 query/ngày làm việc, cluster cách ly đọc chung S3; Hive/Pig vẫn cho production; đóng góp S3 và Parquet ngược lên upstream.", "netflix-2014-presto-tren-aws")],
  " Ở mảng dữ liệu, ngay từ 2014 data warehouse đã nằm trên S3 tách khỏi compute, nên thêm Presto cho truy vấn tương tác chỉ là dựng thêm một cluster đọc chung dữ liệu [[netflix-2014-presto-tren-aws]]."),
 ("slack", [(2024, "4. Điều chỉnh", "Migrate hơn 60 cluster EMR từ Spark 2/Hive 2 sang Spark 3/EMR 6 trong một năm: catalog chung, cờ định tuyến, so khớp dữ liệu chính xác; task nhanh hơn 30–60%.", "slack-2024-nang-cap-spark-3-emr-6")],
  " Ở data platform, một dự án một năm (bài 2024) chuyển hơn 60 cluster EMR sang Spark 3 bằng cách chạy hai thế hệ song song trên cùng Hive Metastore và so khớp chính xác dữ liệu billing [[slack-2024-nang-cap-spark-3-emr-6]]."),
 ("stripe", [(2026, "3. Quy mô lớn", "Selective Test Execution: ghi file mỗi test đã mở (LD_PRELOAD), index roaring bitmap; chạy trung bình 5% bộ test của monorepo Ruby 50 triệu dòng.", "stripe-2026-selective-test-execution"),
             (2026, "3. Quy mô lớn", "Stripe Fee Credits: financial account chỉ là logic trên nền tảng Money Movement sẵn có, OMT ba pha, chặn rò sang tiền thật ở nền tảng.", "stripe-2026-stripe-credits")],
  " Năm 2026, CI của monorepo Ruby 50 triệu dòng chỉ chạy test từng mở file bị đổi, khoảng 5% bộ test mỗi build [[stripe-2026-selective-test-execution]], và credit trả phí được dựng như một biến thể tài khoản chỉ là logic trên nền tảng dịch chuyển tiền có sẵn [[stripe-2026-stripe-credits]]."),
 ("uber", [(2021, "3. Quy mô lớn", "CI monorepo Go: chặn big change giờ cao điểm → shard theo root target → Buildkite + snapshot Git, container sống lâu → remote cache Buildfarm; land thay đổi toàn repo dưới 15 phút.", "uber-2022-giam-nua-ci-go-monorepo")],
  " Trước đó, năm 2021, CI của monorepo Go bị một thay đổi lớn chặn cả merge queue hàng giờ; họ chuyển từ chặn theo giờ sang shard theo cây phụ thuộc và remote cache, để thay đổi ảnh hưởng toàn repo land dưới 15 phút [[uber-2022-giam-nua-ci-go-monorepo]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 26 (2026-10-19)
C.update({
"rust": ("Rust", """Nguồn duy nhất của dự án Rust trong wiki (2020): để giữ master luôn xanh, Rust test và merge từng PR một qua bors, nên với 57 builder chạy mỗi lượt 3–4 giờ, PR thường chờ nhiều ngày; chuyển CI sang GitHub Actions với VM 8 core được tài trợ là để rút ngắn mỗi lượt [[rust-2020-ci-sang-github-actions]].""", [
 (2020, "2. Tăng trưởng", "CI sang GitHub Actions (VM 8 core thay 2 core); merge từng PR một qua bors, 57 builder, mỗi lượt 3–4 giờ trên hệ cũ.", "rust-2020-ci-sang-github-actions")]),
"lyft": ("Lyft", """Nguồn duy nhất của Lyft trong wiki (2019): Amundsen, công cụ tìm dữ liệu dựa trên metadata, xếp hạng bảng theo số lần được query và lấy "ai hay dùng" từ audit log; metadata cơ bản công khai cho mọi người, metadata giàu chỉ cho người có quyền [[lyft-2019-amundsen]].""", [
 (2019, "2. Tăng trưởng", "Amundsen: tìm dữ liệu kiểu search engine, xếp hạng theo lượt query, metadata hành vi từ audit log; thời gian tìm còn khoảng 5%.", "lyft-2019-amundsen")]),
})
for k, add, story in [
 ("airbnb", [(2017, "2. Tăng trưởng", "Alert as code với Interferon: Ruby DSL, sinh alert theo inventory host + metadata sở hữu, review, dry-run, sync Datadog mỗi giờ (dùng từ cuối 2014).", "airbnb-2017-alerting-framework"),
             (2026, "4. Điều chỉnh", "Rời nhà cung cấp observability sang Prometheus tự vận hành: 1.000 service, 300 triệu timeseries, hơn 300.000 alert; dịch ý định query, thay khung alert.", "airbnb-2026-tu-vendor-den-tu-van-hanh-observability")],
  " Về observability, năm 2017 khi chưa có đội vận hành, alert được viết như code và sinh theo inventory để định tuyến tới chủ của từng role [[airbnb-2017-alerting-framework]]; khoảng 2021–2026 họ rời nhà cung cấp tính tiền theo lượng nạp, dựng lại cả hệ metric trên Prometheus, và rút ra bài học là phải sở hữu lớp tương tác [[airbnb-2026-tu-vendor-den-tu-van-hanh-observability]]."),
 ("grab", [(2022, "2. Tăng trưởng", "GitLab CI của repo pipeline ML: file 1.800 dòng sinh sẵn → dynamic child pipeline sinh từ git diff, giữ 50 dòng.", "grab-2022-giam-ci-yaml")],
  " Năm 2022, đội nền tảng ML thay cấu hình CI sinh sẵn 1.800 dòng bằng child pipeline sinh lúc chạy từ diff [[grab-2022-giam-ci-yaml]]."),
 ("grammarly", [(2021, "2. Tăng trưởng", "Build iOS/macOS từ dàn máy Apple ở văn phòng lên EC2 Mac: Ansible + Packer cho AMI, runner GitLab tự đăng ký; khởi động 5–7 phút, không Auto Scaling.", "grammarly-2021-macos-build-len-aws")],
  " Cùng năm 2021, chỗ cuối cùng còn ở on-premise là build iOS/macOS cũng chuyển lên EC2 Mac [[grammarly-2021-macos-build-len-aws]]."),
 ("netflix", [(2018, "3. Quy mô lớn", "Công cụ observability: lọc log trên luồng bằng Mantis, trace gom theo playback session + analyzer, kho theo cách đọc (Elasticsearch → Cassandra khi ghi tăng, Hive cho dữ liệu cũ).", "netflix-2018-bai-hoc-cong-cu-observability")],
  " Năm 2018, công cụ observability của Netflix bỏ việc lưu hết log, chuyển sang lọc trên luồng, và gom trace theo phiên phát thay vì theo request [[netflix-2018-bai-hoc-cong-cu-observability]]."),
 ("notion", [(2024, "3. Quy mô lớn", "Data catalog: DataHub ít dùng → schema event bằng kiểu TypeScript sinh JSON Schema, mô tả bảng sinh bằng LLM theo lineage có người duyệt.", "notion-2024-lich-su-data-catalog"),
             (2025, "3. Quy mô lớn", "Ratchet cho ESLint: baseline vi phạm theo file trong TSV, CI cấm thêm, pre-commit tự hạ hạn mức; codemod dần.", "notion-2025-ratcheting-eslint")],
  " Về dữ liệu và code, năm 2024 catalog được chữa ở nguồn bằng schema event viết trong TypeScript [[notion-2024-lich-su-data-catalog]], và năm 2025 Notion mô tả cơ chế ratchet để siết chuẩn code dần mà không cần đợt migrate lớn [[notion-2025-ratcheting-eslint]]."),
 ("pinterest", [(2020, "3. Quy mô lớn", "CI monorepo Java Optimus: build-collector chọn target bằng Bazel rdeps, release rule riêng, chạy song song; P50 52 → 19 phút (bài 2021).", "pinterest-2021-ci-nhanh-hon-50")],
  " Năm 2020, CI của monorepo Java dùng đồ thị Bazel để chỉ chạy target bị ảnh hưởng, P50 nhanh gấp 2,7 lần [[pinterest-2021-ci-nhanh-hon-50]]."),
 ("railway", [(2025, "3. Quy mô lớn", "Nixpacks → Railpack: BuildKit LLB, khoá phụ thuộc, cache theo hash biến đã dùng; image nhỏ hơn 38–77%.", "railway-2025-railpack-bo-nix")],
  " Năm 2025, builder cho khách được viết lại từ Nixpacks sang Railpack trên BuildKit vì phiên bản gắn commit nixpkgs và cache bị deployment ID phá [[railway-2025-railpack-bo-nix]]."),
 ("stack-overflow", [(2021, "2. Tăng trưởng", "Bài quan điểm: CI/CD thật là mỗi merge tự deploy trong khoảng 15 phút; đo lead time tới production.", "stackoverflow-2021-ci-cd")],
  " Blog của Stack Overflow năm 2021 có một bài quan điểm về continuous deployment, không mô tả hệ thống của họ [[stackoverflow-2021-ci-cd]]."),
 ("warpstream", [(2024, "2. Tăng trưởng", "Billing theo usage với Orb: event time series có idempotency key, heartbeat cluster, Proxy gom byte vào/ra hai tầng trong bộ nhớ theo tenant.", "warpstream-2024-billing-theo-usage")],
  " Năm 2024 họ mô tả phần đo usage cho billing: gửi lại thoải mái nhờ idempotency key và gom số đo trong bộ nhớ ở Proxy [[warpstream-2024-billing-theo-usage]]."),
 ("wix", [(2020, "2. Tăng trưởng", "Cổng CI Lifecycle: từ TeamCity + FTP tay (khoảng 2011) lên khoảng 1.000 developer; SNAPSHOT → RC → GA, microservice nghe event qua Kafka.", "wix-2020-sap-xep-ci-cd")],
  " Về CI/CD, cổng Lifecycle nối build, artifact, production và monitoring cho khoảng 1.000 developer (2020) [[wix-2020-sap-xep-ci-cd]]."),
 ("yahoo", [(2017, "3. Quy mô lớn", "Screwdriver (open source): 25.000 build/ngày, pipeline trong repo, ephemeral environment cho PR, rollback bằng chạy lại trạng thái lưu; từ lớp trên Jenkins sang tự viết.", "yahoo-2017-screwdriver")],
  " Năm 2017 Yahoo open source Screwdriver, hệ CD dùng chung toàn công ty đã lớn lên từ một lớp trên Jenkins [[yahoo-2017-screwdriver]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 27 (2026-10-19)
C.update({
"asos": ("ASOS", """ASOS có một series hai phần trong wiki (2021) về việc chuyển micro-frontend NodeJS từ Azure Cloud Services sang AKS trong 2019–2020. Test tải đỉnh lần lượt lộ ra giới hạn của nền tảng mới mà ứng dụng không hề đổi: cạn cổng SNAT vì mặc định chỉ 1.024 cổng mỗi node, VM thế hệ mới có vCPU là hyper-thread nên chỉ còn khoảng một phần ba sức tính, và kích thước pod phải theo core thật [[asos-2021-aks-hieu-nang-phan-1]]; rồi timeout 5 giây do race conntrack khi tra DNS song song, `ndots: 5` nhân số lần tra, thread pool libuv bị đầy, và keep-alive giảm latency một nửa. Kết quả AKS nhanh hơn nền cũ khoảng 30% [[asos-2021-aks-hieu-nang-phan-2]].""", [
 (2019, "3. Quy mô lớn", "Cloud Services → AKS: cạn cổng SNAT (1.024/node), D4_v3 hyper-threading chỉ khoảng 33% sức tính, pod 2 vCPU (bài 2021).", "asos-2021-aks-hieu-nang-phan-1"),
 (2020, "3. Quy mô lớn", "DNS/conntrack race (timeout 5 giây), ndots 5 → 2 (+20%), libuv 8 thread, keep-alive (latency −50%); AKS nhanh hơn nền cũ khoảng 30% (bài 2021).", "asos-2021-aks-hieu-nang-phan-2")]),
"onehouse": ("Onehouse", """Nguồn duy nhất của Onehouse trong wiki là bản tóm tắt (2024) talk năm 2023 của Uber về hạ tầng dữ liệu, nên mọi nhận định là theo Uber qua lời kể của Onehouse: kiến trúc Lambda phục vụ bốn loại nhu cầu từ streaming dưới một phút tới batch, Hudi cho xử lý tăng dần, Presto làm lớp truy vấn chung, cluster dự phòng ở region phụ chạy job ưu tiên cao khi mất region [[onehouse-2024-ha-tang-du-lieu-uber]].""", [
 (2023, "3. Quy mô lớn", "Uber (talk 2023): Lambda architecture Kafka/Flink/Pinot + Spark/Hudi/HDFS, Presto trên Pinot, Hive Sync sang region phụ, Alluxio cache, hybrid lên GCS.", "onehouse-2024-ha-tang-du-lieu-uber")]),
"dagger": ("Dagger", """Nguồn duy nhất của Dagger (công cụ CI) trong wiki (2024): runner CI cho chính repo của họ được sinh theo từng phiên bản engine bằng Argo CD, node do Karpenter bật theo queue, mỗi node một engine dùng chung cache cho nhiều runner; người dùng tự chọn phiên bản thay vì in-place upgrade, chi phí EC2 giảm 80% theo Dagger [[dagger-2024-engine-eks-karpenter]].""", [
 (2024, "2. Tăng trưởng", "Runner + engine + node pool sinh theo release bằng Argo CD ApplicationSet; Karpenter, NVMe; chọn phiên bản qua runs-on; EC2 −80%.", "dagger-2024-engine-eks-karpenter")]),
})
for k, add, story in [
 ("bytedance", [(2022, "3. Quy mô lớn", "Một năm open source Kitex: Kite (2016) → Kitex (2019, hơn 10.000 service cuối 2020); Core/Tool/extension nội bộ, open source 7/2021 với cùng codebase.", "bytedance-2022-kitex-thong-nhat-open-source")],
  " Bài tổng kết một năm open source Kitex (2022) kể lại vì sao framework RPC đầu tiên phải thay sau ba năm và cách tách lõi khỏi phần gắn với hạ tầng nội bộ để open source mà vẫn dùng một codebase [[bytedance-2022-kitex-thong-nhat-open-source]]."),
 ("clickhouse", [(2024, "3. Quy mô lớn", "Observability dựa trên SQL một năm sau: kiểu JSON viết lại thay Map cho thuộc tính OTel, materialized view, TimeSeries engine thử nghiệm cho Prometheus.", "clickhouse-2024-tien-hoa-observability-sql")],
  " Năm 2024, bài cập nhật về observability dựa trên SQL nêu chỗ yếu của kiểu Map cho thuộc tính động và các bài học triển khai cho khách [[clickhouse-2024-tien-hoa-observability-sql]]."),
 ("github", [(2024, "3. Quy mô lớn", "Data residency (EU): mở rộng Enterprise Cloud trên Azure, thêm target vào pipeline deploy then merge, pipeline sinh tự động cho hơn 100 service.", "github-2024-data-residency")],
  " Năm 2024, data residency được làm như một target deploy thêm của cùng code, chỉ merge khi mọi target thành công [[github-2024-data-residency]]."),
 ("gojek", [(2020, "2. Tăng trưởng", "Giám sát Airflow (hơn 1.000 pipeline): statsd → Telegraf → InfluxDB, schedule delay, deadman alert bằng Kapacitor.", "gojek-2020-giam-sat-airflow")],
  " Cùng năm, đội Data Engineering mô tả cách giám sát hơn một nghìn pipeline Airflow bằng heartbeat và latency lập lịch [[gojek-2020-giam-sat-airflow]]."),
 ("loveholidays", [(2021, "2. Tăng trưởng", "Log Fastly hơn 30 GB/ngày: BigQuery cho dài hạn, Fluent Bit → Loki cho thời gian thực, dưới 1 USD/ngày.", "loveholidays-2021-log-fastly-loki")],
  " Cũng năm 2021, log CDN được đưa vào Loki cho chẩn đoán thời gian thực thay vì ELK dùng chung, còn BigQuery giữ cho phân tích dài hạn [[loveholidays-2021-log-fastly-loki]]."),
 ("memgraph", [(2026, "2. Tăng trưởng", "Telemetry sản phẩm: Lambda → S3 thô → Glue gom Parquet theo ngày → ClickHouse cột JSON → Grafana.", "memgraph-2026-telemetry-stack")],
  " Cùng năm, telemetry sản phẩm được dựng quanh S3 làm source of truth, gom thành Parquet hằng đêm và query trong ClickHouse bằng cột JSON [[memgraph-2026-telemetry-stack]]."),
 ("snowflake", [(2026, "3. Quy mô lớn", "Optima Planning học xuyên truy vấn: hash plan fragment/operator, mượn số dòng thật từ truy vấn khác; 19 join từ gần 2 giờ xuống 30 giây.", "snowflake-2026-optima-planning")],
  " Một bài khác cùng năm mô tả optimizer mượn feedback thực thi giữa các truy vấn có chung mảnh plan [[snowflake-2026-optima-planning]]."),
 ("twitter", [(2023, "3. Quy mô lớn", "Blobstore: bốn trạng thái vòng đời máy, provisioner mỗi 24 giờ, tự gửi máy hỏng sang Site Ops có rate limiting, metric cho mọi công cụ.", "twitter-2023-blobstore-vong-doi-phan-cung")],
  " Cũng năm 2023, vòng đời phần cứng của Blobstore được mô hình hoá thành trạng thái có automation và metric [[twitter-2023-blobstore-vong-doi-phan-cung]]."),
 ("wix", [(2019, "3. Quy mô lớn", "Hiệu năng site: SSR, cache HTML ở hơn 15 region (Varnish + Kafka), tách dữ liệu khách ra endpoint riêng, ETag, CDN, Brotli; CWV tốt tăng 10 lần (bài 2021).", "wix-2021-hieu-nang-website-ha-tang"),
          (2021, "3. Quy mô lớn", "Velo trên Kore (Kubernetes): pool warm pod gắn tạm theo site, site lớn thêm từng pod một.", "wix-2021-velo-nhieu-container")],
  " Năm 2021, Wix kể cách đưa hàng triệu site lên cache nhiều tầng bằng việc tách dữ liệu riêng của khách khỏi HTML [[wix-2021-hieu-nang-website-ha-tang]], và cách chạy code backend của người dùng trên pool warm pod [[wix-2021-velo-nhieu-container]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 28 (2026-10-19)
for k, add, story in [
 ("doximity", [(2025, "2. Tăng trưởng", "Deploy DAG Airflow (hơn 900 DAG): bỏ build vào image + restart, xuất bản lên S3 + manifest, sync mỗi phút; deploy từ 20–30 phút còn khoảng 1 phút.", "doximity-2025-deploy-data-pipeline")],
  " Năm 2025, deploy pipeline dữ liệu được tách khỏi image Airflow bằng manifest trên S3 và một service sync mỗi phút [[doximity-2025-deploy-data-pipeline]]."),
 ("flyio", [(2023, "3. Quy mô lớn", "Fly Kubernetes: K3s (kine/SQLite) + Virtual Kubelet trên một Fly Machine, mỗi Pod là một Machine; K8s làm lớp reconcile trên Machines API có thể thất bại.", "flyio-2023-fly-kubernetes")],
  " Cuối 2023, Fly Kubernetes đặt K8s lên trên Machines API như một plugin cho ai cần vòng reconcile [[flyio-2023-fly-kubernetes]]."),
 ("instagram", [(2019, "3. Quy mô lớn", "Python at scale: monolith khởi động hơn 20 giây, import có side effect, trạng thái toàn cục; strict modules (opt-in, kiểm thuần, bất biến, __slots__).", "instagram-2019-python-strict-modules")],
  " Năm 2019, monolith Python vài triệu dòng gặp giới hạn của tính động (khởi động hơn 20 giây, side effect khi import) và Instagram thêm strict modules thay vì viết lại [[instagram-2019-python-strict-modules]]."),
 ("mercari", [(2025, "3. Quy mô lớn", "Quy trình bắt gói tin tự phục vụ trên Kubernetes: Ephemeral Container + quyền tạm qua Carrier, tcpdump -i any sau Istio mTLS.", "mercari-2025-bat-goi-tin-kubernetes"),
             (2025, "3. Quy mô lớn", "Turborepo remote cache chạy ngay trong job GitHub Actions (action nền hoặc sidecar); task −50%, job −30% ở repo module hoá tốt (bài 2026).", "mercari-2026-turborepo-remote-cache")],
  " Cũng ở nền tảng, đội Network viết quy trình bắt gói tin cho developer tự làm [[mercari-2025-bat-goi-tin-kubernetes]], và đội Web Platform chạy remote cache Turborepo ngay trong job CI [[mercari-2026-turborepo-remote-cache]]."),
 ("planetscale", [(2026, "2. Tăng trưởng", "Giải phẫu inverted index và cái giá khi nhúng vào Postgres (WAL, MVCC, VACUUM, merge nền), đi kèm extension TIN.", "planetscale-2026-postgres-search-engine")],
  " Năm 2026 họ còn giải thích cấu trúc inverted index và những gì phải giải khi đưa full-text search vào Postgres [[planetscale-2026-postgres-search-engine]]."),
 ("soundcloud", [(2019, "2. Tăng trưởng", "Gradle remote build cache: sửa miss do BuildConfig, Kotlin incremental tắt trên CI.", "soundcloud-2019-gradle-cache-miss-phan-1"),
                 (2019, "2. Tăng trưởng", "Ép đồng nhất input bằng build fail (Instant Run, thư mục rỗng), bỏ đường dẫn tuyệt đối khỏi file sinh; build 49,55 → 36,84 giây.", "soundcloud-2019-gradle-cache-miss-phan-2")],
  " Cùng năm 2019, đội Android sửa từng nguyên nhân làm remote build cache không trúng giữa CI và máy developer [[soundcloud-2019-gradle-cache-miss-phan-1]] [[soundcloud-2019-gradle-cache-miss-phan-2]]."),
 ("stripe", [(2022, "3. Quy mô lớn", "Flow → TypeScript cho Dashboard: một PR hơn 3,7 triệu dòng, codemod + ts-expect-error, khoá monorepo ngày Chủ nhật.", "stripe-2022-migrate-typescript")],
  " Năm 2022, Dashboard chuyển từ Flow sang TypeScript bằng một PR duy nhất được chuẩn bị cả năm [[stripe-2022-migrate-typescript]]."),
 ("tigerdata", [(2026, "2. Tăng trưởng", "Sizing bảng IIoT: 20 byte dữ liệu thành 95,6 byte với một index; trần ghi đo trên bảng đã nạp; chi phí tích luỹ theo bình phương thời gian giữ.", "tigerdata-2026-sizing-bang-iiot")],
  " Một bài hướng dẫn cùng năm chỉ cách đo kích thước dòng thật và trần ghi trước khi deploy [[tigerdata-2026-sizing-bang-iiot]]."),
 ("twitter", [(2022, "3. Quy mô lớn", "Đổi edge mặc định sang edge cloud công cộng ở vài nước; đo tác động bằng phản thực (CausalImpact) vì không chia ngẫu nhiên được.", "twitter-2022-do-tac-dong-latency-mang")],
  " Năm 2022, Twitter thử chuyển edge mặc định sang cloud công cộng ở vài nước và đo tác động nghiệp vụ của latency khi không A/B được [[twitter-2022-do-tac-dong-latency-mang]]."),
 ("upstash", [(2026, "3. Quy mô lớn", "Redis Search: index theo key prefix, queue trên đĩa trước khi trả lời, Tantivy fork ghi segment lên kho KV nhân bản toàn cầu.", "upstash-2026-redis-search")],
  " Năm 2026, Redis Search được dựng trong chính DB: Tantivy ghi segment lên kho key-value được nhân bản, có queue bền để replay [[upstash-2026-redis-search]]."),
 ("yelp", [(2022, "4. Điều chỉnh", "Flow → TypeScript từng package (570 package, 1,4 triệu dòng) từ 2022 tới 2/2026; flowgen làm cầu nối, hạn EoL theo quý (bài 2026).", "yelp-2026-flow-sang-typescript"),
           (2026, "3. Quy mô lớn", "Webpack → Rspack: cấu hình adapter, bật dần theo trang, cache di chuyển được; build tích hợp −52%.", "yelp-2026-webpack-sang-rspack")],
  " Về front-end, monorepo JavaScript chuyển từ Flow sang TypeScript từng package trong hơn ba năm mà không lúc nào mất type checking [[yelp-2026-flow-sang-typescript]], và đổi bundler sang Rspack bằng cấu hình adapter [[yelp-2026-webpack-sang-rspack]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 29 (2026-10-19)
C.update({
"slalom": ("Slalom Build", """Nguồn duy nhất của Slalom Build (công ty tư vấn) trong wiki là bài đề xuất kèm proof of concept năm 2016: "Lego monolith" gom nhiều bounded context vào một repo và một đơn vị deploy, ép ranh giới bằng phụ thuộc module Gradle, cho service nói chuyện qua REST hoặc queue. Theo tác giả, cách này cho phần lớn lợi ích của microservices mà không đòi trước các điều kiện như provisioning nhanh, monitoring cho tracing, CD và autoscale, và tách một service ra sau là việc dễ [[slalom-2016-lego-monolith]].""", [
 (2016, "1. Khởi đầu", "(Bài đề xuất, POC) Lego monolith: bounded context trong một repo và một deploy, module Gradle, REST/queue giữa service, datasource riêng.", "slalom-2016-lego-monolith")]),
})
for k, add, story in [
 ("zerodha", [(2020, "3. Quy mô lớn", "Veto: reverse proxy kiểm tra lệnh trước OMS; luật bỏ DSL govaluate sang Go plugin (503 vs 907 ns/op), test đi kèm từng luật, hot reload.", "zerodha-2020-business-dsl")],
  " Cuối 2020, Zerodha kể việc đặt Veto trước OMS để từ chối lệnh sai sớm, và chuyển luật của đội rủi ro từ một DSL biểu thức sang Go nạp bằng plugin [[zerodha-2020-business-dsl]]."),
 ("capitalone", [(2017, "4. Điều chỉnh", "Rời mainframe từng phần: phần đọc giao dịch (khoảng 80% tải) sang DynamoDB + Lambda theo CQRS; dữ liệu sắp theo khoá gây hot partition, phải xáo trộn trước khi nạp.", "capitalone-2017-serverless-transactions")],
  " Sớm hơn, năm 2017, họ bắt đầu rời mainframe bằng cách chuyển phần đọc giao dịch (khoảng 80% tải) sang một kho đọc serverless trên DynamoDB theo CQRS [[capitalone-2017-serverless-transactions]]."),
 ("duckdb", [(2018, "1. Khởi đầu", "Dùng parser và grammar lấy từ PostgreSQL ngay từ commit đầu tiên (bài 2026).", "duckdb-2026-peg-parser"),
             (2026, "4. Điều chỉnh", "Parser PEG thành mặc định ở v2.0 sau các bước autocomplete (v1.2) và opt-in (v1.5); giữ nguyên AST, packrat chống backtracking hàm mũ, grammar mở rộng lúc chạy.", "duckdb-2026-peg-parser")],
  " Ở tầng SQL, parser mượn từ PostgreSQL năm 2018 được thay dần bằng parser PEG, giữ nguyên AST cho phần sau, và thành mặc định ở v2.0 năm 2026 [[duckdb-2026-peg-parser]]."),
 ("yelp", [(2023, "4. Điều chỉnh", "apollo-tooling bị khai tử → GraphQL Codegen sinh output giống hệt; fork plugin rồi đẩy lên upstream (v6); chuyển từng lô package, developer không đổi dòng nào (bài 2026).", "yelp-2026-graphql-codegen")],
  " Cũng trong monorepo đó, công cụ sinh kiểu GraphQL đã bị khai tử được thay bằng GraphQL Codegen theo cách trong suốt với developer, phần sửa công cụ được đẩy lên upstream [[yelp-2026-graphql-codegen]]."),
 ("scylladb", [(2021, "3. Quy mô lớn", "\"One Driver To Rule Them All\" (hackathon 2021): driver Rust làm lõi, driver ngôn ngữ khác là binding mỏng; C++ rồi Node.js (bài 2026).", "scylladb-2026-async-ffi-rust-csharp"),
               (2026, "3. Quy mô lớn", "C# RS Driver trên khung FFI async tự viết (Tokio ↔ .NET); nhanh gần gấp đôi fork DataStax khi đồng thời cao (theo ScyllaDB), tạm dừng để ưu tiên Node.js.", "scylladb-2026-csharp-driver-tren-rust")],
  " Ở phía client, từ 2021 đội driver gom logic vào driver Rust và bọc mỏng cho các ngôn ngữ khác; năm 2026 tới lượt C#, với một khung FFI async tự viết [[scylladb-2026-async-ffi-rust-csharp]] [[scylladb-2026-csharp-driver-tren-rust]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 30 (2026-10-19): bài ngoài sheet trả lời câu hỏi mở
C.update({
"buildkite": ("Buildkite", """Nguồn duy nhất của Buildkite (dịch vụ CI) trong wiki là bài 2023 về khoá chính: từ hai định danh (số nguyên tăng dần làm khoá chính, UUID cho bên ngoài) sang UUID có thời gian. Bản thử "v4 có timestamp" năm 2022 làm WAL của primary giảm 50%, còn đặt nhãn v7 thì làm hỏng hệ thống của vài khách vốn kiểm version; năm 2023 họ dùng UUIDv7 làm khoá chính cho mọi bảng mới vì sắp shard DB theo organization [[buildkite-2023-uuidv7]].""", [
 (2022, "2. Tăng trưởng", "UUID \"v4 có timestamp\" thay UUID ngẫu nhiên; WAL primary −50%; nhãn v7 làm hỏng hệ thống của khách (bài 2023).", "buildkite-2023-uuidv7"),
 (2023, "2. Tăng trưởng", "UUIDv7 làm khoá chính cho mọi bảng mới, chuẩn bị shard DB Pipelines theo organization.", "buildkite-2023-uuidv7")]),
"clearstreet": ("Clear Street", """Nguồn duy nhất của Clear Street (hạ tầng môi giới chứng khoán, thành lập 2018) trong wiki là bài 2020 về transactional outbox: mỗi service có API gRPC và API streaming qua Kafka; Debezium chỉ nghe các bảng hậu tố `events` chứa message Avro do service tự ghi trong cùng giao dịch, để không phơi schema DB nội bộ lên Kafka. Chạy production khoảng hai năm; phần kể vấn đề gặp phải chưa thấy đăng [[clearstreet-2020-transactional-outbox]].""", [
 (2018, "1. Khởi đầu", "Outbox (bảng hậu tố events, Avro, Schema Registry) + Debezium đọc WAL Postgres lên Kafka thay cho 2PC (bài 2020).", "clearstreet-2020-transactional-outbox")]),
})
C["whatsapp"] = (C["whatsapp"][0], """Năm 2012, một server FreeBSD + Erlang giữ 2,28 triệu kết nối TCP mà vẫn dư CPU, nhờ nâng giới hạn kernel [[whatsapp-2012-2-trieu-ket-noi]]. Bản tóm tắt của HighScalability đầu 2014 cho thêm phần câu chuyện (nguồn thứ cấp, tác giả tự nói chưa biết kiến trúc tổng thể): server bắt đầu từ ejabberd rồi viết lại phần lớn, đổi XMPP sang giao thức riêng; tin nhắn chỉ xếp hàng trên server tới khi client lấy; đi từ 200K lên 2,8 triệu kết nối mỗi máy bằng cách gỡ tranh chấp lock trong BEAM và FreeBSD, đo mỗi giây theo độ dài queue message, kiểm thử bằng traffic production. Đầu 2014: 450 triệu user, 50 tỉ tin/ngày, 32 kỹ sư [[whatsapp-2014-kien-truc-erlang]].""", C["whatsapp"][2] + [
 (2011, "2. Tăng trưởng", "(Qua HighScalability) 200K → 2,8 triệu kết nối/máy: gỡ tranh chấp lock trong BEAM, vá FreeBSD, đo mỗi giây, test bằng traffic thật (bài 2014).", "whatsapp-2014-kien-truc-erlang"),
 (2014, "3. Quy mô lớn", "(Qua HighScalability) 450 triệu user, 50 tỉ tin/ngày, 32 kỹ sư, hơn 8.000 core; ejabberd → giao thức riêng, không lưu lịch sử chat.", "whatsapp-2014-kien-truc-erlang")])
for k, add, story in [
 ("gitlab", [(2017, "2. Tăng trưởng", "Mất dữ liệu: xoá nhầm thư mục DB primary khi dựng lại replica; năm cơ chế dự phòng đều hỏng; khôi phục 18 giờ từ snapshot staging, mất khoảng 6 giờ dữ liệu.", "gitlab-2017-postmortem-mat-du-lieu-db")],
  " Trước đó, ngày 31/1/2017, GitLab.com mất khoảng 6 giờ dữ liệu DB: kỹ sư dựng lại replica bằng tay đã xoá nhầm primary, và mọi backup đều hỏng âm thầm (pg_dump sai phiên bản, email cảnh báo bị chặn, không ai sở hữu việc kiểm tra) [[gitlab-2017-postmortem-mat-du-lieu-db]]."),
 ("netflix", [(2012, "3. Quy mô lớn", "Đêm Giáng sinh: dữ liệu trạng thái ELB của AWS bị xoá nhầm, streaming trên TV ở châu Mỹ gián đoạn khoảng 7 giờ; chịu được mất AZ nhưng chưa chịu được lỗi cấp region.", "netflix-2012-su-co-dem-giang-sinh"),
              (2013, "3. Quy mô lớn", "Active-active us-east-1 + us-west-2: stateless, không gọi xuyên region, DNS hai lớp, Zuul chặn traffic nhầm region và đặt trần, Cassandra đa region, EVCache invalidate qua SQS, Chaos Kong.", "netflix-2013-active-active-multi-region")],
  " Incident ELB của AWS đêm Giáng sinh 2012 cho thấy thiết kế ba AZ không đỡ được lỗi cấp region [[netflix-2012-su-co-dem-giang-sinh]]; cuối 2013 Netflix chạy active-active giữa hai region ở Mỹ, diễn tập cả cắt network giữa region lẫn dồn toàn bộ traffic sang một region [[netflix-2013-active-active-multi-region]]."),
 ("meta", [(2018, "3. Quy mô lớn", "Predictive test selection: bắt hơn 99,9% hồi quy với khoảng 1/3 số test phụ thuộc bắc cầu; hiệu suất hạ tầng test gấp đôi.", "meta-2018-predictive-test-selection"),
           (2022, "3. Quy mô lớn", "Cache made consistent: Polaris đo bất biến từ phía client, consistency tracing; TAO từ 6 lên 10 số 9 nhất quán ở thang 5 phút.", "meta-2022-cache-made-consistent")],
  " Ở tầng công cụ, Facebook năm 2018 chọn test theo xác suất học từ lịch sử thay vì theo phụ thuộc build [[meta-2018-predictive-test-selection]]; năm 2022 Meta kể cách đo và truy vết độ nhất quán của TAO, đưa nó từ 6 lên 10 số 9 [[meta-2022-cache-made-consistent]]."),
 ("github", [(2016, "3. Quy mô lớn", "Deploy trước merge bằng \"train\" gom tới 15 PR, hay trật bánh, có lần chờ hơn 8 giờ (bài 2024).", "github-2024-merge-queue"),
             (2021, "3. Quy mô lớn", "Merge queue: gom nhóm động, tự loại PR xung đột; chuyển dần 2021–2023; 2.500 PR/tháng, thời gian chờ −33% (bài 2024).", "github-2024-merge-queue")],
  " Ở khâu ship, cách gom PR thành \"train\" từ 2016 được thay bằng merge queue trong 2021–2023, tính năng sau đó bán cho khách [[github-2024-merge-queue]]."),
 ("twitter", [(2013, "3. Quy mô lớn", "(Qua HighScalability) Home timeline fan-out lúc ghi vào Redis (3 bản, 800 phần tử); search ngược lại; tài khoản rất lớn chuyển sang trộn lúc đọc.", "twitter-2013-timeline-fan-out")],
  " Bản tóm tắt talk năm 2013 cho thấy timeline: 300K QPS đọc so với 6.000 ghi/giây nên fan-out lúc ghi vào Redis, trừ các tài khoản hàng chục triệu follower được trộn lúc đọc [[twitter-2013-timeline-fan-out]]."),
 ("linkedin", [(2014, "3. Quy mô lớn", "Jay Kreps (O'Reilly): phản biện lambda, đề xuất kappa (một hệ stream, xử lý lại bằng job thứ hai từ đầu log Kafka); LinkedIn giữ hơn 1 PB Kafka online.", "linkedin-2014-questioning-lambda")],
  " Năm 2014, Jay Kreps (khi đó ở LinkedIn) đặt tên kiến trúc kappa: thay vì giữ cả Hadoop lẫn Storm cho cùng kết quả, xử lý lại bằng cách chạy lại job stream từ đầu log Kafka [[linkedin-2014-questioning-lambda]]."),
 ("notion", [(2023, "3. Quy mô lớn", "Reshard 32 → 96 shard Postgres: dời logical schema, logical replication (3 ngày → 12 giờ), shard PgBouncer, dark read, failover có replication ngược; không downtime.", "notion-2023-great-re-shard")],
  " Hai năm sau lần shard đầu, đầu 2023 Notion reshard từ 32 lên 96 máy không downtime bằng cách dời logical schema có sẵn sang máy mới [[notion-2023-great-re-shard]]."),
 ("segment", [(2018, "3. Quy mô lớn", "Centrifuge: queue ảo theo (khách, đích) trên MySQL, một Director ghi mỗi DB, xoay vòng DB 30 phút; 400K request/giây ra ngoài, giữ 85 triệu event khi một đối tác sập.", "segment-2018-centrifuge")],
  " Cùng năm, Centrifuge thay các queue theo đích bằng queue ảo theo cặp (khách, đích) lưu trong MySQL, giữ fault isolation phía đích sau khi gộp service [[segment-2018-centrifuge]]."),
 ("uber", [(2024, "3. Quy mô lớn", "SubmitQueue: ưu tiên build để thay đổi nhỏ vượt thay đổi lớn khi giao hoán (BLRD), dự đoán thời gian build; tài nguyên CI −53%, P95 chờ −37% (bài 2025).", "uber-2025-giam-chi-phi-ci")],
  " Năm 2024, SubmitQueue (queue giữ main luôn xanh) được đổi chiến lược ưu tiên build, giảm 53% tài nguyên CI và 37% thời gian chờ [[uber-2025-giam-chi-phi-ci]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 31 (2026-10-19): phạm vi mở rộng (security, AI/vector, frontend, kiểm thử độ tin cậy)
C.update({
"doordash": ("DoorDash", """Nguồn đầu tiên của DoorDash trong wiki là bài 2022 của một thực tập sinh nghiên cứu (CMU): chaos engineering ở production không hợp với DoorDash vì khách mất đơn, nên thử fault injection có hệ thống ở mức service (Filibuster): tiêm mọi lỗi có thể ở từng chỗ gọi RPC khi chạy test chức năng, buộc developer khai báo hành vi khi dependency lỗi; mới chạy được trên hai service ở môi trường dev [[doordash-2022-fault-injection]].""", [
 (2021, "3. Quy mô lớn", "Filibuster: fault injection có hệ thống mức service cho Kotlin/gRPC, prototype trên hai service (bài 2022).", "doordash-2022-fault-injection")]),
})
for k, add, story in [
 ("stack-overflow", [(2019, "3. Quy mô lớn", "Incident bảo mật: dev tier + credential cũ + TeamCity admin mặc định + SSH key plaintext → lộ mã nguồn, SQL nâng quyền trên production (bài 2021).", "stackoverflow-2021-su-co-bao-mat-2019")],
  " Năm 2019, một kẻ tấn công đi từ tầng dev qua build server tới lộ mã nguồn và nâng quyền trên production; sau đó build và source control được đưa ra sau firewall, secret chuyển sang kho lúc chạy, build tách khỏi deploy [[stackoverflow-2021-su-co-bao-mat-2019]]."),
 ("dropbox", [(2022, "3. Quy mô lớn", "Phishing giả CircleCI lấy mật khẩu GitHub + OTP khoá phần cứng; mất 130 repo có API key; chuyển sang WebAuthn.", "dropbox-2022-su-co-phishing")],
  " Năm 2022, một đợt phishing lấy được quyền vào một GitHub organization và 130 repo, dẫn tới việc chuyển toàn bộ sang WebAuthn [[dropbox-2022-su-co-phishing]]."),
 ("rust", [(2025, "2. Tăng trưởng", "crates.io: cookie phiên lọt vào Sentry; che cookie, đăng xuất mọi user.", "rust-2025-crates-io-session-cookie"),
           (2026, "2. Tăng trưởng", "Miri ghi biến môi trường vào target/; cache CI làm secret lọt sang PR; sửa Miri, khuyến nghị secret theo step.", "rust-2026-miri-cache-lo-secret")],
  " Hai thông báo bảo mật sau đó đều là secret rò qua hạ tầng phụ: cookie phiên của crates.io lọt vào hệ giám sát lỗi (2025) [[rust-2025-crates-io-session-cookie]], và biến môi trường lọt vào cache CI qua Miri (2026) [[rust-2026-miri-cache-lo-secret]]."),
 ("uber", [(2025, "3. Quy mô lớn", "Nền tảng quản lý secret đa cloud: 150.000 secret, 25 → 6 kho, metadata, xoay vòng tự động 20.000/tháng, trao đổi secret với nhà cung cấp.", "uber-2025-quan-ly-secret-multi-cloud")],
  " Về bảo mật, hơn 150.000 secret được gom về kho do một đội sở hữu, có metadata và xoay vòng tự động [[uber-2025-quan-ly-secret-multi-cloud]]."),
 ("flyio", [(2024, "3. Quy mô lớn", "Macaroon thay OAuth2: token thu hẹp bằng caveat, caveat bên thứ ba cho SSO, dịch vụ xác minh cách ly, service token khoá vào máy.", "flyio-2024-macaroons"),
            (2025, "2. Tăng trưởng", "Litestream: định dạng LTX có compaction, lease bằng conditional write của object storage thay Consul.", "flyio-2025-litestream-revamped")],
  " Năm 2024, token API được làm lại bằng Macaroon để người dùng tự thu hẹp quyền [[flyio-2024-macaroons]]; năm 2025, Litestream (sao chép SQLite lên object storage) mượn định dạng của LiteFS và dùng conditional write làm lease [[flyio-2025-litestream-revamped]]."),
 ("cockroach-labs", [(2025, "3. Quy mô lớn", "(Nhà cung cấp) Vector index C-SPANN: cây K-means phân tầng trong range, RaBitQ, mỗi tenant một cây; preview ở 25.2.", "cockroach-2025-cspann-vector-index")],
  " Năm 2025, vector index được dựng sao cho khớp đơn vị range sẵn có để thừa hưởng split và rebalance [[cockroach-2025-cspann-vector-index]]."),
 ("anthropic", [(2025, "3. Quy mô lớn", "Research multi-agent: orchestrator-worker, subagent song song, tiếp tục sau lỗi, tracing production, rainbow deploy.", "anthropic-2025-multi-agent-research")],
  " Tính năng Research (2025) chạy nhiều agent song song; phần vận hành gồm tiếp tục từ chỗ dừng khi lỗi và rainbow deploy cho tiến trình sống lâu [[anthropic-2025-multi-agent-research]]."),
 ("cloudflare", [(2026, "3. Quy mô lớn", "Workflows V2: bỏ singleton Account làm hot spot, SousChef + Gatekeeper (slot, batch mỗi giây), migrate không downtime.", "cloudflare-2026-workflows-v2")],
  " Cùng năm, control plane của Workflows được làm lại khi khách chuyển từ workflow do người tạo sang do agent tạo [[cloudflare-2026-workflows-v2]]."),
 ("meta", [(2020, "4. Điều chỉnh", "Viết lại facebook.com thành app React: atomic CSS (−80%), JS ba tầng, ngân sách JS, Relay preload, @stream/@defer.", "meta-2020-facebook-com-tech-stack")],
  " Ở frontend, năm 2020 facebook.com được viết lại từ PHP render ở server thành app phía client với ngân sách tài nguyên theo team [[meta-2020-facebook-com-tech-stack]]."),
 ("railway", [(2026, "2. Tăng trưởng", "Frontend bỏ Next.js sang Vite + TanStack bằng hai PR; build từ hơn 10 phút xuống dưới 2 phút.", "railway-2026-frontend-bo-nextjs")],
  " Frontend cũng được chuyển khỏi Next.js bằng hai PR [[railway-2026-frontend-bo-nextjs]]."),
 ("allegro", [(2024, "3. Quy mô lớn", "Frontend Opbox: bỏ release train, registry phiên bản để 120 team tự bật component theo môi trường (bài 2026).", "allegro-2026-micro-frontend-deploy-doc-lap")],
  " Ở frontend, từ 2024 hơn 120 team tự bật phiên bản component của mình thay cho release train chung [[allegro-2026-micro-frontend-deploy-doc-lap]]."),
 ("duckdb", [(2021, "2. Tăng trưởng", "Sort song song vượt RAM: khoá chuẩn hoá + radix, cascade merge, Merge Path, pointer swizzling.", "duckdb-2021-sort-ngoai"),
             (2025, "4. Điều chỉnh", "Sort viết lại lần hai trên layout tràn đĩa chung: k-way merge, Vergesort/Ska/pdqsort; nhanh 2–10 lần.", "duckdb-2025-sort-lan-hai")],
  " Toán tử sort được thiết kế lại hai lần: 2021 để chạy song song và vượt RAM [[duckdb-2021-sort-ngoai]], 2025 để dùng chung layout tràn đĩa với join và aggregation [[duckdb-2025-sort-lan-hai]]."),
 ("tigerbeetle", [(2026, "3. Quy mô lớn", "Deterministic simulation có hiểu giao thức: kiểm bất biến an toàn và liveness của từng replica, ngoài Jepsen.", "tigerbeetle-2026-protocol-aware-dst")],
  " Năm 2026 họ mô tả cách kiểm chứng từ trong ra bằng simulator chạy code thật, bổ sung cho Jepsen [[tigerbeetle-2026-protocol-aware-dst]]."),
 ("openai", [(2024, "3. Quy mô lớn", "Incident 11/12: service telemetry làm quá tải API server Kubernetes, DNS hỏng, mọi dịch vụ ngừng khoảng 4 giờ; bị khoá ngoài control plane.", "openai-2024-su-co-12-12")],
  " Ngày 11/12/2024, một service telemetry mới làm sập control plane của phần lớn cluster lớn và kéo theo mọi dịch vụ [[openai-2024-su-co-12-12]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 32 (2026-10-19): ngoài sheet, xác thực và phân quyền
for k, add, story in [
 ("airbnb", [(2020, "3. Quy mô lớn", "Himeji: phân quyền tập trung kiểu Zanzibar gọi từ data service, fan-out lúc ghi; 850k entity/giây, p99 12 ms (3/2021).", "airbnb-2021-himeji-authorization")],
  " Khi tách Rails sang SOA, kiểm tra quyền bị nhân bản ở các presentation service; từ 2020 nó được dời xuống data service và gom về Himeji, một hệ phân quyền tập trung kiểu Zanzibar [[airbnb-2021-himeji-authorization]]."),
 ("linkedin", [(2019, "3. Quy mô lớn", "ACL giữa hơn 700 microservice: client giữ ACL trong bộ nhớ, làm mới định kỳ, CDC xoá cache, log mọi lần check qua Kafka.", "linkedin-2019-authorization-quy-mo")],
  " Phân quyền giữa các service (2019) dùng ACL tập trung nhưng thực thi trong bộ nhớ từng service để không thêm network call [[linkedin-2019-authorization-quy-mo]]."),
 ("netflix", [(2021, "3. Quy mô lớn", "Xác thực dời ra edge (Zuul + EAS); bên trong truyền Passport có HMAC; CPU mỗi request của API −30%.", "netflix-2021-edge-authentication-passport")],
  " Năm 2021, xác thực user và thiết bị được dời ra edge, bên trong chỉ truyền identity có ký (Passport) [[netflix-2021-edge-authentication-passport]]."),
 ("figma", [(2021, "4. Điều chỉnh", "Phân quyền: bỏ has_access? trong monolith Ruby, tự viết DSL policy dạng JSON chạy ở Ruby/TypeScript/Go (bài 2024).", "figma-2024-permissions-dsl")],
  " Cùng giai đoạn, logic phân quyền (khoảng 20% tải DB) được viết lại thành DSL policy dạng JSON để chạy chung ở HTTP backend và LiveGraph [[figma-2024-permissions-dsl]]."),
 ("uber", [(2023, "3. Quy mô lớn", "Charter + authfx: policy tập trung, thực thi tại chỗ; ABAC với attribute store và CEL, 70 service.", "uber-2023-abac-charter")],
  " Phân quyền giữa service đi qua Charter (policy tập trung, thực thi tại chỗ), mở rộng sang ABAC năm 2023 [[uber-2023-abac-charter]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 33 (2026-10-19): kiểm thử (Jepsen, replay), bảo mật, vector search có filter, frontend, TypeScript
C.update({
"appian": ("Appian", """Nguồn duy nhất của Appian (nền tảng low-code) trong wiki là series 2019 về kiểm data store cam kết linearizability ở cấu hình HA (leader ghi, replica đọc) bằng Jepsen: chạy trong Docker với Kafka/Zookeeper đứng ngoài tầm gây lỗi [[appian-2019-jepsen-chaos-testing-phan-1]], rồi đưa vào Jenkins trên mỗi thay đổi vào master, phân biệt "phát hiện vi phạm" với "test hỏng" [[appian-2019-jepsen-chaos-testing-phan-2]].""", [
 (2019, "3. Quy mô lớn", "Jepsen trong Docker kiểm linearizability và read-your-own-writes của cấu hình HA; Knossos kiểm lịch sử thao tác.", "appian-2019-jepsen-chaos-testing-phan-1"),
 (2019, "3. Quy mô lớn", "Đưa Jepsen vào Jenkins: dịch vụ đi kèm ngoài tầm nemesis, credential qua biến môi trường, kết quả UNSTABLE/FAILURE.", "appian-2019-jepsen-chaos-testing-phan-2")]),
"go": ("Go", """Nguồn duy nhất của dự án Go trong wiki (2023): thư viện chuẩn thêm log có cấu trúc `log/slog` sau hơn một năm thiết kế công khai, tách frontend Logger khỏi backend Handler để các thư viện log sẵn có (logrus, zap, logr) dùng chung một backend thay vì bị thay thế [[go-2023-structured-logging-slog]].""", [
 (2023, "3. Quy mô lớn", "log/slog trong Go 1.21: Logger/Handler, tối ưu theo khảo sát code thật (≤ 5 thuộc tính), proposal hơn 800 bình luận.", "go-2023-structured-logging-slog")]),
"elastic": ("Elastic", """Elastic (nhà cung cấp Elasticsearch) xuất hiện trong wiki qua các bài 2026 về vector search. Năm 2026, query vector có filter được engine tự chọn lọc trước hay lọc sau theo độ chọn lọc ước tính, có retry và lùi về lọc trước để không bao giờ trả thiếu kết quả [[elastic-2026-knn-filter-post-filtering]].""", [
 (2026, "3. Quy mô lớn", "(Nhà cung cấp) kNN filter tự động post-filter: ước tính độ chọn lọc, lấy dư theo mô hình nhị thức, retry, fallback; nhanh hơn 104/120 cặp trên 10M vector.", "elastic-2026-knn-filter-post-filtering")]),
"qdrant": ("Qdrant", """Nguồn duy nhất của Qdrant (vector DB) trong wiki: năm 2026 họ đo hai cách giữ đồ thị HNSW dùng được khi có filter (cạnh thêm lúc dựng index và ACORN lúc tìm) cùng planner chọn đường theo độ chọn lọc, và chỉ ra chỗ cạnh thêm không phủ (giá trị quá phổ biến, tổ hợp AND) [[qdrant-2026-filtered-vector-search-acorn]].""", [
 (2026, "3. Quy mô lớn", "(Nhà cung cấp) Filterable HNSW + ACORN-1 + planner: benchmark recall/latency theo hình dạng filter; một filter AND chỉ 39,7% recall ở cấu hình mặc định.", "qdrant-2026-filtered-vector-search-acorn")]),
})
for k, add, story in [
 ("stripe", [(2026, "3. Quy mô lớn", "Replay traffic lịch sử bằng Spark để kiểm service ước tính phí card network: regression, what-if luật mới, golden dataset trên PR.", "stripe-2026-test-microservice-bang-spark-phan-1"),
             (2026, "3. Quy mô lớn", "Harness replay: phụ thuộc thành dataset, lõi quyết định thành thư viện dùng chung, diff giải thích được; dựng lúc migrate.", "stripe-2026-test-microservice-bang-spark-phan-2")],
  " Cũng năm 2026, Stripe mô tả cách kiểm service quyết định tiền bằng replay traffic lịch sử trên Spark: chạy bản cũ và bản mới trên cùng đầu vào, so kết quả [[stripe-2026-test-microservice-bang-spark-phan-1]], với điều kiện tách lõi quyết định khỏi điều phối và biến phụ thuộc thành dữ liệu [[stripe-2026-test-microservice-bang-spark-phan-2]]."),
 ("twitter", [(2021, "3. Quy mô lớn", "Security key (WebAuthn) bắt buộc cho hệ nội bộ: hơn 5.500 người, dưới 3 tháng, 90% tới hạn, 100% sau một tháng.", "twitter-2021-security-keys")],
  " Về bảo mật nội bộ, năm 2021 security key thành kiểu 2FA duy nhất cho nhân viên sau incident năm 2020 [[twitter-2021-security-keys]]."),
 ("riot-games", [(2013, "4. Điều chỉnh", "Đội bảo mật từ gác cổng sang feedback-driven: RFC, security champion; công cụ ownership EC2 (Cloud Inquisitor) lần đầu gây incident cho League (bài 2017).", "riotgames-2017-evolution-of-security")],
  " Về bảo mật, từ khoảng 2013 tới 2017 đội bảo mật bỏ vai người gác cổng, chuẩn hoá qua RFC và tự động hoá ownership trên AWS; bản đầu của công cụ tự tắt instance đã gây suy giảm production [[riotgames-2017-evolution-of-security]]."),
 ("gitlab", [(2020, "3. Quy mô lớn", "Push mirror dùng fetch làm lộ commit vá bảo mật trong repo công khai; đổi sang ls-remote qua thí nghiệm song song và feature flag (bài 2021).", "gitlab-2021-chan-ro-security-fix")],
  " Năm 2020, cơ chế push mirror sang fork bảo mật được sửa để commit vá lỗi không còn nằm trong repo công khai, theo các bước chạy song song, feature flag rồi xoá đường cũ [[gitlab-2021-chan-ro-security-fix]]."),
 ("inngest", [(2026, "2. Tăng trưởng", "Frontend bỏ Next.js sang TanStack Start chuyển một lần; load trang dev từ 10–12 giây còn 2–3 giây.", "inngest-2026-bo-nextjs-sang-tanstack-start")],
  " Ở frontend, đầu 2026 dashboard và dev server rời Next.js sang TanStack Start [[inngest-2026-bo-nextjs-sang-tanstack-start]]."),
 ("memgraph", [(2026, "2. Tăng trưởng", "(Nhà cung cấp) Vector index trong cùng storage engine: khoá là con trỏ đỉnh, một bản vector; RAM giảm 66–76% ở 3.8.0.", "memgraph-2026-single-store-vector-index")],
  " Vector index được đặt trong cùng storage engine với đồ thị thay vì một kho riêng, và bản 3.8.0 giảm khoảng hai phần ba RAM của nó [[memgraph-2026-single-store-vector-index]]."),
 ("etsy", [(2020, "3. Quy mô lớn", "Chuyển frontend (hơn 17.000 file JS) sang TypeScript strict từng file, từng team; kiểu API sinh từ OpenAPI (bài 2021).", "etsy-2021-hanh-trinh-typescript")],
  " Ở frontend, từ 2020 monorepo hơn 17.000 file JavaScript được chuyển dần sang TypeScript theo từng team kèm đào tạo [[etsy-2021-hanh-trinh-typescript]]."),
 ("grab", [(2022, "3. Quy mô lớn", "CI iOS: gắn công cụ quan sát vào UITest sau khi nâng Xcode 13.1; CPU −50%, mock trình duyệt −20% thời gian CI (bài 2023).", "grab-2023-ios-ci-observability")],
  " CI của app iOS được làm ổn định lại năm 2022 bằng cách quan sát CPU, network và tài nguyên trong UITest [[grab-2023-ios-ci-observability]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 34 (2026-10-19): load test và capacity, chaos/fault injection, V8, migrate code bằng agent
C.update({
"v8": ("V8 (Google)", """Hai nguồn về engine JavaScript V8 trong wiki đều là tối ưu chính runtime chứ không đổi ngôn ngữ của ứng dụng. Năm 2019, đội V8 giải thích một "vách hiệu năng" do React gặp: trường số đổi representation trên object đã chặn mở rộng làm V8 sinh một shape mồ côi cho mỗi `FiberNode`; V8 7.4 sửa gốc, React giảm nhẹ ở phía mình [[v8-2019-performance-cliff-react]]. Năm 2021, V8 thêm tầng compiler không tối ưu Sparkplug giữa interpreter và TurboFan, giữ khung stack giống hệt interpreter để mọi công cụ xung quanh chạy gần như không đổi [[v8-2021-sparkplug]].""", [
 (2019, "3. Quy mô lớn", "Vách hiệu năng trong React: đổi representation Smi → Double trên object non-extensible sinh shape mồ côi; sửa ở V8 7.4.", "v8-2019-performance-cliff-react"),
 (2021, "4. Điều chỉnh", "Sparkplug: compiler một lượt từ bytecode, không IR, gọi builtin, khung stack như interpreter; Speedometer +5–10%.", "v8-2021-sparkplug")]),
"istio": ("Istio (CNCF)", """Nguồn duy nhất của dự án Istio trong wiki (2026): do mô hình tài trợ thay đổi, toàn bộ hạ tầng phát hành rời GCP sang AWS; địa chỉ mới chạy song song, khoá ký đổi theo phiên bản, và địa chỉ cũ bị tắt thử theo lịch công bố với thời lượng tăng dần (scream test) trước khi xoá hẳn [[istio-2026-roi-gcp-sang-aws]].""", [
 (2026, "4. Điều chỉnh", "Rời GCP sang AWS: image chỉ còn ở Docker Hub, chart ở blob.istio.io/ghcr.io, khoá ký mới; scream test 1 → 3 → 6 → 24 giờ.", "istio-2026-roi-gcp-sang-aws")]),
})
for k, add, story in [
 ("achievers", [(2023, "3. Quy mô lớn", "Framework load test k6 trên cluster Kubernetes riêng, ngưỡng theo SLO (phần 1, 6/2023).", "achievers-2023-load-test-kubernetes-phan-1"),
                (2023, "3. Quy mô lớn", "Gỡ bottleneck: Istio LEAST_REQUEST cho gRPC, Cloud NAT của bộ sinh tải, lock trong connector DB, dải IP pod; throughput ×4 (phần 2, 11/2023).", "achievers-2023-load-test-kubernetes-phan-2")],
  " Năm 2023, đội SRE dựng framework load test bằng k6 với ngưỡng suy ra từ SLO [[achievers-2023-load-test-kubernetes-phan-1]], và nhờ nó gỡ một loạt bottleneck nằm ở cấu hình nền tảng (cân tải gRPC, NAT, dải IP pod) để throughput tăng gấp 4, đủ cho một region gánh failover [[achievers-2023-load-test-kubernetes-phan-2]]."),
 ("miro", [(2019, "2. Tăng trưởng", "Bản load test đầu tiên ở mốc 12.000 user đồng thời, đúng lúc production sập 2 giờ; chuyển sang hạ tầng load test thường trực (bài 2020).", "miro-2020-load-test-dang-tin"),
           (2020, "2. Tăng trưởng", "Khoảng 100 máy sinh tải, 150 máy service mỗi lần test; Terraform/Ansible, autoscale và monitoring giống production.", "miro-2020-ha-tang-load-test")],
  " Khi user đồng thời tăng từ 12.000 lên 100.000 (2019–2020), Miro dựng hạ tầng load test trên bản sao lớn hơn production, kịch bản lấy từ metric thật [[miro-2020-load-test-dang-tin]], dùng cùng công cụ hạ tầng và monitoring với production [[miro-2020-ha-tang-load-test]]."),
 ("riot-games", [(2018, "3. Quy mô lớn", "Redis của rate limiter vào rCluster sập toàn bộ; fault injection tự động tìm lỗi IP tái dùng và leader election treo, rồi chạy 100 test/ngày ở production (bài 2019).", "riotgames-2019-fault-injection-testing"),
                 (2020, "3. Quy mô lớn", "VALORANT: harness Go giả lập 2 triệu người chơi mỗi shard; dữ liệu chia theo service rồi 64 bảng theo hash.", "riotgames-2020-load-test-valorant")],
  " Về độ tin cậy, khoảng 2018 fault injection tự động được dùng để cứu cluster Redis của Riot API rồi chạy thường trực ở production [[riotgames-2019-fault-injection-testing]]; trước khi VALORANT ra mắt (6/2020), nền tảng microservice được load test tới 2 triệu người chơi giả lập mỗi shard [[riotgames-2020-load-test-valorant]]."),
 ("tinder", [(2019, "3. Quy mô lớn", "Load test cho Swipe Night: môi trường 1/30, traffic production có kill switch, diễn tập bằng push toàn quốc (bài 1/2020).", "tinder-2020-ultimate-load-test")],
  " Trước Swipe Night (10/2019), một tính năng mở cho cả nước cùng lúc kèm push toàn quốc, Tinder load test tới 3 lần traffic thường và diễn tập bằng push thật [[tinder-2020-ultimate-load-test]]."),
 ("dream11", [(2020, "3. Quy mô lớn", "Torque: framework performance test bằng Gatling, chạy qua Jenkins, tự chia dữ liệu cho các generator; 50+ service ở 5 lần tải (bài 2021).", "dream11-2021-torque-performance-testing")],
  " Công cụ đứng sau các game day là Torque, framework test tải dạng code dựng cho IPL 2020 [[dream11-2021-torque-performance-testing]]."),
 ("capitalone", [(2020, "3. Quy mô lớn", "(Bài quan điểm) Ba bài học chaos engineering: cân với SLO, phủ cả môi trường/bảo mật/người/quy trình, cần baseline observability.", "capitalone-2020-chaos-engineering-enterprise")],
  " Một enterprise architect của CapitalOne (2020) tổng kết ba bài học khi đưa chaos engineering vào các team [[capitalone-2020-chaos-engineering-enterprise]]."),
 ("goldman-sachs", [(2022, "3. Quy mô lớn", "Chaos trong pipeline GitLab (ChaosToolkit, k6) cho ứng dụng 7 microservice trên AWS; game day không báo trước.", "goldmansachs-2022-chaos-testing-aws")],
  " Năm 2022, resilience test của một ứng dụng trên AWS được đưa vào pipeline CI/CD kèm game day, tìm ra health check quá thưa và runbook lỗi thời [[goldmansachs-2022-chaos-testing-aws]]."),
 ("cockroach-labs", [(2025, "3. Quy mô lớn", "(Nhà cung cấp) Benchmark \"Performance under Adversity\": bảy giai đoạn lỗi trên tải TPC-C; admission control, WAL failover, leader lease.", "cockroach-2025-stress-test-resilience")],
  " Cùng năm, họ đề xuất benchmark đo hiệu năng dưới lỗi (bảo trì, disk stall, phân vùng, mất zone/region) thay vì chỉ trong điều kiện lý tưởng [[cockroach-2025-stress-test-resilience]]."),
 ("elastic", [(2026, "3. Quy mô lớn", "(Nhà cung cấp) Dựng HNSW trên GPU bằng cuVS: 138M vector dưới 10 phút, p90 search khi đang index thấp hơn 6 lần.", "elastic-2026-gpu-vector-indexing-cuvs")],
  " Cũng năm 2026, việc dựng index HNSW được đẩy sang GPU để không tranh CPU với query [[elastic-2026-gpu-vector-indexing-cuvs]]."),
 ("allegro", [(2025, "4. Điều chỉnh", "App Android: DI từ Koin sang Hilt trên gần 500 module, proxy hai chiều, coding agent theo skill; dev time −76% (bài 2026).", "allegro-2026-agent-migrate-koin-hilt")],
  " Ở app Android, từ 2025 framework DI được đổi từ Koin sang Hilt để giảm cold start, theo từng module với proxy hai chiều và coding agent làm phần lặp lại [[allegro-2026-agent-migrate-koin-hilt]]."),
 ("doordash", [(2026, "3. Quy mô lớn", "Dọn feature flag chết bằng multi-agent: trạng thái rollout qua MCP, git worktree, cổng coverage 95%; 45/50 PR dùng được.", "doordash-2026-don-feature-flag-bang-agent")],
  " Năm 2026, DoorDash dọn hàng nghìn feature flag chết bằng hệ multi-agent đọc trạng thái rollout thật và chỉ mở PR khi qua build, test, coverage [[doordash-2026-don-feature-flag-bang-agent]]."),
 ("cloudflare", [(2026, "4. Điều chỉnh", "(Thử nghiệm) vinext: cài lại API Next.js trên Vite bằng AI trong một tuần; pre-render theo traffic thật.", "cloudflare-2026-vinext-nextjs-bang-ai")],
  " Đầu 2026, một engineering manager dùng AI viết lại bề mặt API của Next.js trên Vite trong một tuần, với test suite của Next.js làm đặc tả [[cloudflare-2026-vinext-nextjs-bang-ai]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 35 (2026-10-19): bảo mật/IAM, công cụ nội bộ có kiểm soát, experimentation, hạ tầng LLM inference
C.update({
"together-ai": ("Together AI", """Nhà cung cấp hạ tầng chạy model mở. Hai nguồn trong wiki (2026) đều là bài mô tả tính năng của chính họ cho Dedicated Model Inference: autoscaling theo metric của engine, với thí nghiệm cho thấy trên cùng tải chỉ tín hiệu in-flight scale được còn TTFT và GPU utilization trông khoẻ khi hệ đã bão hoà [[togetherai-2026-autoscaling-llm-inference]]; và rollout đổi model theo canary với thứ tự capacity/traffic cố định trong mỗi bậc, metric gate so với source, dừng chờ người khi gate hỏng [[togetherai-2026-canary-rollout-model]].""", [
 (2026, "3. Quy mô lớn", "(Nhà cung cấp) Autoscaling LLM inference: vòng tỉ lệ, cửa sổ lên ngắn/xuống dài; chỉ in-flight scale được trong thí nghiệm (bài 7/2026).", "togetherai-2026-autoscaling-llm-inference"),
 (2026, "3. Quy mô lớn", "(Nhà cung cấp) Canary đổi model: scale target → health gate → dời traffic → drain → metric gate; bắt hồi quy p95 137% ở 10% (bài 9/2026).", "togetherai-2026-canary-rollout-model")]),
"nvidia": ("NVIDIA", """Hai nguồn của NVIDIA (2026) đều về phục vụ LLM trên Kubernetes với Dynamo, đều là bài nhà cung cấp tự đo. Đầu tiên là rút ngắn cold start bằng checkpoint/restore (CRIU + `cuda-checkpoint`), bỏ KV cache khỏi checkpoint, tăng tốc CRIU và tách weight sang GPU Memory Service [[nvidia-2026-dynamo-snapshot-khoi-dong-nhanh]]. Sau đó dùng chính GPU Memory Service để giữ một engine dự phòng trên cùng GPU dùng chung weight, phục hồi lỗi process trong 7,3 giây thay vì 283 giây [[nvidia-2026-dynamo-shadow-engine]].""", [
 (2026, "3. Quy mô lớn", "(Nhà cung cấp) Dynamo Snapshot: checkpoint/restore worker inference; restore CRIU gpt-oss-120b 119 → 15 giây, start nhanh hơn 21 lần (bài 5/2026).", "nvidia-2026-dynamo-snapshot-khoi-dong-nhanh"),
 (2026, "3. Quy mô lớn", "(Nhà cung cấp) Shadow engine: standby trên cùng GPU dùng chung weight, bầu active bằng flock; 283 → 7,3 giây (bài 8/2026).", "nvidia-2026-dynamo-shadow-engine")]),
"swiggy": ("Swiggy", """Nguồn duy nhất của Swiggy (giao đồ ăn, Ấn Độ) trong wiki (2017): logic gửi push/SMS/email rải trong service của từng team được gom thành nền tảng Kabootar gồm 8 microservice nối qua RabbitMQ, message tự chứa cả kế hoạch retry/fallback, mọi domain là state machine được lưu, scheduler nhúng vào mọi service [[swiggy-2017-kabootar-communication-platform]].""", [
 (2017, "2. Tăng trưởng", "Kabootar: nền tảng gửi tin chung, 8 microservice qua RabbitMQ (pull), state machine, retry/fallback trong message; 1 triệu message/15 phút trên 4 máy.", "swiggy-2017-kabootar-communication-platform")]),
})
C["postman"] = (C["postman"][0], C["postman"][1].replace("Nguồn duy nhất của Postman trong wiki: service Sync", "Service Sync"), C["postman"][2])
C["miro"] = (C["miro"][0], C["miro"][1].replace("Hiện mới có một nguồn: năm 2020 Miro mô tả", "Năm 2020 Miro mô tả"), C["miro"][2])
for k, add, story in [
 ("segment", [(2018, "3. Quy mô lớn", "Từ vài tài khoản AWS lên vài chục: hub-and-spoke qua Okta, role theo team, bỏ hẳn AWS key của nhân viên, công cụ aws-okta.", "segment-2018-iam-100-tai-khoan-aws")],
  " Cũng năm 2018, số tài khoản AWS tăng lên vài chục để cô lập bảo mật và rate limit; quyền vào được gom qua Okta và một tài khoản hub, không nhân viên nào còn AWS key [[segment-2018-iam-100-tai-khoan-aws]]."),
 ("postman", [(2019, "2. Tăng trưởng", "IAM theo sơ đồ tổ chức; audit IAM từ tay (3 ngày) sang chạy theo lịch, kết quả vào Slack.", "postman-2019-audit-aws-iam")],
  " Về bảo mật, năm 2019 Postman tổ chức IAM theo team và service rồi tự động hoá việc audit vốn mất 3 ngày làm tay [[postman-2019-audit-aws-iam]]."),
 ("monzo", [(2019, "3. Quy mô lớn", "Gộp Kubernetes secrets và Vault về một Vault cấu hình bằng Terraform; service xác thực bằng service account, engineer tự thêm secret bất biến.", "monzo-2019-quan-ly-secret"),
            (2022, "3. Quy mô lớn", "Detection rule từ hàm Go sang Sigma khi đội security tăng từ 12 lên gần 50 người; thư viện sigma-go, lint và test riêng.", "monzo-2022-security-detection-sigma")],
  " Ở mảng bảo mật, năm 2019 (khoảng 1.100 microservice) hai cơ chế secret được gộp về một Vault dễ dùng hơn [[monzo-2019-quan-ly-secret]], và năm 2022 detection rule chuyển từ code Go sang Sigma để analyst tự viết [[monzo-2022-security-detection-sigma]]."),
 ("coinbase", [(2018, "2. Tăng trưởng", "Odin: deployer Lambda + Step Function, blue/green dùng một lần, release khai báo bằng tag; hàng trăm deploy/ngày, traffic ×20 cuối 2017.", "coinbase-2018-odin-deployer"),
               (2026, "3. Quy mô lớn", "Control Center: một lớp trước các backend lo authz theo khách hàng, audit khai báo, quyền just-in-time, phê duyệt nhiều người (bài 8/2026).", "coinbase-2026-control-center-van-hanh-noi-bo")],
  " Trước đó, năm 2018, Coinbase open source deployer Odin, nền của hàng trăm deploy mỗi ngày [[coinbase-2018-odin-deployer]]. Tháng 8/2026, hàng chục công cụ admin nội bộ được thay bằng một lớp kiểm soát chung với quyền just-in-time và phê duyệt nhiều người [[coinbase-2026-control-center-van-hanh-noi-bo]]."),
 ("tinder", [(2019, "3. Quy mô lớn", "Phoenix (experimentation): assignment bằng hash có salt, experiment family, feature gating khác thí nghiệm (phần 1).", "tinder-2019-phoenix-experimentation-phan-1"),
             (2019, "3. Quy mô lớn", "Levers: remote config cho iOS/Android/Web, manifest kiểu + giá trị dự phòng; tách giao trải nghiệm khỏi bản phát hành app (phần 2).", "tinder-2019-phoenix-experimentation-phan-2"),
             (2020, "3. Quy mô lớn", "Pipeline metric thí nghiệm: hơn 80 job Spark/ngày trên EMR, Airflow, kết quả ra RDS; chỉ hiện statistical significance sau 2 tuần (phần 3).", "tinder-2020-phoenix-experimentation-phan-3")],
  " Cùng giai đoạn 2019–2020, nền tảng experimentation Phoenix gồm phần gán thí nghiệm [[tinder-2019-phoenix-experimentation-phan-1]], remote config để đổi trải nghiệm không cần phát hành app [[tinder-2019-phoenix-experimentation-phan-2]] và pipeline Spark tính kết quả [[tinder-2020-phoenix-experimentation-phan-3]]."),
 ("miro", [(2023, "3. Quy mô lớn", "API công khai design-first: test sinh từ file OpenAPI bằng dependency graph giữa endpoint.", "miro-2023-contract-testing-tu-openapi")],
  " Năm 2023, khi đổi source of truth của API công khai sang file OpenAPI viết tay, Miro sinh test từ chính đặc tả để kiểm API khớp tài liệu [[miro-2023-contract-testing-tu-openapi]]."),
 ("warpstream", [(2024, "3. Quy mô lớn", "(Nhà cung cấp) BYOC không cần quyền vào tài khoản khách: agent stateless chỉ cần bucket + outbound.", "warpstream-2024-byoc-secure-by-default")],
  " Năm 2024 họ lập luận rằng chính kiến trúc stateless cho phép BYOC mà nhà cung cấp không cần quyền vào hạ tầng của khách [[warpstream-2024-byoc-secure-by-default]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 36 (2026-10-19): experimentation, coding agent, bảo mật hạ tầng self-serve, test e2e/IaC
for k, old, new in [
 ("loveholidays", "Nguồn duy nhất của Loveholidays trong wiki (2021): ", "Năm 2021: "),
 ("snowflake", "Nguồn duy nhất của Snowflake trong wiki là bài về", "Nguồn đầu tiên của Snowflake trong wiki là bài về"),
 ("rust", "Nguồn duy nhất của dự án Rust trong wiki (2020): ", "Năm 2020: "),
]:
    assert old in C[k][1], k
    C[k] = (C[k][0], C[k][1].replace(old, new), C[k][2])
for k, add, story in [
 ("airbnb", [(2021, "3. Quy mô lớn", "Experiment Guardrails (từ 2019): Impact, Power, Stat Sig Negative; escalation khoảng 25 thí nghiệm/tháng, 20% bị dừng.", "airbnb-2021-experimentation-guardrails")],
  " Về thí nghiệm sản phẩm, từ 2019 mọi thí nghiệm phải qua ba guardrail trên metric quan trọng của công ty, trượt thì đưa các bên thảo luận trước khi launch [[airbnb-2021-experimentation-guardrails]]."),
 ("linkedin", [(2009, "2. Tăng trưởng", "Thí nghiệm A/B: từ bucket `member_id mod 1000` xin qua email sang nền tảng T-REX tập trung (khoảng 2010), evaluate cục bộ có cache (2013); 41.000 test cùng lúc năm 2020.", "linkedin-2020-t-rex-experimentation")],
  " Nền tảng thí nghiệm cũng đi từ thủ công tới tập trung: năm 2009 bucket người dùng được chia bằng email giữa các chủ test, khoảng 2010 thiết kế lại thành T-REX với ramp không cần đổi code, tới 2020 chạy 41.000 test cùng lúc [[linkedin-2020-t-rex-experimentation]]."),
 ("spotify", [(2021, "3. Quy mô lớn", "Thực hành thí nghiệm ở nhóm Search: template, điều phối thí nghiệm, quy tắc quyết định đặt trước, holdback theo quý (bài 2/2022).", "spotify-2022-experimentation-search")],
  " Năm 2021 nhóm Search đưa thực hành thí nghiệm vào thói quen bằng template, champion và holdback theo quý để đo tổng tác động [[spotify-2022-experimentation-search]]."),
 ("disney-hotstar", [(2020, "3. Quy mô lớn", "Security hạ tầng như sản phẩm: control line + mop-up, snapshot tài nguyên AWS dùng chung, chống subdomain takeover, quyền có thời hạn.", "hotstar-2020-infrastructure-security-as-a-product")],
  " Đầu 2020, đội security mới lập siết hơn 20 tài khoản cloud trước mùa cricket bằng giám sát realtime vi phạm mới và dọn dần vi phạm cũ [[hotstar-2020-infrastructure-security-as-a-product]]."),
 ("loveholidays", [(2021, "3. Quy mô lớn", "Hạ tầng self-serve: Terraform qua Atlantis, Workload Identity, policy as code (Regula + Conftest) trên plan.", "loveholidays-2021-policy-as-code-atlantis")],
  " Cùng năm, developer tự sở hữu hạ tầng Terraform qua Atlantis, còn tuân thủ được kiểm bằng policy as code chạy trên plan thay vì đội hạ tầng duyệt từng PR [[loveholidays-2021-policy-as-code-atlantis]]."),
 ("slalom", [(2018, "2. Tăng trưởng", "Kiến trúc nhiều tài khoản AWS cho khách hàng Discover: identity/logging/core, assume role, pipeline tạo tài khoản.", "slalom-2018-aws-multi-account")],
  " Năm 2018 họ mô tả kiến trúc nhiều tài khoản AWS đã làm cho Discover: tài khoản lõi tách đăng nhập và log, tài khoản team đồng nhất tạo bằng pipeline [[slalom-2018-aws-multi-account]]."),
 ("expedia", [(2018, "2. Tăng trưởng", "Một team đặt xác thực ở API Gateway (SigV4) trước app Fargate qua NLB + VPC Link, giữ logic xác thực ngoài code.", "expedia-2018-api-gateway-authn-authz")],
  " Năm 2018 một team đặt xác thực ở API Gateway đứng trước ứng dụng, chờ tới khi AWS có NLB để nối vào VPC [[expedia-2018-api-gateway-authn-authz]]."),
 ("anthropic", [(2026, "3. Quy mô lớn", "(Nhà cung cấp) Claude Code auto mode: classifier hai giai đoạn thay người duyệt lệnh; chặn nhầm 0,4%, bỏ lọt 17% (bài 3/2026).", "anthropic-2026-claude-code-auto-mode")],
  " Tháng 3/2026 họ mô tả auto mode của Claude Code: một classifier xét từng hành động của agent theo ý định người dùng, thay cho người duyệt từng lệnh [[anthropic-2026-claude-code-auto-mode]]."),
 ("doordash", [(2022, "3. Quy mô lớn", "Test e2e chuyển từ staging vào production bằng tenant DoorTest (OpenTelemetry baggage, database riêng, guardrail).", "doordash-2022-e2e-test-trong-production")],
  " Năm 2022, sau khi staging cho hàng trăm microservice lệch dần khỏi production, test end-to-end chuyển vào production bằng một tenant riêng [[doordash-2022-e2e-test-trong-production]]."),
 ("atlassian", [(2020, "3. Quy mô lớn", "Test infrastructure as code cho hơn 22 cluster Kubernetes: dựng cluster thật mỗi commit, phá bỏ bằng aws-nuke.", "atlassian-2020-test-infrastructure-as-code")],
  " Năm 2020 team Kubernetes dựng và phá một cluster thật trên mỗi commit để test hạ tầng, bắt được lỗi đã lọt review [[atlassian-2020-test-infrastructure-as-code]]."),
 ("reddit", [(2024, "3. Quy mô lớn", "Flaky Test Quarantine Service cho iOS: ghi từng lần chạy test, tự cách ly qua Bazel và giao ticket; chạy flaky giảm 65,7%.", "reddit-2024-flaky-tests")],
  " Năm 2024, với hơn 22.000 test trên iOS, họ thay retry bằng một dịch vụ tự nhận diện và cách ly test flaky [[reddit-2024-flaky-tests]]."),
 ("shopify", [(2026, "4. Điều chỉnh", "Helix: agent viết lại app hơn 300 màn hình từ React Native sang native qua checkpoint và bốn cổng (bài 9/2026).", "shopify-2026-helix-native-migration")],
  " Tháng 9/2026, app mobile chuyển từ React Native về native bằng công cụ agent Helix, nơi mỗi lát nhỏ phải qua test hành vi, so ảnh với bản cũ và review đối kháng [[shopify-2026-helix-native-migration]]."),
 ("coinbase", [(2026, "3. Quy mô lớn", "Mux: mỗi coding agent một worktree; hơn 600 người dùng, 5.068 PR trong một tháng tới 4/2026.", "coinbase-2026-mux-concurrency")],
  " Cũng năm 2026, công cụ nội bộ Mux cho mỗi engineer chạy nhiều coding agent song song trên worktree riêng [[coinbase-2026-mux-concurrency]]."),
 ("pinterest", [(2020, "3. Quy mô lớn", "Incident OOM app iOS khi bật HTTP/2: HTTPBodyStream thiếu delegate gặp redirect; endpoint test qua thí nghiệm (bài 2021).", "pinterest-2021-su-co-oom-ios")],
  " Đầu 2020, bật HTTP/2 cho vài endpoint làm lộ lỗi rò bộ nhớ ở app iOS, mất vài tháng truy và gần một năm mới bật lại [[pinterest-2021-su-co-oom-ios]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 37 (2026-10-20): thí nghiệm hai phía, coding agent, phân tích postmortem bằng LLM, test pipeline
C.update({
"pulumi": ("Pulumi", """Pulumi là nhà cung cấp infrastructure as code; nguồn duy nhất trong wiki là một bài trên blog của họ (10/2026) kể một team dựng môi trường preview cho hàng trăm PR mỗi ngày: mỗi PR một stack và namespace sinh từ cùng component với Dev/Stage/Prod, cập nhật tuần tự theo stack, và một job đối chiếu định kỳ dọn môi trường mồ côi khi webhook trượt [[pulumi-2026-pr-preview-kubernetes]].""", [
 (2026, "3. Quy mô lớn", "(Blog nhà cung cấp) PR preview trên Kubernetes: stack + namespace mỗi PR, serialize theo stack, job đối chiếu dọn mồ côi/drift; khoảng 4 phút tới khi dùng được.", "pulumi-2026-pr-preview-kubernetes")]),
})
for k, old, new in [
 ("swiggy", "Nguồn duy nhất của Swiggy (giao đồ ăn, Ấn Độ) trong wiki (2017): ", "Swiggy (giao đồ ăn, Ấn Độ), năm 2017: "),
 ("nubank", "Nguồn duy nhất của Nubank trong wiki (2019): ", "Năm 2019: "),
]:
    assert old in C[k][1], k
    C[k] = (C[k][0], C[k][1].replace(old, new), C[k][2])
for k, add, story in [
 ("zalando", [(2016, "2. Tăng trưởng", "Merchant Center làm lại (kế hoạch): Partner Program Java/SOAP chỉ có backend sang REST, Scala/Akka trên AWS, có frontend cho đối tác.", "zalando-2016-merchant-center-rebuild"),
              (2023, "3. Quy mô lớn", "Đọc hàng nghìn postmortem bằng pipeline LLM nhiều tầng có người kiểm; incident datastore chủ yếu do cách dùng, kiểm chứng IaC chặn 25% incident datastore về sau (bài 9/2025).", "zalando-2025-phan-tich-postmortem-bang-ai"),
              (2023, "3. Quy mô lớn", "ZMS Budget Split: chia ngân sách chiến dịch theo biến thể để thí nghiệm quảng cáo không ăn ngân sách của nhau; 8 → hơn 60 thí nghiệm (2023–2025, bài 9/2026).", "zalando-2026-zms-budget-split")],
  " Sớm hơn, năm 2016, hệ tích hợp đối tác Java/SOAP chỉ có backend được lên kế hoạch làm lại thành API REST trên AWS kèm giao diện cho đối tác tự quản lý [[zalando-2016-merchant-center-rebuild]]. Từ 2023, nhóm datastore đọc hàng nghìn postmortem bằng một pipeline LLM nhiều tầng và rút ra rằng incident chủ yếu đến từ cách dùng (cấu hình, capacity) [[zalando-2025-phan-tich-postmortem-bang-ai]]; cùng giai đoạn, mảng quảng cáo chia ngân sách theo biến thể để thí nghiệm trên thị trường hai phía đáng tin [[zalando-2026-zms-budget-split]]."),
 ("wix", [(2015, "2. Tăng trưởng", "PETRI, hệ experiment thế hệ ba (A/B + feature toggle), open source; client cũ kẹt khi gặp loại filter mới, sửa bằng UnrecognizedFilter.", "wix-2015-petri-ab-testing")],
  " Cũng năm 2015, hệ experiment PETRI (A/B test và feature toggle dùng chung cơ chế) được viết lại và open source; incident tương thích tiến với loại filter mới dẫn tới quy tắc \"loại lạ thì thí nghiệm vô hiệu\" [[wix-2015-petri-ab-testing]]."),
 ("spotify", [(2026, "3. Quy mô lớn", "Talk Code with Claude: hơn 2,5 triệu PR bảo trì tự động, Honk làm phần sửa code khó, chuẩn hoá stack là hạ tầng cho agent; PR tăng 76% (bài 6/2026).", "spotify-2026-coding-khong-con-la-rang-buoc")],
  " Tháng 6/2026, Chief Architect tổng kết rằng đầu tư nhiều năm vào Fleet Management, Backstage và chuẩn hoá là thứ làm coding agent dùng được ở quy mô lớn, còn bottleneck chuyển sang review [[spotify-2026-coding-khong-con-la-rang-buoc]]."),
 ("salesforce", [(2026, "3. Quy mô lớn", "Agent Designer (Marketing Cloud): orchestrator + 7 agent dựng và kiểm đội agent; verifier PASS/WARN/FAIL, tự sửa tối đa 2 lần và 3 USD (bài 9/2026).", "salesforce-2026-multi-agent-build-test")],
  " Tháng 9/2026, Marketing Cloud mô tả hệ agent dựng và kiểm các đội agent khác, với ranh giới quyền và trần chi phí cho vòng tự sửa [[salesforce-2026-multi-agent-build-test]]."),
 ("meta", [(2026, "3. Quy mô lớn", "KernelEvolve: agent tìm kernel tối ưu cho GPU và MTIA bằng tree search + harness đánh giá; inference model quảng cáo tăng hơn 60% (bài 4/2026).", "meta-2026-kernelevolve"),
           (2026, "3. Quy mô lớn", "Capacity Efficiency: một nền tảng MCP tools + skills cho cả tìm cơ hội tối ưu lẫn sửa tiến hồi quy hiệu năng (FBDetect); hàng trăm MW thu hồi (bài 4/2026).", "meta-2026-agent-capacity-efficiency")],
  " Cũng năm 2026, agent được đưa vào hiệu năng hạ tầng: tạo PR sửa tiến cho hồi quy mà FBDetect bắt được và hiện thực cơ hội tối ưu [[meta-2026-agent-capacity-efficiency]], và tìm kernel tối ưu cho fleet phần cứng không đồng nhất [[meta-2026-kernelevolve]]."),
 ("anthropic", [(2026, "3. Quy mô lớn", "(Nhà cung cấp) Nhiễu hạ tầng trong eval agent: request = limit gây OOM; không giới hạn tài nguyên làm điểm tăng 6 điểm (bài 2/2026).", "anthropic-2026-nhieu-ha-tang-trong-eval-agent")],
  " Tháng 2/2026 họ đo rằng riêng cách ép tài nguyên container đã làm điểm benchmark agent lệch tới 6 điểm [[anthropic-2026-nhieu-ha-tang-trong-eval-agent]]."),
 ("swiggy", [(2021, "3. Quy mô lớn", "Hơn 400 microservice: service level test thay cho chỉ unit test, thư viện Oh-My-Test-Helper (Go, Java); gần trăm service dùng trong 6 tháng.", "swiggy-2021-service-level-testing")],
  " Năm 2021, với hơn 400 microservice, Swiggy đưa test ở mức API của từng service thành mặc định nhờ một thư viện dựng dependency và mock [[swiggy-2021-service-level-testing]]."),
 ("trivago", [(2023, "3. Quy mô lớn", "Kết quả test e2e qua Kafka → ELK, report lưu GCS, Grafana báo khi một kịch bản hỏng trên nhiều nhánh.", "trivago-2023-bao-cao-test-automation")],
  " Năm 2023, kết quả test e2e được đưa vào pipeline log sẵn có để phân biệt lỗi của một PR với lỗi chung [[trivago-2023-bao-cao-test-automation]]."),
 ("riot-games", [(2016, "3. Quy mô lớn", "Test pipeline cho League client update: staging suite cho flaky test, ghép plugin mới với bản Last Known Good, test về repo của plugin.", "riotgames-2016-test-pipeline-league-client")],
  " Năm 2016, client mới của League có pipeline test nhiều tầng với bước Last Known Good và quy tắc điều tra mọi test hỏng ngay [[riotgames-2016-test-pipeline-league-client]]."),
 ("yelp", [(2026, "3. Quy mô lớn", "Konbini: định nghĩa component JSON sinh thư viện cho 4 nền tảng; spec + version của client, hàm migrate backport khi breaking change (bài 4/2026).", "yelp-2026-server-driven-ui-nhat-quan")],
  " Tháng 4/2026, server-driven UI được nối với design system qua thư viện sinh từ một định nghĩa, có cơ chế version để app cũ vẫn hiển thị được [[yelp-2026-server-driven-ui-nhat-quan]]."),
 ("dropbox", [(2023, "3. Quy mô lớn", "URL trong tài liệu gửi vendor kiểm malware bị lộ cho khách khác của vendor (lỗi tích hợp); dừng gửi, chuyển sang tín hiệu hành vi.", "dropbox-2023-vendor-kiem-link-doc")],
  " Năm 2023, một tích hợp với vendor kiểm link độc làm lộ URL người dùng cho khách khác của vendor, khiến Dropbox chuyển sang phát hiện bằng tín hiệu hành vi [[dropbox-2023-vendor-kiem-link-doc]]."),
 ("github", [(2024, "3. Quy mô lớn", "Chương trình Fundamentals: tier và chủ sở hữu trong YAML của service, scorecard tự áp yêu cầu theo tier và mở issue có SLA.", "github-2024-engineering-fundamentals")],
  " Năm 2024, chuẩn availability/security được áp qua scorecard đọc metadata tier và ownership nằm trong repo mỗi service [[github-2024-engineering-fundamentals]]."),
 ("nubank", [(2023, "3. Quy mô lớn", "NuSeguros: SLO từ lúc thiết kế, vi phạm SLO tự mở ticket, trực theo tuần, playbook do on-call engineer viết, metric root cause tạo mới/đã giải.", "nubank-2023-operational-excellence")],
  " Năm 2023, đơn vị bảo hiểm NuSeguros mô tả vòng vận hành: vi phạm SLO tự sinh ticket, họp mỗi ca trực và theo dõi root cause tạo mới so với đã giải [[nubank-2023-operational-excellence]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 38 (2026-10-20): client/frontend, on-call, kiểm thử, observability hạ tầng lai
C.update({
"bumble": ("Bumble", """Bumble là tập đoàn hẹn hò sở hữu Badoo; nguồn duy nhất trong wiki (5/2019, blog bumble-tech) kể cách backend PHP nguyên khối của Badoo được test khi tính năng lên server trước mọi client hàng tháng: SoftMocks cho code cũ đi kèm quy tắc giới hạn chỗ dùng, bảng tạm trên tmpfs để test DB song song, API test chạy cả trên pre-production với test user cô lập bằng cờ cố định, và cloud chạy test chia chunk theo thời gian đo được đưa cả bộ từ khoảng 12 giờ xuống dưới 22 phút [[bumble-2019-test-cho-hang-tram-phien-ban-client]].""", [
 (2019, "3. Quy mô lớn", "Badoo: SoftMocks, DBMocks, mutation testing, pool test user + QA API, test trên pre-production; 120.000 test từ khoảng 12 giờ xuống dưới 22 phút, chọn test theo coverage.", "bumble-2019-test-cho-hang-tram-phien-ban-client")]),
})
for k, old, new in [
 ("go", "Nguồn duy nhất của dự án Go trong wiki (2023): ", "Năm 2023, "),
]:
    assert old in C[k][1], k
    C[k] = (C[k][0], C[k][1].replace(old, new), C[k][2])
for k, add, story in [
 ("mozilla", [(2014, "3. Quy mô lớn", "Firefox Sync: token xác thực và khoá giải mã dẫn xuất từ passphrase trên máy, khoá không lên server; 4/2014 bỏ ghép khoá thủ công (bài 11/2018).", "mozilla-2018-firefox-sync-private-by-design")],
  " Về thiết kế, Firefox Sync mã hoá dữ liệu sync mà Mozilla không giữ khoá: từ 2014, mật khẩu sinh trên máy cả token xác thực lẫn khoá giải mã, chỉ token lên server [[mozilla-2018-firefox-sync-private-by-design]]."),
 ("github", [(2017, "4. Điều chỉnh", "SDK @octokit/rest: định nghĩa endpoint sinh từ tài liệu mỗi đêm, tách core + plugin, v17 còn 10 dòng (2017–2020, bài 4/2020).", "github-2020-javascript-sdk-48k-dong")],
  " Phía client, SDK JavaScript chính thức được tách từ một package cộng đồng nguyên khối thành core + plugin, định nghĩa endpoint sinh tự động từ tài liệu API (2017–2020) [[github-2020-javascript-sdk-48k-dong]]."),
 ("figma", [(2020, "3. Quy mô lớn", "Bật strictNullChecks cho khoảng 1.162 file: allowlist theo dependency graph, phá vòng hơn 500 file, rồi denylist.", "figma-2020-strict-null-checks")],
  " Năm 2020, frontend TypeScript được chuyển dần sang strict null checks theo thứ tự dependency graph, phải phá một vòng phụ thuộc chiếm gần nửa codebase trước [[figma-2020-strict-null-checks]]."),
 ("discord", [(2022, "4. Điều chỉnh", "App Android sang React Native (2022), rồi tối ưu cho power user: ảo hoá danh sách, emoji picker Android viết lại native, FastestList (bài 3/2025).", "discord-2025-app-mobile-nhanh-hon")],
  " Ở phía client, Android chuyển sang React Native năm 2022 rồi được tối ưu theo người dùng nặng nhất trên máy yếu, có màn hình phải quay lại native [[discord-2025-app-mobile-nhanh-hon]]."),
 ("doximity", [(2026, "4. Điều chỉnh", "Newsfeed iOS UIKit → SwiftUI tăng dần: section trước trong cell UIKit, rồi đảo cầu nối; rollout theo phần trăm người dùng (bài 9/2026).", "doximity-2026-newsfeed-ios-sang-swiftui")],
  " Tháng 9/2026, newsfeed iOS được chuyển sang SwiftUI không có ngày chuyển nhờ feed server-driven và logic tách khỏi view [[doximity-2026-newsfeed-ios-sang-swiftui]]."),
 ("zerodha", [(2015, "4. Điều chỉnh", "App Kite: Android native (2015) → React Native cho iOS (2017) → viết lại bằng Flutter (2018–2019), đội mobile hai người (bài 1/2022).", "zerodha-2022-native-react-native-flutter"),
              (2020, "3. Quy mô lớn", "Giám sát hạ tầng lai (2 DC + AWS): Prometheus mỗi cluster remote write về VictoriaMetrics, Alertmanager tập trung, rule qua CI.", "zerodha-2020-monitoring-prometheus")],
  " Cùng tinh thần ít phụ thuộc, app Kite đi từ Android native qua React Native tới Flutter để còn một codebase cho hai người bảo trì [[zerodha-2022-native-react-native-flutter]], và giám sát hạ tầng lai dùng VictoriaMetrics một binary thay vì Thanos nhiều thành phần [[zerodha-2020-monitoring-prometheus]]."),
 ("booking", [(2017, "3. Quy mô lớn", "Load balancer mất traffic 50 giây: BFD lỡ hello vì kernel thu hồi page cache dồn dập; gốc là curl trong health check làm phình dentry cache.", "booking-2017-troubleshooting-dlb")],
  " Năm 2017, một lần truy vết lỗi trên load balancer cho thấy chính health check (gọi curl) làm phình cache của kernel tới mức khoá mọi CPU vài giây [[booking-2017-troubleshooting-dlb]]."),
 ("soundcloud", [(2021, "3. Quy mô lớn", "On-call tự nguyện có trả phí, rotation nhiều team 8–12 người (khoảng 3 ngày trực/tháng), bàn giao sau khoảng 4 giờ.", "soundcloud-2021-on-call-lanh-manh")],
  " Năm 2021, cách tổ chức on-call được tổng kết: tự nguyện, trả phí, rotation nhiều team cỡ khoảng mười người [[soundcloud-2021-on-call-lanh-manh]]."),
 ("gitlab", [(2020, "3. Quy mô lớn", "Status Page: issue incident → JSON tĩnh trên S3 (ngoài Google Cloud nơi GitLab.com chạy), chọn bình luận công khai.", "gitlab-2020-status-page")],
  " Năm 2020, trang trạng thái incident được sinh tự động từ issue incident và đặt ở cloud khác để sống được khi GitLab.com sập [[gitlab-2020-status-page]]."),
 ("go", [(2025, "3. Quy mô lớn", "testing/synctest (thử nghiệm, Go 1.24): bubble với đồng hồ giả, Wait chờ mọi goroutine bị chặn bền; test đồng thời nhanh và không flaky.", "go-2025-testing-synctest")],
  " Năm 2025, Go 1.24 thêm thử nghiệm `testing/synctest`: goroutine trong một bubble chạy trên đồng hồ giả, để test code đồng thời vừa nhanh vừa deterministic [[go-2025-testing-synctest]]."),
 ("capitalone", [(2020, "3. Quy mô lớn", "Terraform theo Infrastructure-Application pattern cho sáu team, hơn 75 microservice: module có chủ kiến, data source, state locking.", "capitalone-2020-terraform-poka-yoke")],
  " Cũng năm 2020, một đội DevOps/SRE hỗ trợ sáu team bằng module Terraform có chủ kiến mang sẵn mặc định an toàn [[capitalone-2020-terraform-poka-yoke]]."),
 ("etsy", [(2017, "3. Quy mô lớn", "Chất lượng JPEG theo từng ảnh (tìm nhị phân theo SSIM lúc upload): ảnh −25–30%, đỡ chi phí CDN.", "etsy-2017-giam-kich-thuoc-anh")],
  " Sớm hơn, năm 2017, hạ tầng ảnh bỏ chất lượng JPEG cố định để chọn theo từng ảnh, giảm 25–30% dung lượng và chi phí CDN [[etsy-2017-giam-kich-thuoc-anh]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 39 (2026-10-20): nền tảng ML (feature, training, serving, giám sát), agent, build, lỗi client
C.update({
"trendyol": ("Trendyol", """Trendyol là sàn thương mại điện tử Thổ Nhĩ Kỳ; nguồn duy nhất trong wiki (1/2021, blog trendyol-tech) kể team Search đưa mutation testing (PIT) vào pipeline GitLab: chỉ đột biến class đã đổi trong nhánh để vừa vòng CI, kết quả đẩy vào SonarQube để quality gate sẵn có chặn merge, bản đầy đủ chỉ chạy theo yêu cầu [[trendyol-2021-pit-mutation-testing]].""", [
 (2021, "2. Tăng trưởng", "PIT mutation testing trên code đã đổi của mỗi nhánh, gate qua SonarQube; 15 giây đến 2 phút 44 giây mỗi lần.", "trendyol-2021-pit-mutation-testing")]),
})
for k, old, new in [
 ("bumble", "nguồn duy nhất trong wiki (5/2019, blog bumble-tech) kể", "bài 5/2019 trên blog bumble-tech kể"),
 ("paypal", "Nguồn duy nhất của PayPal trong wiki là về tổ chức chứ không về kiến trúc: ", "Nguồn đầu tiên của PayPal trong wiki là về tổ chức: "),
 ("lyft", "Nguồn duy nhất của Lyft trong wiki (2019): ", "Năm 2019, "),
]:
    assert old in C[k][1], k
    C[k] = (C[k][0], C[k][1].replace(old, new), C[k][2])
for k, add, story in [
 ("reddit", [(2021, "4. Điều chỉnh", "Inference ML tách khỏi service Python Minsky thành Gazette Inference Service (Go, Kubernetes), mỗi model một pool riêng, deploy bằng file cấu hình.", "reddit-2021-ml-model-serving")],
  " Năm 2021, inference ML được tách khỏi một service Python dùng chung thành service riêng trên Kubernetes, mỗi model một pool để lỗi, tài nguyên và dependency không còn chung [[reddit-2021-ml-model-serving]]."),
 ("zillow", [(2022, "3. Quy mô lớn", "Nền tảng serving ML: online flow cùng cú pháp Metaflow, backend Knative + KServe (autoscale theo concurrency, activator, queue-proxy); latency −20–40% theo Zillow.", "zillow-2022-ml-model-serving")],
  " Năm 2022, nền tảng AI cho phép người làm model tự deploy model thành service bằng một flow Python, trên Knative/KServe chọn vì ML serving là CPU-bound và tải mỗi request chênh nhau nhiều [[zillow-2022-ml-model-serving]]."),
 ("lyft", [(2017, "3. Quy mô lớn", "Feature Service (Q4 2017): feature định nghĩa bằng SQL, nạp batch (Flyte) và stream (Flink), DynamoDB + Redis cho tra cứu, nhân bản sang Hive cho training (bài 3/2021).", "lyft-2021-ml-feature-serving"),
           (2021, "3. Quy mô lớn", "LyftLearn trên Kubernetes: notebook lên trong vài giây, container model có version, train song song theo tham số, chi phí mỗi lần train hiện cho người dùng.", "lyft-2021-lyftlearn-training-kubernetes")],
  " Nền tảng ML gồm Feature Service từ cuối 2017, một định nghĩa feature cho cả training lẫn serving [[lyft-2021-ml-feature-serving]], và LyftLearn trên Kubernetes cho training và batch prediction, không giới hạn thư viện mỗi team [[lyft-2021-lyftlearn-training-kubernetes]]."),
 ("dropbox", [(2025, "4. Điều chỉnh", "Feature store cho ranking của Dash: Feast + Dynovault, phục vụ viết lại Python → Go (p95 25–35 ms), batch chỉ ghi bản ghi đã đổi (> 1 giờ → < 5 phút).", "dropbox-2025-feature-store-dash")],
  " Năm 2025, feature store cho ranking của Dash ghép Feast với kho tương thích DynamoDB tự làm, và viết lại đường phục vụ bằng Go vì GIL của Python [[dropbox-2025-feature-store-dash]]."),
 ("paypal", [(2021, "3. Quy mô lớn", "Quokka: CI/CD cho model chống gian lận + audit pool shadow trên traffic production lấy mẫu; không còn rollback do model lỗi (theo PayPal).", "paypal-2021-ml-model-ci-cd-shadow")],
  " Về kiến trúc, model chống gian lận được tách khỏi lịch phát hành của code và qua một pool shadow nhận traffic thật trước khi tham gia quyết định (2021) [[paypal-2021-ml-model-ci-cd-shadow]]."),
 ("yelp", [(2026, "4. Điều chỉnh", "Training Orchestrator: cấu hình Pydantic khai báo step và phụ thuộc, kiểm schema giữa step, chạy local, ghi cấu hình vào MLflow để tái lập.", "yelp-2026-training-orchestrator")],
  " Tháng 7/2026, việc train model được chuẩn hoá bằng một orchestrator khai báo thay cho script Spark riêng của từng team [[yelp-2026-training-orchestrator]]."),
 ("doordash", [(2021, "3. Quy mô lớn", "Giám sát model drift: template SQL trên prediction log → metric Prometheus, Grafana, alert trong Terraform; phủ mọi model không cần đăng ký.", "doordash-2021-giam-sat-model-drift")],
  " Năm 2021, model drift được giám sát mặc định cho mọi model bằng chính hạ tầng Prometheus/Grafana của đội observability [[doordash-2021-giam-sat-model-drift]]."),
 ("nubank", [(2022, "3. Quy mô lớn", "Thực hành alert cho model real-time: giá trị kỳ vọng + khung thời gian, link hành động, chỉnh/ack tại alert, heartbeat, ngưỡng cỡ mẫu.", "nubank-2022-alert-ml-realtime")],
  " Năm 2022, kinh nghiệm alert cho model real-time (sai mà không lỗi) được tổng hợp thành quy tắc viết alert [[nubank-2022-alert-ml-realtime]]."),
 ("openai", [(2026, "4. Điều chỉnh", "Symphony: board Linear làm control plane cho Codex, mỗi issue mở luôn có một agent chạy; open source dạng SPEC.md (năm theo Wayback).", "openai-2026-symphony")],
  " Năm 2026, một team để Codex viết toàn bộ code rồi dựng Symphony để điều phối agent theo issue thay vì theo phiên tương tác [[openai-2026-symphony]]."),
 ("render", [(2026, "3. Quy mô lớn", "Bài khái niệm: ứng dụng agent cần queue, idempotency, saga, workflow engine deterministic; giới thiệu Render Workflows.", "render-2026-ha-tang-ung-dung-agent")],
  " Tháng 7/2026, một bài khái niệm trình bày ứng dụng agent như hệ phân tán: tách run khỏi request, idempotency và saga, workflow engine deterministic [[render-2026-ha-tang-ung-dung-agent]]."),
 ("rust", [(2025, "4. Điều chỉnh", "Đổi trình tự bootstrap: tải cả rustc lẫn std beta dựng sẵn, std chỉ cần dựng bằng một compiler, rebase không dựng lại tất cả.", "rust-2025-bootstrap-compiler")],
  " Năm 2025, trình tự bootstrap của compiler được đổi để std chỉ phải dựng bằng một compiler, bỏ phần lớn `cfg(bootstrap)` và cho cache dùng lại khi rebase [[rust-2025-bootstrap-compiler]]."),
 ("bumble", [(2018, "3. Quy mô lớn", "Gelato: hệ thu lỗi client tự host thay HockeyApp và hệ JS trên MySQL; LSD queue, Elasticsearch, ReTrace/Symbolic, so lỗi giữa hai phiên bản (bài 12/2020).", "bumble-2020-error-tracking-client")],
  " Từ 2018, lỗi client của web và app được gom về Gelato, hệ tự host thay HockeyApp sau khi Microsoft đổi luật, với bản tổng hợp lỗi theo phiên bản là một bước của phát hành [[bumble-2020-error-tracking-client]]."),
 ("ebay", [(2023, "3. Quy mô lớn", "Similarity Engine: ANN (HNSW/ScaNN) trên 1,7 tỉ listing, shard + hot swap + cập nhật gần thời gian thực, filter trong đồ thị có trần bước; p95 12 ms.", "ebay-2023-similarity-engine")],
  " Năm 2023, một engine vector similarity tìm listing giống nhau trên toàn bộ 1,7 tỉ listing, lọc thuộc tính ngay trong lúc duyệt đồ thị HNSW [[ebay-2023-similarity-engine]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 39b (2026-10-20): ba bài Salesforce còn lại trong sheet
for k, add, story in [
 ("salesforce", [(2026, "3. Quy mô lớn", "Cá nhân hoá mobile real-time trên iOS/Android/React Native/Flutter: content zone gắn một lần, cấu hình qua CDN, định danh ở server (bài 9/2026).", "salesforce-2026-ca-nhan-hoa-mobile-realtime"),
                 (2026, "3. Quy mô lớn", "Agentforce Health Monitoring: metric khả dụng đầu–cuối cho agent hỏng âm thầm, ghép telemetry từ 5–6 chỗ, alert từ khoảng 20 phút xuống vài phút (bài 9/2026).", "salesforce-2026-agent-observability"),
                 (2026, "3. Quy mô lớn", "Assistive Authoring: LLM sinh prompt template trong ranh giới deterministic (router + guard, server gắn ID, grounding theo quyền làm allowlist, output chỉ là nháp) (bài 9/2026).", "salesforce-2026-prompt-template-tat-dinh")],
  " Cũng tháng 9/2026, ba bài về sản phẩm AI và client: cá nhân hoá trên bốn stack mobile mà không cần phát hành app [[salesforce-2026-ca-nhan-hoa-mobile-realtime]], giám sát agent bằng metric khả dụng đầu–cuối vì metric thành phần vẫn xanh khi agent không trả lời [[salesforce-2026-agent-observability]], và giữ định tuyến, định danh, quyền đọc dữ liệu ngoài tay LLM khi sinh prompt template [[salesforce-2026-prompt-template-tat-dinh]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 40 (2026-10-20): 26 bài Uber 2026 từ sheet 'Thu thập thủ công'
for k, add, story in [
 ("uber", [(2015, '3. Quy mô lớn', 'Hudi: ACID, index + upsert, đọc tăng dần cho data lake; 2026: 19.500 dataset, 6 nghìn tỉ dòng/ngày, Metadata Table, Record Index thay HBase (bài 1/2026).', 'uber-2026-hudi-data-lake-nghin-ty-ban-ghi'), (2016, '3. Quy mô lớn', 'Gulfstream: money order bất biến, tổng bằng không, bút toán kép, số dư strong consistency trên DynamoDB; 10 năm không kiến trúc lại (bài 8/2026).', 'uber-2026-payments-platform-10-nam'), (2022, '3. Quy mô lớn', 'Data lake active-passive dồn nhân bản DR vào HiveSync (250 TB → 1 PB/ngày); sửa Distcp, năng lực ×5, chuyển 306 PB lên cloud (bài 1/2026).', 'uber-2026-nhan-ban-du-lieu-petabyte'), (2023, '3. Quy mô lớn', 'Tài khoản thanh toán nóng: gom batch 250 ms, một đọc một ghi mỗi lô, trên 30 cập nhật/giây/tài khoản (bài 3/2026).', 'uber-2026-xu-ly-tai-khoan-thanh-toan'), (2023, '4. Điều chỉnh', 'Failover lấy capacity từ tier thấp; CRD ServiceScale cho nhiều orchestrator scale cùng workload (bài 9/2026).', 'uber-2026-nhieu-horizontal-scaling-controller'), (2025, '3. Quy mô lớn', 'Error ownership chặn retry storm: chỉ retry ở hop trên chủ lỗi; incident 18/11/2025 tránh khoảng 9,5 triệu request thừa (bài 9/2026).', 'uber-2026-chong-retry-storm'), (2025, '3. Quy mô lớn', 'Superuser Gateway: lệnh quyền cao qua PR, CI, người duyệt, backend giữ credential (từ cuối 2025, bài 2/2026).', 'uber-2026-superuser-gateway'), (2026, '3. Quy mô lớn', 'uForwarder: consumer proxy Kafka đẩy qua gRPC, gỡ head-of-line blocking chủ động, cô lập theo zone bằng header.', 'uber-2026-uforwarder-kafka-consumer-proxy'), (2026, '3. Quy mô lớn', 'Global Rate Limiter trong service mesh: drop theo tỉ lệ do control plane tính, khoảng 80 triệu request/giây; limit tự sinh từ traffic.', 'uber-2026-he-thong-rate-limiting'), (2026, '4. Điều chỉnh', 'Tách database Hive nguyên khối (16.000 dataset) theo domain bằng đổi con trỏ trong Metastore, sync metadata hai chiều.', 'uber-2026-database-federation-hive'), (2026, '4. Điều chỉnh', 'JUnit 4 → 5 bằng OpenRewrite trên Bazel: 75.000 class trong 4 tháng; thử AI cho migration không thành.', 'uber-2026-migrate-junit'), (2026, '3. Quy mô lớn', 'Semantic search Uber Eats: k mỗi shard, int7, Matryoshka; blue/green hai cột trong một index, kiểm model ID lúc phục vụ.', 'uber-2026-delivery-search-platform'), (2026, '3. Quy mô lớn', 'gRPC native trong OpenSearch (upstream): Bulk M3 p99 −60%, vector search p50 −53%.', 'uber-2026-grpc-opensearch'), (2026, '4. Điều chỉnh', 'Docstore/Schemaless: từ quota Redis ở query engine sang Cinnamon có ưu tiên + PID ở storage node; throughput dưới quá tải +80%.', 'uber-2026-quan-ly-tai-database'), (2026, '3. Quy mô lớn', 'Office network khoảng 5.000 thiết bị: Ansible ghi đè cấu hình về golden config mỗi đêm.', 'uber-2026-ansible-corporate-network'), (2026, '4. Điều chỉnh', 'Stack goroutine khởi đầu 32 KB qua patch runtime; một service CPU −16%.', 'uber-2026-stack-allocation-go'), (2026, '4. Điều chỉnh', 'Kho artifact tự host → SaaS + proxy xác thực có điều kiện, egress −99%.', 'uber-2026-artifact-storage'), (2026, '3. Quy mô lớn', 'Data Abstraction Layer cho báo cáo quảng cáo: bảng logic → bảng vật lý theo cửa sổ sẵn có; báo cáo mới dưới hai ngày.', 'uber-2026-data-abstraction-layer'), (2026, '3. Quy mô lớn', 'Verify with Wallet: phạm vi theo use case thực thi ở server, kiểm mật mã ISO 18013-5, xoay vòng chứng chỉ gốc.', 'uber-2026-verify-wallet-dinh-danh'), (2026, '3. Quy mô lớn', 'COUNT(DISTINCT) chính xác vượt giới hạn 2 GB của JVM bằng bitmap chia 65.536 khúc; backfill −65%.', 'uber-2026-count-distinct-chinh-xac'), (2026, '4. Điều chỉnh', 'Export (DSAR) quét toàn lịch sử giữ file hot; sắp xếp + thống kê cột Hudi để cắt file.', 'uber-2026-export-workload-tiet-kiem'), (2026, '4. Điều chỉnh', 'Software Factory: hơn 70% PR do agent, người dùng ×7 trong khi chi AI ổn định; chọn model theo benchmark, cắt token.', 'uber-2026-software-factory'), (2026, '4. Điều chỉnh', 'Latency search Uber Eats giảm một nửa: metric ATF, tách hydration, hedging, agent tối ưu latency.', 'uber-2026-uber-eats-search-pipeline'), (2026, '3. Quy mô lớn', 'Phân tích phụ thuộc fail-close bằng middleware yarpc đếm mọi lỗi thay cho trace lấy mẫu.', 'uber-2026-phan-tich-phu-thuoc-service-mesh'), (2026, '3. Quy mô lớn', 'Feature logging thay feature offline: lệch từ trên 10% xuống 0% ở 8 triệu QPS.', 'uber-2026-feature-consistency-ml'), (2026, '3. Quy mô lớn', 'MCP Gateway: hơn 800 server, 5.000 tool sinh từ IDL, tắt mặc định, phân quyền theo loại caller gồm agent.', 'uber-2026-mcp-gateway')],
  ' Năm 2026 Uber đăng loạt bài về nhiều tầng của hệ. Dữ liệu: Hudi từ khoảng 2015 đưa ACID và upsert vào data lake, nay 19.500 dataset [[uber-2026-hudi-data-lake-nghin-ty-ban-ghi]]; chuyển lake sang active-passive năm 2022 dồn nhân bản DR vào HiveSync [[uber-2026-nhan-ban-du-lieu-petabyte]]; database Hive nguyên khối được tách theo domain bằng đổi con trỏ [[uber-2026-database-federation-hive]]; COUNT(DISTINCT) chính xác vượt giới hạn 2 GB của JVM [[uber-2026-count-distinct-chinh-xac]]; query export toàn lịch sử được làm rẻ bằng sắp xếp và thống kê cột [[uber-2026-export-workload-tiet-kiem]]; một abstraction layer dữ liệu cho báo cáo quảng cáo [[uber-2026-data-abstraction-layer]]. Độ tin cậy: rate limit chuyển vào service mesh [[uber-2026-he-thong-rate-limiting]], bảo vệ quá tải DB chuyển xuống storage node với ưu tiên và PID [[uber-2026-quan-ly-tai-database]], error ownership chặn retry storm (incident 18/11/2025) [[uber-2026-chong-retry-storm]] dựa trên phân tích phụ thuộc fail-close [[uber-2026-phan-tich-phu-thuoc-service-mesh]], consumer proxy Kafka [[uber-2026-uforwarder-kafka-consumer-proxy]], và nhiều controller scale một workload để failover lấy capacity của tier thấp [[uber-2026-nhieu-horizontal-scaling-controller]]. Thanh toán: Gulfstream từ 2016 dựa trên money order bất biến và tổng bằng không [[uber-2026-payments-platform-10-nam]], tài khoản nóng giải bằng gom batch 250 ms [[uber-2026-xu-ly-tai-khoan-thanh-toan]]. Search: semantic search có blue/green hai cột [[uber-2026-delivery-search-platform]], gRPC trong OpenSearch [[uber-2026-grpc-opensearch]], latency giảm một nửa [[uber-2026-uber-eats-search-pipeline]]; feature logging cho ML [[uber-2026-feature-consistency-ml]]. Công cụ và bảo mật: JUnit 5 bằng OpenRewrite [[uber-2026-migrate-junit]], kho artifact lên SaaS [[uber-2026-artifact-storage]], stack Go 32 KB [[uber-2026-stack-allocation-go]], Ansible cho office network [[uber-2026-ansible-corporate-network]], Superuser Gateway [[uber-2026-superuser-gateway]], Verify with Wallet [[uber-2026-verify-wallet-dinh-danh]]. Agent: hơn 70% PR do agent, chi phí giữ ổn định bằng chọn model theo benchmark và cắt token [[uber-2026-software-factory]], tool cho agent qua MCP Gateway [[uber-2026-mcp-gateway]].'),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 41 (2026-10-20): kiểm thử trên pipeline, secret, nền tảng ML (gộp model, forecast, kiểm duyệt, graph), embedding search, tracing async
C.update({
"tokio": ("Tokio", """Tokio là async runtime open source cho Rust, không phải một công ty; nguồn duy nhất trong wiki (8/2019) giới thiệu thư viện `tracing` (trước tên `tokio-trace`): trong runtime async một thread chạy xen kẽ nhiều task nên thứ tự log không còn chỉ ra ngữ cảnh, và ngữ cảnh được mang tường minh bằng span lồng nhau có field, với API instrumentation tách khỏi bộ thu (Subscriber) [[tokio-2019-diagnostics-tracing]].""", [
 (2019, "2. Tăng trưởng", "Thư viện `tracing`: span + event + field có kiểu thay log tuần tự cho code async; Subscriber là điểm mở rộng; đổi bộ lọc lúc chạy.", "tokio-2019-diagnostics-tracing")]),
})
for k, old, new in [
 ("trendyol", "nguồn duy nhất trong wiki (1/2021, blog trendyol-tech) kể", "bài 1/2021 trên blog trendyol-tech kể"),
 ("slalom", "Nguồn duy nhất của Slalom Build (công ty tư vấn) trong wiki là bài đề xuất", "Nguồn đầu tiên của Slalom Build (công ty tư vấn) trong wiki là bài đề xuất"),
]:
    assert old in C[k][1], k
    C[k] = (C[k][0], C[k][1].replace(old, new), C[k][2])
for k, add, story in [
 ("trendyol", [(2020, "2. Tăng trưởng", "Component test trong GitLab CI: Docker Compose dựng service + Couchbase + WireMock giả API ngoài, test hỏng thì dừng pipeline; mục tiêu giảm Lead Time.", "trendyol-2020-acceptance-test-tren-ci")],
  " Trước đó (6/2020), một scrum team khác đưa component test vào pipeline: service chạy với Couchbase dựng sẵn và API ngoài giả bằng WireMock trong Docker Compose, để lỗi do môi trường chung không còn kéo dài Lead Time [[trendyol-2020-acceptance-test-tren-ci]]."),
 ("slalom", [(2017, "2. Tăng trưởng", "Ba mức quản lý secret; hai kiến trúc cho khách: git-crypt + Jenkins + Chef Vault (làm mới quyền 5 phút/lần), rồi HashiCorp Vault với token lấy trước khi Chef chạy.", "slalom-2017-kien-truc-quan-ly-secret"),
             (2019, "2. Tăng trưởng", "Bài quan điểm + bốn ca khách hàng: đưa test API/UI/tích hợp vào pipeline bằng runner gộp, Jenkins có Chrome, DB in-memory, refactor monolith desktop thành module.", "slalom-2019-test-automation-tren-pipeline")],
  " Năm 2017 họ trình bày ba mức quản lý secret và hai kiến trúc đã dựng cho khách, từ git-crypt cộng Chef Vault lên HashiCorp Vault [[slalom-2017-kien-truc-quan-ly-secret]]; năm 2019, bốn ca đưa test tự động ngoài unit test vào pipeline, trong đó rào cản chủ yếu là khả thi kỹ thuật nhỏ và kiến trúc không có module [[slalom-2019-test-automation-tren-pipeline]]."),
 ("bumble", [(2021, "3. Quy mô lớn", "Rude Message Detector: XLM-R đa ngôn ngữ trên hạ tầng serving TensorFlow, tokenizer thành layer trong graph, GPU hai zone + dynamic batching, cổng validation offline (bài 11/2021).", "bumble-2021-kiem-duyet-tin-nhan-phan-1")],
  " Năm 2021, đội Data Science đưa một model kiểm duyệt tin nhắn đa ngôn ngữ lên hạ tầng serving sẵn có, với cổng phát hành là validation offline vì tin độc hại quá hiếm để đo trên traffic thật [[bumble-2021-kiem-duyet-tin-nhan-phan-1]]."),
 ("netflix", [(2023, "4. Điều chỉnh", "Gộp nhiều model recommendation/search thành một model multi-task; cùng model triển khai ở nhiều môi trường theo use case sau một API chung.", "netflix-2023-gop-model-recommendation")],
  " Năm 2023, nhiều model recommendation và search riêng cho từng use case được gộp thành một model multi-task với một pipeline offline và một API chung, mỗi use case vẫn có môi trường triển khai riêng [[netflix-2023-gop-model-recommendation]]."),
 ("spotify", [(2020, "3. Quy mô lớn", "Hạ tầng forecast người dùng theo thị trường: tune song song trên Dataflow (vài tháng → vài giờ), chạy hằng tuần + theo yêu cầu, ba nhánh thị trường (bài 6/2022).", "spotify-2022-ha-tang-forecast")],
  " Năm 2020, forecast người dùng theo thị trường được chuyển từ một máy sang pipeline song song chạy hằng tuần, với lõi model kiểm soát chặt và phần rìa cho thử nhanh [[spotify-2022-ha-tang-forecast]]."),
 ("paypal", [(2021, "3. Quy mô lớn", "Graph DB real-time tự xây (Gremlin trên Aerospike, khoảng 1 triệu QPS, 2 bước nhảy ~10 ms), nạp bằng event + batch; ba tầng real-time/interactive/analytics (bài 12/2021).", "paypal-2021-graph-database-chong-gian-lan")],
  " Feature cho các model đó phần lớn đến từ một graph database real-time tự xây, vì vendor không đạt yêu cầu scale và latency (12/2021) [[paypal-2021-graph-database-chong-gian-lan]]."),
 ("instacart", [(2022, "3. Quy mô lớn", "Embedding-based retrieval: model hai tháp, FAISS/ANN rebuild hằng ngày, embedding query lấy từ feature store; bổ sung cho keyword và danh mục.", "instacart-2022-embeddings-search")],
  " Năm 2022, search thêm nguồn ứng viên bằng embedding (model hai tháp, index ANN rebuild hằng ngày) cạnh retrieval theo từ khoá và danh mục [[instacart-2022-embeddings-search]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 42 (2026-10-20): service discovery Dubbo 3, search ảnh/vector, graph DB qua Kafka, feed realtime, cache bytecode, builtin V8, API v2 của Go, forecast/đấu giá
C.update({
"getstream": ("Stream (GetStream)", """Stream là nhà cung cấp API feed, chat và video; nguồn duy nhất trong wiki (9/2026) là bài tiếp thị cho app giao dịch nhưng có mô tả kiến trúc: feed fan-out on read có cache kết quả trong TiKV với cursor theo từng nguồn, nhiều cache layer chống stampede, chat qua edge, video cascade SFU, kèm benchmark tự chạy [[getstream-2026-realtime-trading]].""", [
 (2026, "3. Quy mô lớn", "Materialized feed (pull + cache trong TiKV, cursor theo nguồn), singleflight, cuckoo filter, edge cho chat, SFU cascade; benchmark 4,5 triệu user đồng thời, đọc p50 khoảng 15 ms (tự đo).", "getstream-2026-realtime-trading")]),
"microsoft": ("Microsoft", """Nguồn duy nhất của Microsoft trong wiki (3/2021) là một job batch của đội Commercial Software Engineering làm cùng UCL: chấm độ giống TF-IDF cho tới 1,5 triệu bài báo, từ 16 giây mỗi bài xuống giảm 99,96% bằng cách gom mọi bài của mọi review vào một ma trận thưa và đo khoảng 20 cấu hình trước khi dùng Spark [[microsoft-2021-text-similarity]].""", [
 (2021, "2. Tăng trưởng", "Text similarity: ma trận thưa toàn cục, một phép nhân mỗi bài; 16 s → giảm 99,96%; cộng Spark, 500.000 bài dưới hai giờ.", "microsoft-2021-text-similarity")]),
})
for k, old, new in [
 ("amazon", "Hiện mới có một nguồn, về deploy: khi chuyển", "Nguồn đầu tiên là về deploy: khi chuyển"),
]:
    assert old in C[k][1], k
    C[k] = (C[k][0], C[k][1].replace(old, new), C[k][2])
for k, add, story in [
 ("alibaba", [(2021, "4. Điều chỉnh", "Kế hoạch Dubbo 3.0 hợp nhất HSF: khám phá service theo ứng dụng (metadata center để client cũ/mới cùng chạy), Triple trên HTTP/2, Thin SDK và Proxyless Mesh (bài 10/2021).", "alibaba-2021-tien-hoa-dubbo-3")],
  " Kế hoạch của cuộc chuyển đó (10/2021) giải thích vì sao: đăng ký theo interface làm mỗi lần release sinh hàng nghìn thay đổi trên registry, nên Dubbo 3.0 chuyển sang theo ứng dụng, với metadata layer để client cũ và mới cùng chạy [[alibaba-2021-tien-hoa-dubbo-3]]."),
 ("dropbox", [(2021, "3. Quy mô lớn", "Search ảnh theo nội dung: vector theo lớp của classifier + word vector, làm thưa (top 10/top 50) để chạy trên inverted index của Nautilus; index mỗi ảnh khoảng 500 byte.", "dropbox-2021-image-search")],
  " Năm 2021, search ảnh theo nội dung được làm thưa để chạy trên chính search engine sẵn có thay vì dựng kho vector riêng [[dropbox-2021-image-search]]."),
 ("doximity", [(2022, "2. Tăng trưởng", "Neo4j cạnh Rails: đọc trực tiếp, ghi qua Kafka với upsert idempotent, node stub cho thứ tự lệch, compacted topic (bài 8/2022).", "doximity-2022-tich-hop-neo4j")],
  " Cùng năm 2022, graph DB Neo4j được đưa vào sau Kafka: ghi bất đồng bộ, idempotent, chịu được thứ tự lệch, để lỗi của kho phụ không rollback transaction web [[doximity-2022-tich-hop-neo4j]]."),
 ("v8", [(2017, "4. Điều chỉnh", "CodeStubAssembler: builtin viết bằng C++ sinh IR máy của TurboFan thay cho assembly viết tay theo từng kiến trúc.", "v8-2017-codestubassembler"),
         (2019, "3. Quy mô lớn", "Code cache hai tầng (Isolate cache theo nội dung, cache trên đĩa gắn HTTP cache theo URL) và các cách làm nguội cache.", "v8-2019-code-caching")],
  " Hai nguồn sớm hơn kể phía còn lại của cùng bài toán khởi động: năm 2017 builtin chuyển từ assembly viết tay cho từng kiến trúc sang CodeStubAssembler sinh IR của TurboFan [[v8-2017-codestubassembler]]; năm 2019 code cache hai tầng bỏ qua compile ở lần tải thứ ba, đổi lại bị vô hiệu theo URL và theo cả script [[v8-2019-code-caching]]."),
 ("etsy", [(2021, "3. Quy mô lớn", "Đấu giá quảng cáo theo ngữ cảnh: PC-CVR từ batch mỗi ngày sang dự đoán lúc request (tới 12.000/giây); A/B test khó cô lập vì chung ngân sách (bài 3/2021).", "etsy-2021-he-dau-gia-quang-cao")],
  " Năm 2021, giá thầu quảng cáo chuyển từ điểm tính mỗi ngày sang dự đoán theo ngữ cảnh lúc request [[etsy-2021-he-dau-gia-quang-cao]]."),
 ("amazon", [(2008, "4. Điều chỉnh", "Forecast nhu cầu: time series vá theo ngoại lệ → random forest chung (SQRF) → neural network trên quantile loss → MQ-RNN/CNN → MQTransformer 2020 (bài 2021).", "amazon-2021-lich-su-forecast")],
  " Nguồn thứ hai (2021) kể hệ forecast nhu cầu đi từ time series vá bằng một thành phần cho mỗi ngoại lệ tới một model hợp nhất, mỗi bước chỉ được thay khi bản mới thắng bản đang chạy trên đúng metric quyết định [[amazon-2021-lich-su-forecast]]."),
 ("doordash", [(2022, "3. Quy mô lớn", "Search mở sang nhiều ngành: indexing thế hệ mới (incremental cho cập nhật gấp), federate-then-blend, thử Lucene tự vận hành thay ES bản host; LTR đầu tiên mất hơn sáu tháng để deploy (bài 5/2022).", "doordash-2022-product-search")],
  " Năm 2022, search viết cho đồ ăn được dựng lại để mở sang tạp hoá và các ngành khác: tìm từng ngành rồi trộn, index tăng dần cho cập nhật gấp, và thử rời Elasticsearch bản host [[doordash-2022-product-search]]."),
 ("canva", [(2025, "3. Quy mô lớn", "Reverse image search thay ảnh hết bản quyền trong template: DINOv2 + vector DB bên ngoài trên hơn 150 triệu ảnh, người duyệt ở cuối.", "canva-2025-reverse-image-search")],
  " Năm 2025, việc thay ảnh hết hạn bản quyền trong template được tự động hoá bằng image-to-image search trên vector DB bên ngoài, sau khi loại các hệ sẵn có [[canva-2025-reverse-image-search]]."),
 ("go", [(2012, "4. Điều chỉnh", "math/rand bị khoá bởi tương thích (kể cả chuỗi số theo seed); Go 1.20 tự seed + bộ sinh theo thread; math/rand/v2 ở Go 1.22 chạy song song v1 (bài 5/2024).", "go-2024-math-rand-v2")],
  " Năm 2024, bài về `math/rand/v2` đặt nguyên tắc đổi thư viện chuẩn khi bị ràng buộc tương thích: sửa v1 tới mức có thể, rồi mới ra v2 chạy song song với v1 [[go-2024-math-rand-v2]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 43 (2026-10-20): Mercari Global App (modular monolith), stack Medium, ML thế hệ đầu (Lyft, Instacart, Yelp), runtime/thư viện (Go Playground, Tokio, Rust, Vitess, PyTorch)
C.update({
"pytorch": ("PyTorch", """PyTorch là dự án open source (Meta/Linux Foundation); nguồn duy nhất trong wiki (10/2026) kể việc gộp giải mã/mã hoá media trùng lặp ở TorchVision và TorchAudio vào TorchCodec, thu hẹp hai thư viện về transform và dùng ABI ổn định để tách lịch phát hành khỏi PyTorch [[pytorch-2026-media-processing]].""", [
 (2024, "4. Điều chỉnh", "Gộp media I/O vào TorchCodec (bài 10/2026, quá trình khoảng hai năm), deprecate API cũ, ABI ổn định tách lịch phát hành.", "pytorch-2026-media-processing")]),
})
for k, old, new in [
 ("tokio", "nguồn duy nhất trong wiki (8/2019) giới thiệu", "bài 8/2019 giới thiệu"),
]:
    assert old in C[k][1], k
    C[k] = (C[k][0], C[k][1].replace(old, new), C[k][2])
for k, add, story in [
 ("mercari", [(2017, "3. Quy mô lớn", "Monolith → microservices theo strangler pattern, hơn 100 service lên cloud; lõi giao dịch, vận chuyển vẫn ở monolith vì không chuyển dữ liệu (tự đánh giá năm 2025).", "mercari-2025-nen-tang-cho-global-app"),
              (2025, "4. Điều chỉnh", "Global App: nền tảng toàn cầu lai mở rộng/xây lại; modular monolith một binary, module bật/tắt để deploy tách, tầng phụ thuộc một chiều, 18 module; AlloyDB dùng chung cluster.", "mercari-2025-ha-tang-global-app"),
              (2025, "3. Quy mô lớn", "Đơn hàng: lifecycle theo mặt hàng, saga có điều phối (Magician của Merpay) với giao dịch bù.", "mercari-2025-order-management-global"),
              (2025, "3. Quy mô lớn", "Chọn DB: ma trận 11 tiêu chí + YCSB; AlloyDB làm DB chính, Spanner cho phần cần nhất quán toàn cầu.", "mercari-2025-benchmark-database-global-app"),
              (2024, "3. Quy mô lớn", "ID toàn cầu: tài khoản mới ngoài monolith PHP + reconciler, kiểm soát theo vùng ở hai lớp, step-up AAL/IAL (bài 10/2025).", "mercari-2025-global-identity-platform")],
  " Năm 2025, series Global App kể lại cả chặng đường: monolith được tách theo strangler pattern nhưng lõi giao dịch và vận chuyển ở lại vì dữ liệu không được chuyển, microservices nhiều và khác nhau làm chi phí vận hành cao [[mercari-2025-nen-tang-cho-global-app]]; nền tảng toàn cầu mới vì thế là modular monolith tách deploy được [[mercari-2025-ha-tang-global-app]], với đơn hàng chạy bằng saga [[mercari-2025-order-management-global]], AlloyDB chọn qua benchmark [[mercari-2025-benchmark-database-global-app]] và nền tảng ID được mở rộng thay vì xây lại [[mercari-2025-global-identity-platform]]."),
 ("medium", [(2012, "2. Tăng trưởng", "Stack lúc ra mắt (Node, DynamoDB, SQS) → khoảng 2016: khoảng một chục service, Redis trước Dynamo vì hot key, Aurora, Neo4j, Redshift + Conduit, CDN nhiều nhà cung cấp giữ hot cache (năm ước lượng).", "medium-2016-tech-stack")],
  " Bài tổng quan stack khoảng 2016 cho thấy hệ lớn lên theo từng vấn đề: Redis trước DynamoDB vì hot key, Aurora và Neo4j cho kiểu truy vấn khác, và khoảng một chục service tách theo tần suất thay đổi chung [[medium-2016-tech-stack]]."),
 ("walmart", [(2020, "3. Quy mô lớn", "Retail Graph: trích/liên kết thực thể batch trên Hadoop, nạp vào Cosmos DB (LPG), làm từng danh mục.", "walmart-2020-retail-graph")],
  " Năm 2020, một knowledge graph sản phẩm được dựng theo kiến trúc tiến hoá được: thư viện dùng cả qua API lẫn Hive UDF, kết quả nạp vào kho đồ thị [[walmart-2020-retail-graph]]."),
 ("trivago", [(2021, "3. Quy mô lớn", "Pipeline gallery ảnh AWS → GCP: Dataflow điều phối bằng Cloud Function, CDC bằng so snapshot, kiểm bất biến trước khi stream.", "trivago-2021-image-gallery-pipeline")],
  " Năm 2021, pipeline gallery ảnh được thiết kế lại khi chuyển sang GCP, chỉ stream phần đổi bằng so snapshot [[trivago-2021-image-gallery-pipeline]]."),
 ("yelp", [(2019, "2. Tăng trưởng", "Dự đoán thời gian chờ: Spark train, Python + model server Java phục vụ, feature blueprint, dark launch rồi rollout chậm.", "yelp-2019-du-doan-thoi-gian-cho")],
  " Năm 2019, hệ dự đoán thời gian chờ nhà hàng đưa model qua dark launch trước khi rollout, vì dự đoán làm đổi chính hành vi khách [[yelp-2019-du-doan-thoi-gian-cho]]."),
 ("instacart", [(2018, "2. Tăng trưởng", "Thế hệ đầu dự đoán còn hàng: 200 triệu món mỗi 60 phút, XGBoost, tối ưu pipeline chấm điểm (bài 12/2018).", "instacart-2018-du-doan-availability")],
  " Trước kiến trúc 2023, thế hệ đầu (12/2018) chấm 200 triệu món mỗi giờ bằng một job batch mà bottleneck là pipeline chấm điểm [[instacart-2018-du-doan-availability]]."),
 ("lyft", [(2018, "3. Quy mô lớn", "Chống gian lận: hệ số chép tay → GBDT serialize → TensorFlow; tách decision service nguyên khối (bài 7/2018).", "lyft-2018-fraud-shallow-sang-deep")],
  " Trước các nền tảng ML 2021, đội Fraud (2018) đã thấy hạ tầng giới hạn model: hệ số logistic regression chép tay vào code, rồi phải serialize GBDT và tách decision service nguyên khối [[lyft-2018-fraud-shallow-sang-deep]]."),
 ("go", [(2010, "2. Tăng trưởng", "Playground: code người dùng trong Native Client, đồng hồ giả trong scheduler, file system và network giả, output phát lại theo nhịp (bài 12/2013).", "go-2013-go-playground")],
  " Sớm hơn cả (12/2013), Playground chạy code không tin cậy trong sandbox và giả lập thời gian, file, network ngay trong runtime [[go-2013-go-playground]]."),
 ("vitess", [(2021, "4. Điều chỉnh", "vtprotobuf: plugin cạnh trình sinh Protobuf APIv2 thay fork Gogo không còn bảo trì, thêm memory pool; CPU unmarshal 7,17 s → 0,63 s trên VReplication.", "vitess-2021-protobuf-generator-go")],
  " Năm 2021, nâng Protobuf APIv2 làm CPU tăng tới 19%, nên Vitess viết trình sinh code tối ưu dạng plugin chạy cạnh upstream thay vì giữ fork bị bỏ rơi [[vitess-2021-protobuf-generator-go]]."),
 ("tokio", [(2018, "2. Tăng trưởng", "Tokio reform: tách reactor khỏi executor, event loop mặc định; facade + crate con có mức ổn định, phát hành ít làm vỡ hệ sinh thái.", "tokio-2018-tokio-reform")],
  " Trước đó (2/2018), cải tổ tách reactor khỏi executor và biến `tokio` thành facade với các crate con khai báo mức ổn định [[tokio-2018-tokio-reform]]."),
 ("rust", [(2026, "4. Điều chỉnh", "Trait solver thế hệ mới (khoảng 4 năm) bật mặc định trên nightly, đo trên 20.000 crate, có cờ tắt.", "rust-2026-trait-solver-moi")],
  " Năm 2026, trait solver viết lại được đưa vào bằng cách bật mặc định trên nightly và đo trên 20.000 crate trước khi ổn định [[rust-2026-trait-solver-moi]]."),
 ("grammarly", [(2022, "3. Quy mô lớn", "Editor: gợi ý là Delta OT, rebase ở client; áp nhiều gợi ý bằng compose một Delta.", "grammarly-2022-editor-suggestions")],
  " Ở phía client (2022), gợi ý được biểu diễn cùng định dạng Delta với chỉnh sửa, nên giao thức không phải đổi khi gợi ý lớn dần [[grammarly-2022-editor-suggestions]]."),
 ("notion", [(2024, "3. Quy mô lớn", "Custom emoji theo mẫu mention, tải lúc khởi động với giới hạn 500 mỗi workspace thay vì dựng edge cache (bài 1/2025).", "notion-2025-custom-emoji")],
  " Một tính năng nhỏ (1/2025) cho thấy cách chọn đơn giản kèm giới hạn cứng: custom emoji tải hết lúc khởi động, giới hạn 500 mỗi workspace [[notion-2025-custom-emoji]]."),
 ("stack-overflow", [(2020, "3. Quy mô lớn", "Articles cho Teams: một loại Post, loại article là tag đặc biệt để không phải đổi index search (reindex mọi site).", "stackoverflow-2020-tinh-nang-articles")],
  " Năm 2020, tính năng Articles được ánh xạ vào Posts và tag sẵn có để tránh rebuild index search trên mọi site [[stackoverflow-2020-tinh-nang-articles]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 44 (2026-10-20): phần còn lại của series Mercari Global App (search, sync B2C, dịch bằng LLM, web/iOS/Android, E2E, readability, agent)
for k, add, story in [
 ("mercari", [(2025, "3. Quy mô lớn", "Search Global App: VAIS:C managed để ra nhanh, chuyển Elasticsearch khi traffic lớn; backend có plugin, tách trừu tượng engine; lớp tính năng dùng lại trên EaaS.", "mercari-2025-search-backend-global-app"),
              (2025, "3. Quy mô lớn", "Sync sản phẩm B2C từ Shops: live sync qua Pub/Sub + backfill từ BigQuery, Sync Tracker chống trùng/sai thứ tự, phát hành từ một shop.", "mercari-2025-tich-hop-san-pham-b2c"),
              (2023, "3. Quy mô lớn", "Dịch nội dung người dùng: DeepL → GPT-3.5 → GPT-4o mini → Gemini, chi phí ÷100 trong hai năm; đổi model không A/B làm tăng latency (bài 10/2025).", "mercari-2025-dich-noi-dung-nguoi-dung"),
              (2024, "4. Điều chỉnh", "Web: dùng lại web Nhật cho Đài Loan/Hồng Kông (2024) → app mới Next.js App Router/RSC, BFF chung ConnectRPC, subdomain theo vùng (bài 10/2025).", "mercari-2025-global-web-app"),
              (2025, "3. Quy mô lớn", "Web monorepo pnpm + Turborepo, tầng app/feature/domain/core, i18n theo module qua import context và bundler alias.", "mercari-2025-i18n-web-monorepo"),
              (2025, "3. Quy mô lớn", "Web: Data Access Layer duy nhất gọi BFF, interceptor cho request id/auth/locale, một lời gọi mỗi màn hình (bài 11/2025).", "mercari-2025-data-fetching-web"),
              (2025, "3. Quy mô lớn", "iOS: repo app Nhật thành monorepo nhiều sản phẩm trên Bazel (hơn 900 module), không dùng lại module tính năng.", "mercari-2025-ios-monorepo"),
              (2025, "3. Quy mô lớn", "Android: native thay cross-platform vì dùng lại nền móng, monorepo kiểm phụ thuộc trên CI, một build toàn cầu + remote config (bài 11/2025).", "mercari-2025-chien-luoc-android-global"),
              (2025, "3. Quy mô lớn", "Mobile release train hằng tuần: trunk-based + feature flag, nộp Apple review song song với kiểm chứng, phased release.", "mercari-2025-cap-nhat-mobile-nhanh"),
              (2025, "3. Quy mô lớn", "E2E test bằng go test: pool server, mỗi test một logical DB trên AlloyDB Omni, coverage server, chạy trong Pod bằng go test -c.", "mercari-2025-e2e-test-bang-go-test"),
              (2025, "3. Quy mô lớn", "Đội readability cho modular monolith: review sau, phân loại PR bằng Claude; feature flag lấy một lần ở BFF, truyền qua gRPC metadata.", "mercari-2025-readability-modular-monolith"),
              (2025, "3. Quy mô lớn", "Migrate đơn hàng từ hệ cũ bằng Claude Code: hỏi có cấu trúc, escape hatch chống bịa; một luồng upsert idempotent cho live sync và backfill.", "mercari-2025-migrate-don-hang-voi-claude-code"),
              (2025, "3. Quy mô lớn", "AGENTS.md làm nguồn ngữ cảnh chung cho mọi công cụ agent trong web monorepo, tài liệu tự cập nhật theo PR.", "mercari-2025-agent-trong-web-monorepo")],
  " Phần còn lại của series cho thấy cùng một mẫu ở mọi lớp: dùng lại nền móng chứ không dùng lại tính năng. Client web, iOS, Android gộp vào repo của app Nhật thành monorepo có ranh giới module [[mercari-2025-ios-monorepo]] [[mercari-2025-chien-luoc-android-global]] [[mercari-2025-i18n-web-monorepo]], nói chuyện qua một BFF chung thay cho hơn 20 fetch mỗi trang của web Nhật [[mercari-2025-global-web-app]] [[mercari-2025-data-fetching-web]]; search chọn dịch vụ managed để ra nhanh kèm kế hoạch quay về Elasticsearch [[mercari-2025-search-backend-global-app]]; dịch bằng LLM giảm chi phí 100 lần qua bốn lần đổi model, mỗi lần một A/B test [[mercari-2025-dich-noi-dung-nguoi-dung]]. Với modular monolith, tính nhất quán giữa module được giữ bằng một đội readability đứng ngoài đường merge [[mercari-2025-readability-modular-monolith]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 45 (2026-10-20): bài kinh điển ngoài Roadmap (sheet "Tất cả bài"): tách DB, job queue, 2PC, cache nhất quán, cell, rate limit, incident
C.update({
"jepsen": ("Jepsen", """Jepsen là dự án kiểm thử độc lập về tính an toàn của database và hệ phân tán, không phải một công ty kể về hệ của mình; nguồn duy nhất trong wiki (6/2020) áp công cụ Elle lên PostgreSQL một node và tìm ra chế độ "serializable" không serializable vì một bug có từ 2011, điều mà bộ test chọn tay lâu năm bỏ sót [[jepsen-2020-postgresql-12-3]].""",
 [(2020, "3. Quy mô lớn", "PostgreSQL 12.3: repeatable read là snapshot isolation; serializable có G2-item do bug phát hiện xung đột (có từ 2011), vá trong bản phụ 8/2020.", "jepsen-2020-postgresql-12-3")]),
})
for k, add, story in [
 ("airbnb", [(2015, "2. Tăng trưởng", "Tách hộp thư tin nhắn khỏi DB MySQL chính bằng promote read replica của RDS: hai tuần, dưới 7,5 phút downtime, ghi trên DB chính giảm 33% (bài 10/2015).", "airbnb-2015-tach-database-chinh"),
             (2019, "3. Quy mô lớn", "Dynein: thay Resque trên một Redis bằng SQS mỗi service một queue + scheduler DynamoDB tự viết (thay Quartz/MySQL), 1.000 QPS với dưới 1/3 chi phí.", "airbnb-2019-dynein-delayed-job-queue")],
  " Từ monolith Rails, DB chính được tách dọc theo chức năng bằng chính replication của MySQL (2015) [[airbnb-2015-tach-database-chinh]], và job queue trung tâm trên một Redis được thay bằng queue riêng cho từng service khi chuyển sang SOA [[airbnb-2019-dynein-delayed-job-queue]]."),
 ("discord", [(2023, "3. Quy mô lớn", "Incident xác thực 6/11/2023: nâng OS cluster Scylla theo zone + disk suy giảm + cold cache + retry storm, khoảng 50 phút; nhân đôi cluster, đưa nâng cấp vào control plane.", "discord-2023-su-co-xac-thuc")],
  " Cũng năm 2023, một cluster Scylla nhỏ cho xác thực sập khi thao tác nâng cấp theo zone gặp disk suy giảm ở zone khác, cho thấy cluster nhỏ mà tối quan trọng cần vận hành khác cluster lớn [[discord-2023-su-co-xac-thuc]]."),
 ("dropbox", [(2018, "3. Quy mô lớn", "Edgestore: transaction chéo shard bằng 2PC có transaction record ngoài, staging copy-on-write; kiểm bằng harness đồ thị thứ tự và shadow run trên production.", "dropbox-2018-cross-shard-transactions"),
              (2020, "4. Điều chỉnh", "Edge proxy Nginx → Envoy: control plane xDS, cấu hình protobuf, giải phóng tới 60% server; chuyển dần bằng DNS.", "dropbox-2020-nginx-sang-envoy"),
              (2020, "4. Điều chỉnh", "Atlas: monolith Python Metaserver thành nền tảng managed, mỗi Atlasservlet một cluster có canary/autoscale tự động; hơn 25% traffic năm 2021 (bài 3/2021).", "dropbox-2021-atlas-python-monolith"),
              (2024, "3. Quy mô lớn", "Chrono: cache metadata nhất quán (read-after-write) dựa trên timestamp lần thử ghi, đọc linearizable từ follower; kiểm bằng TLA+.", "dropbox-2024-chrono-metadata-cache")],
  " Ở metadata layer, Edgestore thêm transaction chéo shard bằng 2PC (2018) [[dropbox-2018-cross-shard-transactions]] rồi cache nhất quán Chrono (2024) [[dropbox-2024-chrono-metadata-cache]]; ở application layer, monolith Python không bị tách thành service tự vận hành mà thành nền tảng managed Atlas [[dropbox-2021-atlas-python-monolith]], chạy trên edge đã chuyển sang Envoy [[dropbox-2020-nginx-sang-envoy]]."),
 ("netflix", [(2018, "3. Quy mô lớn", "Timestone: priority queue linearizable trên Redis bền, exclusive queue cho việc không song song; 30.000 dequeue/giây năm 2022 (bài 9/2022).", "netflix-2022-timestone-priority-queue")],
  " Với nền tảng encode Cosmos (thiết kế từ 2018), Netflix tự xây priority queue Timestone vì cần đảm bảo một việc một worker và khoá theo project ngay trong queue [[netflix-2022-timestone-priority-queue]]."),
 ("slack", [(2016, "2. Tăng trưởng", "Incident Redis đầy bộ nhớ làm kẹt job queue → đặt Kafka (Kafkagate, JQRelay) trước Redis, dual write và shadow run; 1,4 tỉ job/ngày (bài 2017).", "slack-2017-scale-job-queue"),
            (2017, "2. Tăng trưởng", "Flannel: cache ứng dụng ở edge, lazy loading thay snapshot rtm.start; payload khởi động giảm tới 44 lần, 4 triệu kết nối đồng thời.", "slack-2017-flannel-edge-cache"),
            (2021, "3. Quy mô lớn", "Incident 4/1/2021: Transit Gateway quá tải sau kỳ nghỉ, autoscale và provision-service làm tệ thêm, dashboard phụ thuộc TGW.", "slack-2021-su-co-4-1-2021"),
            (2021, "3. Quy mô lớn", "Kiến trúc cell: sau gray failure một AZ (6/2021), silo service theo AZ và rút traffic khỏi AZ bằng trọng số Envoy trong vài giây (bài 2023).", "slack-2023-kien-truc-cell"),
            (2023, "3. Quy mô lớn", "Cron một máy → Scheduled Job Conductor (một leader trên Kubernetes) + Job Queue + bảng Vitess chống chạy chồng.", "slack-2023-cron-tin-cay")],
  " Các bài từ 2017 tới 2023 kể phần hạ tầng quanh lõi đó: Kafka đặt trước queue Redis sau một incident cạn bộ nhớ [[slack-2017-scale-job-queue]], cache ở edge thay snapshot khởi động cho team lớn [[slack-2017-flannel-edge-cache]], incident đầu năm 2021 do Transit Gateway [[slack-2021-su-co-4-1-2021]], và kiến trúc cell cho phép rút cả một AZ [[slack-2023-kien-truc-cell]]."),
 ("stripe", [(2017, "2. Tăng trưởng", "Bốn lớp: rate limit theo request và theo đồng thời, load shedder giữ fleet cho request quan trọng và theo mức bận worker; fail open, dark launch.", "stripe-2017-rate-limiters"),
             (2023, "3. Quy mô lớn", "DocDB trên MongoDB: Data Movement Platform migrate chunk không downtime (chuyển traffic dưới 2 giây), bin-pack 1,5 PB, giảm khoảng 3/4 số shard (bài 2024).", "stripe-2024-migrate-document-db-khong-downtime")],
  " Về data layer và bảo vệ API: bốn lớp rate limit và load shedding từ 2017 [[stripe-2017-rate-limiters]], và nền tảng di chuyển dữ liệu của DocDB biến tách, gộp, nâng cấp shard thành thao tác thường ngày [[stripe-2024-migrate-document-db-khong-downtime]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 46 (2026-10-20): tiếp sheet "Tất cả bài": billing Netflix rời DC, Courier gRPC, cold tier, Envoy websocket, incident 2-22-22, Kafka, dynamic config, Consul cert, Jepsen MySQL
for k, old, new in [
 ("jepsen", """nguồn duy nhất trong wiki (6/2020) áp công cụ Elle lên PostgreSQL một node và tìm ra chế độ "serializable" không serializable vì một bug có từ 2011, điều mà bộ test chọn tay lâu năm bỏ sót [[jepsen-2020-postgresql-12-3]].""",
  """báo cáo 6/2020 áp công cụ Elle lên PostgreSQL một node và tìm ra chế độ "serializable" không serializable vì một bug có từ 2011, điều mà bộ test chọn tay lâu năm bỏ sót [[jepsen-2020-postgresql-12-3]]. Báo cáo 12/2023 về MySQL 8.0.34 cho thấy "Repeatable Read" mặc định của InnoDB yếu hơn tên gọi (lost update, đọc không lặp lại được) và "Serializable" của RDS vi phạm serializability khi đọc từ replica [[jepsen-2023-mysql-8-0-34]]: cùng một tên mức isolation, mỗi hệ một ngữ nghĩa."""),
]:
    assert old in C[k][1], k
    C[k] = (C[k][0], C[k][1].replace(old, new), C[k][2])
for k, add, story in [
 ("jepsen", [(2023, "3. Quy mô lớn", "MySQL 8.0.34: Repeatable Read cho G2-item, G-single, lost update, lỗi nhất quán nội bộ trên một node khoẻ; RDS Serializable vi phạm khi replica không giữ thứ tự commit.", "jepsen-2023-mysql-8-0-34")], ""),
 ("netflix", [(2013, "3. Quy mô lớn", "Scryer: autoscale dự đoán theo mẫu traffic ngày/tuần (instance lên mất 10–45 phút), Amazon Auto Scaling phản ứng làm lưới an toàn.", "netflix-2013-scryer-predictive-autoscaling"),
              (2016, "4. Điều chỉnh", "Billing rời data center (xong 4/1/2016) theo ba hồi: nước mới trên cloud, chuyển ứng dụng, cuối cùng Oracle → Cassandra + MySQL trên EC2.", "netflix-2016-billing-migration-phan-1"),
              (2016, "4. Điều chỉnh", "Billing phần 2: Cassandra một column family theo khách, migrate từng nước bằng tắt API ghi + comparator, Mỹ cuối cùng.", "netflix-2016-billing-migration-phan-2"),
              (2016, "4. Điều chỉnh", "Billing phần 3: Oracle 10 TB → MySQL trên EC2 (synchronous DRBD, replica đa region) bằng GoldenGate hai chiều để rollback được.", "netflix-2016-billing-migration-phan-3"),
              (2016, "3. Quy mô lớn", "Conductor: orchestrator workflow (JSON DSL, Decider, worker tự poll) thay choreography pub/sub; 2,6 triệu flow năm đầu.", "netflix-2016-conductor-orchestrator")],
  " Trước khi xong migration, Netflix đã thêm autoscale dự đoán Scryer (2013) vì instance khởi động quá chậm cho autoscale phản ứng [[netflix-2013-scryer-predictive-autoscaling]]. Mảnh cuối rời data center là billing (xong 4/1/2016), chuyển theo ba hồi với Oracle bị tách thành Cassandra và MySQL [[netflix-2016-billing-migration-phan-1]] [[netflix-2016-billing-migration-phan-2]] [[netflix-2016-billing-migration-phan-3]]. Cùng năm, quy trình nội dung nhiều ngày chuyển từ choreography pub/sub sang orchestrator Conductor [[netflix-2016-conductor-orchestrator]]."),
 ("dropbox", [(2018, "4. Điều chỉnh", "App desktop Python 2 → 3: bỏ freezer, nhúng runtime, ship hai runtime song song chọn bằng feature gate; 7 tháng mở dần tới mọi bản cài.", "dropbox-2018-migrate-python-3"),
              (2019, "3. Quy mô lớn", "Courier: RPC framework trên gRPC với mTLS, deadline bắt buộc, queue LIFO giới hạn thời gian; migrate bằng đóng băng RPC cũ + interface chung.", "dropbox-2019-courier-grpc"),
              (2019, "3. Quy mô lớn", "Cold tier của Magic Pocket: fragment + XOR trải 3 region thay bản đầy đủ ở 2 region, giảm 25% đĩa; huỷ thiết kế erasure code toàn cục sau 9 tháng.", "dropbox-2019-magic-pocket-cold-storage")],
  " Khoảng 2018–2019, khi monolith được tách, mọi service nói chuyện qua Courier, framework gRPC đặt sẵn deadline và chống quá tải [[dropbox-2019-courier-grpc]]; Magic Pocket thêm tier lạnh giảm 25% đĩa mà vẫn giữ các region độc lập [[dropbox-2019-magic-pocket-cold-storage]]; còn app desktop đổi sang Python 3 bằng cách chạy hai runtime song song [[dropbox-2018-migrate-python-3]]."),
 ("slack", [(2016, "2. Tăng trưởng", "Enterprise Grid: organization có shard riêng ngoài mô hình shard theo team; migrate từng khách bằng handler idempotent trên job queue riêng, tốc độ do rate limiter (bài 2017).", "slack-2017-migration-enterprise-grid"),
            (2019, "3. Quy mô lớn", "Websocket HAProxy → Envoy: stack song song, weighted DNS theo bậc, 6 tháng không ảnh hưởng khách (bài 2021).", "slack-2021-websocket-sang-envoy"),
            (2018, "3. Quy mô lớn", "Kafka self-driving: clustering về một team, partition bội số broker, Cruise Control; 2021 tách cluster 90 broker chạm trần 40.000 pps (bài 2022).", "slack-2022-self-driving-kafka"),
            (2022, "3. Quy mô lớn", "Incident 2-22-22: restart Consul agent làm cache churn, query scatter qua mọi shard Vitess, cascading failure; throttle boot rồi nới dần.", "slack-2022-su-co-2-22-22")],
  " Mô hình shard theo team phải mở rộng cho Enterprise Grid bằng shard riêng của organization [[slack-2017-migration-enterprise-grid]]; lớp websocket chuyển sang Envoy [[slack-2021-websocket-sang-envoy]]; Kafka được gom về một team và tự động hoá [[slack-2022-self-driving-kafka]]. Incident 2-22-22 cho thấy một query scatter được cache che đi có thể kéo cả hệ vào cascading failure [[slack-2022-su-co-2-22-22]]."),
 ("airbnb", [(2026, "3. Quy mô lớn", "Capture ở ProxySQL và replay traffic DB thật cho load test và nâng MySQL 5.7 → 8.0 (replay-and-compare hai đích).", "airbnb-2026-replay-database-workload"),
             (2026, "3. Quy mô lớn", "Metrics storage tự vận hành: 1,3 tỷ series, 50 triệu sample/giây; tenant theo service, shuffle sharding, một cluster chắc rồi nhiều cluster.", "airbnb-2026-metrics-storage-chiu-loi"),
             (2026, "3. Quy mô lớn", "Sitar: dynamic config như code (Git, rollout theo bậc, control plane tách data plane, cache local).", "airbnb-2026-dynamic-config-an-toan"),
             (2026, "3. Quy mô lớn", "Sitar-agent: sidecar preload snapshot S3, poll 10 giây với cache phía server, kho local Sparkey → SQLite (viết lại sang Java 2024).", "airbnb-2026-sitar-agent-sidecar-config")],
  " Các bài 2026 kể phần nền tảng: replay traffic DB thật để nâng MySQL cả fleet [[airbnb-2026-replay-database-workload]], kho metrics tự vận hành với shuffle sharding [[airbnb-2026-metrics-storage-chiu-loi]], và nền tảng dynamic config Sitar coi config như code [[airbnb-2026-dynamic-config-an-toan]] [[airbnb-2026-sitar-agent-sidecar-config]]."),
 ("gitlab", [(2019, "2. Tăng trưởng", "Cert TLS của Consul (từ proof-of-concept, mất CA key) hết hạn: restart đồng loạt 255 server bằng lệnh at đã đẩy trước, không có lỗi cho khách.", "gitlab-2019-consul-outage")],
  " Cũng năm 2019, một cert Consul hết hạn buộc đội hạ tầng restart gần cả fleet trong cùng một giây, bằng một mẹo sysadmin cũ thay cho công cụ rollout dần [[gitlab-2019-consul-outage]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 47 (2026-10-20): Stack Overflow, series kiến trúc Nick Craver (2013–2019) + stackoverflow.blog 2020–2025; viết lại story theo thời gian
SO_STORY = """Phản ví dụ nên đọc sớm cho niềm tin "lớn thì phải scale out". Năm 2009, với 16 triệu page view mỗi tháng, Stack Overflow chạy hai web server và một SQL Server, chạm giới hạn thì nâng RAM; theo Jeff Atwood, phần cứng rẻ còn lập trình viên đắt [[stackoverflow-2009-architecture]]. Theo một bài nhìn lại năm 2021, license của stack Microsoft tính theo server cũng đẩy họ tối ưu code để cần ít máy [[stackoverflow-2021-best-practices-cham]]. Tháng 11/2013, 148 triệu request/ngày chạy trên 11 web server và 4 SQL Server, nhưng theo Nick Craver chỉ *cần* 2 web và 2 SQL, web dùng 5–15% CPU [[stackoverflow-2013-what-it-takes-to-run]]. Series năm 2016 của ông là bức ảnh đầy đủ nhất: monolith .NET multi-tenant (mọi site trong một process, chọn theo header Host), SQL Server là source of truth, cache 2 tầng, tag engine riêng, 500K websocket, mọi máy có cặp dư thừa và một data center DR [[stackoverflow-2016-architecture]] [[stackoverflow-2016-hardware]]. Code lên production 5–10 lần/ngày bằng rolling deploy qua HAProxy, migration chạy trước code trên hàng trăm DB [[stackoverflow-2016-deployment]]. Hệ quan sát gồm log HAProxy kèm thời gian từng dependency trong SQL columnstore, MiniProfiler trên mọi trang và công cụ tự viết (Bosun, Opserver) [[stackoverflow-2018-monitoring]]. Năm 2019 cache 2 tầng được kể chi tiết: trả giá trị cũ trong khi refresh, xoá bản trong RAM qua pub/sub, và bỏ output cache vì hit rate thấp [[stackoverflow-2019-app-caching]]. Điểm yếu của một data center là latency tới user ở xa: dự án HTTPS (2013→2017) đưa site ra sau CDN (Cloudflare rồi Fastly), đo bằng traffic thật trước khi chuyển [[stackoverflow-2017-https]]. Tầng rìa và app cũng là nơi chống lạm dụng: rate limit, SpamRam, cờ của cộng đồng [[stackoverflow-2020-chong-spam]]; DDoS năm 2022 buộc chặn botnet ở CDN và tự động hoá blocklist [[stackoverflow-2022-ddos]]. Năm 2019, một kẻ tấn công đi từ tầng dev qua build server tới lộ mã nguồn và nâng quyền trên production; sau đó build và source control được đưa ra sau firewall, secret chuyển sang kho lúc chạy, build tách khỏi deploy [[stackoverflow-2021-su-co-bao-mat-2019]]. Năm 2020, tính năng Articles được ánh xạ vào Posts và tag sẵn có để tránh rebuild index search trên mọi site [[stackoverflow-2020-tinh-nang-articles]]. Blog năm 2021 có một bài quan điểm về continuous deployment, không mô tả hệ thống của họ [[stackoverflow-2021-ci-cd]]. Giai đoạn điều chỉnh bắt đầu khi ưu tiên đổi: theo Stack Overflow, năm 2021 .NET đã đủ nhanh và có khách trả tiền, nên khả năng test quan trọng hơn hiệu năng thô [[stackoverflow-2021-best-practices-cham]]. Sản phẩm SaaS Teams lên Azure vì tuân thủ (SOC 2) và vận hành; kế hoạch chỉ chuyển một tier thất bại, họ đổi sang chuyển tất cả theo năm pha đảo ngược được [[stackoverflow-2023-teams-len-azure]], tách hạ tầng bằng kịch bản tập dượt, lift-and-shift rồi phải ép failover SQL vì latency, tổng cộng gần hai năm [[stackoverflow-2023-teams-len-azure-phan-2]]. Site public theo sau khi data center New Jersey đóng cửa: chọn GCP và Kubernetes, SQL Server vẫn trên VM với 1,5 TB RAM, load test để gỡ các giả định latency dưới 30 ms [[stackoverflow-2025-site-public-len-cloud]]. Ngày 2/7/2025 khoảng 50 server bị tháo và tiêu huỷ, DR ở Colorado đã ngừng trước đó [[stackoverflow-2025-great-unracking]]. Năm 2026, khi Ingress-NGINX bị khai tử, họ đánh giá và chọn Istio làm Gateway API cho các cluster Kubernetes [[stackoverflow-2026-thay-ingress-nginx]]."""
C["stack-overflow"] = (C["stack-overflow"][0], SO_STORY, C["stack-overflow"][2] + [
 (2013, "3. Quy mô lớn", "148 triệu request/ngày (11/2013) trên 11 web + 4 SQL, chỉ cần 2 + 2; web 5–15% CPU; question page 28 ms; đĩa DB đọc/ghi 40:60.", "stackoverflow-2013-what-it-takes-to-run"),
 (2013, "3. Quy mô lớn", "HTTPS mặc định (5/2017) sau 4 năm: chứng chỉ gộp, đổi domain meta, Universal Login, CDN Cloudflare → Fastly đo bằng client timings, `.internal` cho API nội bộ.", "stackoverflow-2017-https"),
 (2016, "3. Quy mô lớn", "Phụ lục phần cứng: SQL 384–768 GB RAM + NVMe, 11 web 64 GB, Redis 256 GB, HAProxy tách CDN/trực tiếp; log mọi HTTP hit vào columnstore.", "stackoverflow-2016-hardware"),
 (2016, "3. Quy mô lớn", "Deploy 5–10 lần/ngày, dưới 9 phút: rolling qua HAProxy DRAIN, migration idempotent chạy trước code trên mọi DB, gần như không rollback.", "stackoverflow-2016-deployment"),
 (2018, "3. Quy mô lớn", "Monitoring: log HAProxy kèm thời gian từng dependency, Bosun + OpenTSDB, MiniProfiler mọi trang, Opserver, health check là trang chủ.", "stackoverflow-2018-monitoring"),
 (2019, "3. Quy mô lớn", "App caching: Global/Site/Local cache, pub/sub xoá L1, GetSet phục vụ dữ liệu cũ + khoá theo key; bỏ output cache vì hit thấp.", "stackoverflow-2019-app-caching"),
 (2020, "3. Quy mô lớn", "Chống spam nhiều lớp: 429 và chặn IP, SpamRam, 6 cờ cộng đồng, bot SmokeDetector autoflag.", "stackoverflow-2020-chong-spam"),
 (2021, "4. Điều chỉnh", "Nhìn lại: static, service locator, ít allocation đổi lấy hiệu năng làm code khó test; nay ưu tiên testability.", "stackoverflow-2021-best-practices-cham"),
 (2022, "3. Quy mô lớn", "DDoS nhiều tháng: query đắt từ botnet (rate limit IP vô dụng), chặn ở Fastly, script tự đưa IP vào blocklist, runbook.", "stackoverflow-2022-ddos"),
 (2023, "4. Điều chỉnh", "Teams pha 2–5: kịch bản 27 bước tách hạ tầng (11/3/2023), lift-and-shift VMSS + Packer, AG mở rộng sang Azure rồi ép failover.", "stackoverflow-2023-teams-len-azure-phan-2"),
 (2025, "4. Điều chỉnh", "Site public lên GCP trước hạn 31/7/2025: Kubernetes (cả Windows), SQL Server VM 1,5 TB RAM, Memorystore, Cloudflare + Snowflake, load test trước.", "stackoverflow-2025-site-public-len-cloud"),
 (2025, "4. Điều chỉnh", "Tháo khoảng 50 máy ở New Jersey (2/7/2025), tiêu huỷ toàn bộ; DR Colorado đã ngừng 6/2025.", "stackoverflow-2025-great-unracking")])
LABEL[("stack-overflow", 2013, "stackoverflow-2017-https")] = "2013→2017"

# Đợt 48 (2026-10-21): dựng lại LinkedIn từ blog (29 bài sheet "Tất cả bài", 2013–2022); viết lại story theo thời gian
LI_STORY = """Bài khung là bài nhìn lại năm 2015 [[linkedin-2015-brief-history-scaling]]. LinkedIn bắt đầu năm 2003 là một monolith tên Leo. Service đầu tiên tách ra là member graph, vì đồ thị kết nối có profile tải khác hẳn; DB profile được đỡ bằng scale dọc rồi read synchronous replica qua Databus; khẩu hiệu "Kill Leo" kéo dài nhiều năm, tới 150 service năm 2010 và hơn 750 năm 2015. Cache mid-tier được thêm vào rồi gỡ bớt vì invalidation; fan-out của SOA được gom bằng super block; Java RPC được thay bằng Rest.li; cuối 2011 có đợt Inversion dừng tính năng để sửa hạ tầng; từ khoảng 2013 site chạy nhiều data center với member được ghim vào DC gần.

Trục dữ liệu là log. Theo Jay Kreps, khoảng 2008 việc đưa dữ liệu vào Hadoop chiếm gần hết công sức, và nối từng cặp hệ sẽ thành O(N²) pipeline, nên Kafka ra đời làm log trung tâm [[linkedin-2013-the-log]]; năm 2014 ông đề xuất kiến trúc kappa [[linkedin-2014-questioning-lambda]]. Năm 2015 Kafka đã nhận 800 tỷ message/ngày, chia cluster theo loại, local/aggregate theo DC, kiểm độ đầy đủ bằng số đếm audit [[linkedin-2015-kafka-at-scale]]. Kho chính chuyển từ Oracle và Voldemort sang Espresso (yêu cầu chốt năm 2011): document store trên MySQL, partition key quyết định transaction, Helix quản cluster, Databus làm change stream [[linkedin-2015-espresso]]. Helix được dùng lại cho Venice (2017), kho dữ liệu dẫn xuất nhận cả batch lẫn stream qua Kafka thay Voldemort Read-Only [[linkedin-2017-venice-helix]]; Couchbase (từ 2012) thành nền tảng cache 10 triệu QPS nhờ tooling [[linkedin-2017-couchbase-ecosystem]]. Brooklin (production 10/2016) thay cả Kafka MirrorMaker lẫn Databus [[linkedin-2019-brooklin]]. Ở search, Galene thay các lớp đắp trên Lucene (2013–2014) [[linkedin-2014-galene]] và ba mid-tier federation được gộp về một trong 2015–2018 [[linkedin-2018-search-federation]].

Monolith API mới Voyager-API (2017) không bị tách mà chạy thành nhiều cluster theo vertical [[linkedin-2017-multi-cluster-monolith]]. Cùng năm, SRE mở Waterbear: chaos ở client Rest.li nhắm bằng hệ A/B, graceful degradation theo core flow, sửa mặc định degrader [[linkedin-2017-project-waterbear]] [[linkedin-2018-linkedout-failure-injection]]. Dark canary có từ 2013 và được đưa vào service discovery D2 năm 2020 [[linkedin-2020-dark-canaries]]. Escalation tay của NOC được thay bằng Iris và Oncall từ 2015 [[linkedin-2017-iris-oncall]], lịch on-call sinh tự động từ 2017 [[linkedin-2018-project-star-on-call]]. Quan sát: call graph realtime từ tracing (2015) [[linkedin-2015-real-time-distributed-tracing]], latency luồng bất đồng bộ bằng stream join (2018) [[linkedin-2018-samza-aeon]], alert nhiều chiều trong ThirdEye (2019) [[linkedin-2019-thirdeye-smart-alerts]].

Capacity được đo bằng traffic thật: load test hằng ngày dồn traffic sang một DC, tự động hoá năm 2019 [[linkedin-2019-automated-load-testing]], và khi traffic tăng đột biến làm load test trượt thì Capacity Analyzer chỉ ra service sẽ vỡ trước [[linkedin-2021-capacity-analyzer]]. Hadoop gần gấp đôi mỗi năm. Incident NameNode 3/2015 sinh ra công cụ giả lập Dynamometer [[linkedin-2018-dynamometer-hdfs]]; HDFS lên 1 exabyte nhờ non-fair lock, cluster vệ tinh cho file nhỏ và đọc nhất quán từ Standby [[linkedin-2021-hdfs-exabyte]]; YARN chạm trần scheduler khoảng 11.000 node nên được chia sub-cluster sau bộ định tuyến Robin [[linkedin-2021-yarn-10k-nodes]]. Pipeline ingest được giám sát theo dataset từ 2019 [[linkedin-2019-data-pipeline-monitoring]], còn metadata đi từ WhereHows (crawler, 2016) sang DataHub (2019, changelog) [[linkedin-2019-datahub]] [[linkedin-2020-metadata-architectures]].

Nền tảng cho dev: phụ thuộc giữa hơn 10.000 multiproduct chuyển từ graph DB sang Espresso (2018) [[linkedin-2018-software-dependency]]; CI dùng `git submit` với pre/post-merge tuỳ repo [[linkedin-2020-merging-code-ci]]; Nuage là cổng self-service cho hơn 15 hệ hạ tầng [[linkedin-2019-nuage]]; ACL giữa hơn 700 service thực thi trong bộ nhớ [[linkedin-2019-authorization-quy-mo]]. Thí nghiệm A/B đi từ bucket xin qua email (2009) tới T-REX [[linkedin-2020-t-rex-experimentation]], và engine Lix viết bằng Clojure (2012) được viết lại bằng Java, nhanh 20 lần [[linkedin-2020-experimentation-engine-20x]]. Tối ưu runtime và nền tảng: tune GC cho feed (2014) [[linkedin-2014-gc-optimization]], hồi quy ext4 khi reimage fleet (2020) [[linkedin-2020-linux-filesystem-regressions]]. Hướng gần realtime: thông báo từ Hadoop sang Samza (Concourse, 2018) [[linkedin-2018-concourse-notifications]], presence bằng heartbeat và actor [[linkedin-2018-realtime-presence]], feature 96 giờ trong Pinot (2022) [[linkedin-2022-near-realtime-features]]."""
C["linkedin"] = (C["linkedin"][0], LI_STORY, C["linkedin"][2] + [
 (2003, "1. Khởi đầu", "Monolith Leo → member graph tách đầu tiên, replica đọc qua Databus, \"Kill Leo\": 150 service (2010) → 750 (2015); gỡ cache mid-tier, super block, Rest.li, Inversion (cuối 2011), multi-DC.", "linkedin-2015-brief-history-scaling"),
 (2008, "2. Tăng trưởng", "Kreps: đưa dữ liệu vào Hadoop là phần việc chính, nối từng cặp hệ là O(N²) → Kafka làm log trung tâm; 60 tỷ message/ngày (2013).", "linkedin-2013-the-log"),
 (2011, "3. Quy mô lớn", "Espresso thay Oracle/Voldemort cho dữ liệu chính: document trên MySQL, partition key = phạm vi transaction, Helix, Databus, replicate xuyên DC; 30 ứng dụng (2015).", "linkedin-2015-espresso"),
 (2012, "3. Quy mô lớn", "Couchbase làm nền tảng cache: 200 cluster, 10 triệu QPS (2017), client/monitoring/dashboard dựng sẵn.", "linkedin-2017-couchbase-ecosystem"),
 (2012, "4. Điều chỉnh", "Lix Engine (Clojure, 2012) viết lại bằng Java: nhanh 20 lần, giải phóng 4 TB RAM; kiểm tương đương bằng 8 tỷ test case, rollout bằng A/B test (bài 2020).", "linkedin-2020-experimentation-engine-20x"),
 (2013, "3. Quy mô lớn", "Dark canary host-host (2013) → dark canary cluster trong D2 (2020), fork theo tỉ lệ số instance.", "linkedin-2020-dark-canaries"),
 (2013, "3. Quy mô lớn", "Multi-DC và TrafficShift (2013) → load test hằng ngày bằng traffic thật, tự động hoá ba giai đoạn (bài 2019).", "linkedin-2019-automated-load-testing"),
 (2014, "3. Quy mô lớn", "Tune GC cho feed data platform: ParNew/CMS thắng G1, p99.9 60 ms.", "linkedin-2014-gc-optimization"),
 (2015, "3. Quy mô lớn", "Kafka 800 tỷ message/ngày, 1.100 broker: cluster theo loại, local + aggregate theo DC, Kafka Audit đếm độ đầy đủ.", "linkedin-2015-kafka-at-scale"),
 (2015, "3. Quy mô lớn", "Iris (hè 2015) + Oncall thay escalation tay của NOC; bão alert phải sửa ở nguồn (bài 2017).", "linkedin-2017-iris-oncall"),
 (2015, "3. Quy mô lớn", "Incident 3/2015 sau khi thêm 500 máy HDFS → Dynamometer giả lập NameNode bằng FsImage + audit log, dưới 5% phần cứng (bài 2018).", "linkedin-2018-dynamometer-hdfs"),
 (2015, "3. Quy mô lớn", "HDFS 20 PB → 500 PB (2015–2020), 1 exabyte tổng: non-fair lock, cluster vệ tinh file nhỏ, Observer đọc nhất quán (throughput gấp 3), Wormhole (bài 2021).", "linkedin-2021-hdfs-exabyte"),
 (2016, "3. Quy mô lớn", "Brooklin (10/2016): thay MirrorMaker (hàng trăm cluster → khoảng một chục) và Databus; 2 nghìn tỷ message/ngày (bài 2019).", "linkedin-2019-brooklin"),
 (2016, "4. Điều chỉnh", "WhereHows (2016, crawler) → DataHub: push, aspect, Metadata Change/Audit Event, index dựng từ log (bài 2019).", "linkedin-2019-datahub"),
 (2017, "3. Quy mô lớn", "Venice thay Voldemort Read-Only: batch + stream qua Kafka, Helix state model, 100 TB/ngày.", "linkedin-2017-venice-helix"),
 (2017, "3. Quy mô lớn", "Waterbear: LinkedOut, FireDrill, graceful degradation theo core flow, D2Tuner sửa mặc định degrader.", "linkedin-2017-project-waterbear"),
 (2018, "3. Quy mô lớn", "LinkedOut: lỗi theo request trong Rest.li, nhắm bằng LiX hoặc invocation context, test tự động bằng Selenium.", "linkedin-2018-linkedout-failure-injection"),
 (2018, "3. Quy mô lớn", "Presence: heartbeat + TTL, một Akka actor mỗi member online làm trigger offline, p99 dưới 200 ms.", "linkedin-2018-realtime-presence"),
 (2018, "3. Quy mô lớn", "Concourse: thông báo nội dung từ Hadoop (trễ 6–10 giờ) sang Samza, partition theo người nhận, feature trong RocksDB local.", "linkedin-2018-concourse-notifications"),
 (2018, "3. Quy mô lớn", "Samza Aeon: latency luồng bất đồng bộ bằng join tracking event đầu-cuối.", "linkedin-2018-samza-aeon"),
 (2018, "3. Quy mô lớn", "Service phụ thuộc cho 10.000 multiproduct: graph DB → Espresso, đồ thị đã giải ở mức module.", "linkedin-2018-software-dependency"),
 (2019, "3. Quy mô lớn", "Nuage: cổng self-service cho 15 hệ hạ tầng, tập trung → phân tán, bị động → dự đoán, quota và ACL chung.", "linkedin-2019-nuage"),
 (2019, "3. Quy mô lớn", "ThirdEye Smart Alert: detection flow tách notification flow, dimension exploration, preview.", "linkedin-2019-thirdeye-smart-alerts"),
 (2019, "3. Quy mô lớn", "YARN gộp cluster (2019) làm job chờ hàng giờ → sửa scheduler, DynoYARN dự báo trần 11.000 node, Robin chia sub-cluster (bài 2021).", "linkedin-2021-yarn-10k-nodes"),
 (2020, "3. Quy mô lớn", "CI: `git submit` rebase và push hộ, pre/post-merge tuỳ repo, không FIFO.", "linkedin-2020-merging-code-ci"),
 (2020, "3. Quy mô lớn", "Reimage private cloud Rain: hồi quy ext4 trên HDD, bisect kernel, lỗi config vendor.", "linkedin-2020-linux-filesystem-regressions"),
 (2020, "4. Điều chỉnh", "Ba thế hệ kiến trúc catalog metadata (crawler, push API, event-sourced); DataHub 10 triệu event/ngày.", "linkedin-2020-metadata-architectures"),
 (2021, "3. Quy mô lớn", "Capacity Analyzer: chấm hồi quy service theo Site QPS và call graph; qua load test trên 95%, incident capacity giảm 73%.", "linkedin-2021-capacity-analyzer"),
 (2022, "3. Quy mô lớn", "Feature gần realtime: Samza SQL → Pinot 96 giờ, tính lúc cần dưới 50 ms.", "linkedin-2022-near-realtime-features")])
LABEL[("linkedin", 2003, "linkedin-2015-brief-history-scaling")] = "2003–2015"
LABEL[("linkedin", 2008, "linkedin-2013-the-log")] = "2008–2013"
LABEL[("linkedin", 2011, "linkedin-2015-espresso")] = "2011–2015"
LABEL[("linkedin", 2012, "linkedin-2020-experimentation-engine-20x")] = "2012–2020"
LABEL[("linkedin", 2013, "linkedin-2020-dark-canaries")] = "2013–2020"
LABEL[("linkedin", 2015, "linkedin-2021-hdfs-exabyte")] = "2015–2020"

# Đợt 49 (2026-10-21): dựng lại Zillow từ blog (32 bài: 22 bài Wayback của zillow.com/engineering + /tech, 10 bài đọc qua trình duyệt ở zillow.com/news); viết lại story theo thời gian
ZL_STORY = """Zillow cho thấy một công ty dữ liệu đi từ ứng dụng web có cache tự làm sang nền tảng dữ liệu, ML và thí nghiệm dùng chung. Năm 2012 các sản phẩm mới đã chạy trên AWS: nền tảng website cho môi giới trên WordPress dùng Varnish xoá theo domain, Memcached và consistent hashing chia khách vào DB [[zillow-2012-wordpress-scaling]]; biểu đồ đi từ Flash sang Dojo rồi sang vẽ phía server thành PNG vì JS quá nặng trên mobile [[zillow-2012-paparazzi-charts]]. Năm 2015 pipeline ảnh (3 triệu ảnh/ngày) rời NAS và queue chung trong data center sang S3, CloudFront và một queue SQS cho mỗi feed để hết head-of-line blocking [[zillow-2015-image-processing-aws]]. Cùng năm là các công cụ quan sát: xếp hạng lỗi theo tương quan với một chỉ số trải nghiệm thay vì theo số lượng [[zillow-2015-splunk-xep-hang-loi]], performance budget bắt được trang nặng lên 13 MB do một bucket A/B lỗi [[zillow-2015-performance-budget]], và tối ưu trang chủ theo mốc ảnh hero [[zillow-2015-homepage-performance]].

Front-end tách dần khỏi monolith Java: tài nguyên tĩnh ra repo static-all năm 2012, rồi repo đó tách thành 60 bundle theo tính năng năm 2016–2017 khi hơn 30 team cùng sửa [[zillow-2017-tach-repo-static-all]], có ngưỡng kích thước bundle trong CI [[zillow-2017-webpack-bundle-size]]; HotPads viết lại thành app React isomorphic gọi API như app mobile (2014–2016) [[zillow-2016-hotpads-isomorphic-react]]. Về sau là GraphQL ghép schema theo tính năng cho chat của Rental Manager [[zillow-2019-federated-graphql]], Kotlin Multiplatform cho query dùng chung iOS/Android [[zillow-2023-kmm-graphql]] và server-driven UI ở StreetEasy [[zillow-2024-koios-server-driven-ui]].

Dữ liệu là mạch chính. Năm 2016 Zestimate chuyển sang nghĩ theo event stream: producer tự viết lấy phần thay đổi mỗi giây, đẩy qua Kinesis Firehose vào data lake S3 [[zillow-2016-streaming-data]]. ETL chuyển sang Airflow (2016–2017) [[zillow-2017-airflow]] và EMR autoscale bằng Spot trên S3 [[zillow-2017-emr-autoscaling-spot]]; pipeline clickstream đi qua bốn phiên bản từ C#/Redshift tới Spark/Parquet, chạy song song với Redshift [[zillow-2018-clickstream-pipeline]]. Năm 2018, index tìm kiếm lệch DB vì job phát trước commit, tìm ra bằng event logging có ngữ cảnh [[zillow-2018-event-logging-race-condition]]. Năm 2020 Data Streaming Platform thay việc kéo từ DB bằng Sqoop và các team tự ghi S3 [[zillow-2020-data-streaming-platform]], event analytics được kiểm qua chính nền tảng đó [[zillow-2020-test-clickstream-analytics]], và Zillow lập team Streaming Platform để chuyển từ Kinesis sang Kafka, theo tác giả vì schema registry và khả năng tìm thấy dữ liệu chứ không phải throughput [[zillow-2020-pitch-kafka]]. Luminaire trở thành dịch vụ phát hiện bất thường và chất lượng dữ liệu chung [[zillow-2021-luminaire]]. Đến 2023, Streamz (Kafka + Flink + bảng lake, hơn 2 tỷ event/ngày), ZGCP (Kubernetes) và ZACS (Spark trên Kubernetes có quota theo team) là nền cho nền tảng thí nghiệm ZEXP, giúp số thí nghiệm gấp 3 [[zillow-2023-ha-tang-experimentation]]; StreetEasy dựng certified dataset bằng dbt [[zillow-2024-streeteasy-certified-datasets]]; khoảng 100 service Go dùng thư viện consumer zkafka, chọn thư viện thay vì service proxy [[zillow-2024-zkafka]].

ML đi từ từng dự án sang nền tảng. Model cho Floor Plan chạy SageMaker Batch Transform (2020) [[zillow-2020-sagemaker-floor-plan]], cùng năm việc ghép panorama 3D chuyển từ cloud lên điện thoại vì chi phí và latency [[zillow-2020-on-device-stitching]]. Năm 2021 Neural Zestimate thay hàng nghìn mô hình theo vùng bằng một mô hình toàn quốc [[zillow-2023-neural-zestimate]]; năm 2022 nền tảng AI cho người làm model tự deploy service trên Knative/KServe [[zillow-2022-ml-model-serving]], và gợi ý chuyển sang realtime trên Elasticsearch [[zillow-2022-elasticsearch-real-time-recs]]. Sau đó là personalization dạng nền tảng: contextual bandit Next Best Action (2024) [[zillow-2024-next-best-action]], "user memory" batch + gần realtime (2025) [[zillow-2025-user-memory]], và mô hình nền tảng hành vi người dùng dạng transformer, phục vụ trên CPU từ 8 s xuống 300 ms (2026) [[zillow-2026-foundation-user-behavior-model]]. Ứng dụng LLM đi kèm guardrail Fair Housing chạy trước và sau model [[zillow-2024-fair-housing-guardrail-llm]]; SkyTour đưa 3D Gaussian Splatting thành pipeline Metaflow trên Kubernetes [[zillow-2026-skytour-reconstruction]]. Mảng tuân thủ khác: quét cookie tự động theo tuỳ chọn người dùng [[zillow-2019-cookie-checker]]."""
C["zillow"] = (C["zillow"][0], ZL_STORY, C["zillow"][2] + [
 (2012, "2. Tăng trưởng", "Website cho môi giới trên WordPress tự host: Varnish gán theo site và xoá cả domain, Memcached, DB chia theo consistent hashing, file đặt tên theo hash nội dung.", "zillow-2012-wordpress-scaling"),
 (2012, "2. Tăng trưởng", "Biểu đồ Flash → Dojo (200 KB JS) → vẽ phía server thành PNG + lớp tương tác 20 KB; tương tác +7%.", "zillow-2012-paparazzi-charts"),
 (2012, "3. Quy mô lớn", "Tĩnh tách khỏi monolith thành repo static-all (2012) → 60 bundle theo tính năng khi hơn 30 team cùng sửa; build 30 → 8 phút.", "zillow-2017-tach-repo-static-all"),
 (2014, "2. Tăng trưởng", "HotPads: JSP + jQuery → React isomorphic trên Node.js gọi API như app mobile; page view mỗi session +50%.", "zillow-2016-hotpads-isomorphic-react"),
 (2015, "2. Tăng trưởng", "Ảnh: NAS + scale lúc request + một queue → S3/CloudFront, SQS mỗi feed, downloader giới hạn theo nguồn, render trước kích thước; 3 triệu ảnh/ngày.", "zillow-2015-image-processing-aws"),
 (2015, "3. Quy mô lớn", "4 triệu lỗi/ngày, 20.000 loại: xếp hạng theo tương quan với chỉ số trải nghiệm Factor X thay vì theo số lượng.", "zillow-2015-splunk-xep-hang-loi"),
 (2015, "2. Tăng trưởng", "Performance budget (SpeedCurve) + RUM trong Splunk bắt trang mobile nặng lên 13,2 MB do bucket control A/B lỗi.", "zillow-2015-performance-budget"),
 (2015, "2. Tăng trưởng", "Trang chủ: đo theo mốc ảnh hero, style inline, ưu tiên tải ảnh, tải phần dưới bất đồng bộ; nhanh hơn 67%.", "zillow-2015-homepage-performance"),
 (2016, "3. Quy mô lớn", "Ngưỡng kích thước bundle trong CI bắt hai bản React; fail build khi dependency trùng version.", "zillow-2017-webpack-bundle-size"),
 (2016, "2. Tăng trưởng", "ETL tự lên lịch → Airflow trên ECS, job nặng sang EMR, CI/CD cho DAG; khoảng 30 pipeline (2017).", "zillow-2017-airflow"),
 (2017, "2. Tăng trưởng", "EMR autoscale + Spot trên S3 data lake: 0,125 USD/giờ so với 0,18 của reserved 3 năm.", "zillow-2017-emr-autoscaling-spot"),
 (2017, "3. Quy mô lớn", "Clickstream (gần 1 tỷ event/ngày) qua 4 phiên bản: C#/Redshift → multi-threaded → Hadoop → Spark/Parquet trên S3 + Airflow; vài giờ → 30 phút; chạy song song Redshift.", "zillow-2018-clickstream-pipeline"),
 (2019, "2. Tăng trưởng", "Chat trong Rental Manager: websocket + server GraphQL ghép schema theo tính năng.", "zillow-2019-federated-graphql"),
 (2019, "2. Tăng trưởng", "Cookie Checker: Lambda + Selenium quét trang, so whitelist, báo cookie không tôn trọng tuỳ chọn người dùng.", "zillow-2019-cookie-checker"),
 (2020, "3. Quy mô lớn", "Data Streaming Platform: REST API trước Kinesis, kiểm schema, tự lưu Hive, catalog; thay Sqoop và các team tự ghi S3.", "zillow-2020-data-streaming-platform"),
 (2020, "3. Quy mô lớn", "Ghép panorama 3D Home từ cloud lên iPhone: 540 frame trong vài trăm MB bộ nhớ, ghép tiếp sau khi bị ngắt.", "zillow-2020-on-device-stitching"),
 (2020, "3. Quy mô lớn", "Lập team Streaming Platform: Kinesis → Kafka, Terraform provider, metadata bắt buộc, theo tác giả vì khả năng tìm thấy dữ liệu.", "zillow-2020-pitch-kafka"),
 (2020, "3. Quy mô lớn", "Floor Plan model trên SageMaker Batch Transform (CPU), Step Functions + Lambda; đắt hơn EC2 khoảng 40%.", "zillow-2020-sagemaker-floor-plan"),
 (2020, "3. Quy mô lớn", "Event analytics kiểm qua Kafka của Data Streaming Platform: Selenium theo người dùng + test schema 5 phút một lần.", "zillow-2020-test-clickstream-analytics"),
 (2020, "3. Quy mô lớn", "ZEXP (lập giữa 2020): mua gán bucket, tự xây phân tích; ZGCP, ZACS (YuniKorn quota theo team), Streamz 2 tỷ event/ngày; thí nghiệm gấp 3 (bài 2023).", "zillow-2023-ha-tang-experimentation"),
 (2021, "3. Quy mô lớn", "Luminaire: phát hiện bất thường time series dùng chung, tự cấu hình và tự giám sát.", "zillow-2021-luminaire"),
 (2021, "4. Điều chỉnh", "Neural Zestimate (6/2021): hàng nghìn mô hình theo vùng → một mô hình toàn quốc; sai số −15% (bài 2023).", "zillow-2023-neural-zestimate"),
 (2022, "3. Quy mô lớn", "Gợi ý realtime trên Elasticsearch: doc values thay _source (p99 −25,6%), refresh interval dài hơn cho query cache.", "zillow-2022-elasticsearch-real-time-recs"),
 (2023, "3. Quy mô lớn", "Premier Agent: query GraphQL dùng chung iOS/Android bằng Kotlin Multiplatform.", "zillow-2023-kmm-graphql"),
 (2024, "4. Điều chỉnh", "Guardrail Fair Housing cho LLM: stop list + classifier BERT trước và sau model.", "zillow-2024-fair-housing-guardrail-llm"),
 (2024, "3. Quy mô lớn", "StreetEasy Koios: server-driven UI theo JSON, sửa luồng không phát hành app.", "zillow-2024-koios-server-driven-ui"),
 (2024, "3. Quy mô lớn", "StreetEasy: dbt + certified dataset; đọc A/B chỉ còn group by.", "zillow-2024-streeteasy-certified-datasets"),
 (2024, "3. Quy mô lớn", "Next Best Action: contextual bandit thay A/B tuần tự; tính sẵn quyết định theo batch.", "zillow-2024-next-best-action"),
 (2024, "3. Quy mô lớn", "zkafka (khoảng 100 service, 1.500 topic): commit theo vạch thấp, virtual partition theo key, dead letter/retry bằng cấu hình.", "zillow-2024-zkafka"),
 (2025, "3. Quy mô lớn", "User memory: profile dài hạn batch hằng ngày + trạng thái ngắn hạn cập nhật trong vài giây.", "zillow-2025-user-memory"),
 (2026, "3. Quy mô lớn", "SkyTour: video drone → SfM (COLMAP) → 3D Gaussian Splatting, workflow Metaflow trên Kubernetes.", "zillow-2026-skytour-reconstruction"),
 (2026, "3. Quy mô lớn", "Mô hình nền tảng hành vi (decoder-only, token theo thuộc tính); inference CPU 8 s → 300 ms nhờ KV cache.", "zillow-2026-foundation-user-behavior-model")])
LABEL[("zillow", 2012, "zillow-2017-tach-repo-static-all")] = "2012→2017"
LABEL[("zillow", 2014, "zillow-2016-hotpads-isomorphic-react")] = "2014→2016"
LABEL[("zillow", 2016, "zillow-2017-webpack-bundle-size")] = "2016→2017"
LABEL[("zillow", 2016, "zillow-2017-airflow")] = "2016→2017"
LABEL[("zillow", 2017, "zillow-2018-clickstream-pipeline")] = "2017→2018"
LABEL[("zillow", 2020, "zillow-2023-ha-tang-experimentation")] = "2020→2023"
LABEL[("zillow", 2021, "zillow-2023-neural-zestimate")] = "2021→2023"

# Đợt 50 (2026-10-21): công ty giao dịch định lượng / market making (Jane Street, HRT, Two Sigma, Optiver, Man Group, LMAX qua Fowler); 31 bài ngoài sheet; 2 concept mới: nghien-cuu-dinh-luong-va-backtest, he-thong-do-tre-thap
C.update({
"jane-street": ("Jane Street", """Công ty giao dịch định lượng và market making, viết gần như mọi thứ bằng OCaml. Blog không kể chiến lược, nhưng kể khá nhiều về hạ tầng quanh chúng. Ở tầng công cụ, từ 2012 họ tự viết build system Jenga; năm 2014 build-bot "không bao giờ làm vỡ build" đã nghẽn tới 24 giờ và được gỡ bằng đầu cơ, gộp batch, đổi quy trình review và release phân cấp [[janestreet-2014-never-break-the-build]]. Jbuilder (2016), vốn chỉ là shim cho người ngoài, thành Dune; sau nhiều năm chạy hai build system, họ chuyển repo 70 triệu dòng sang Dune khi có đội đủ người [[janestreet-2025-build-system-ocaml]]. Ở hot path, năm 2015 họ sửa GC của OCaml để ứng dụng tự lên lịch GC lúc rảnh thay vì pool mọi object, tail latency giảm 3 lần [[janestreet-2015-lower-latency-gc]]; năm 2021 magic-trace dùng Intel Processor Trace để thấy từng lần gọi hàm ở thang nanosecond [[janestreet-2022-magic-trace]]. Ở phía nghiên cứu, môi trường Python cho notebook đi từ Conda dùng chung trên NFS (2018) sang XAR bất biến theo revision [[janestreet-2023-python-xar]]; một monolith tín hiệu từ khoảng 2012 được thay bằng engine feature Flex Model (bắt đầu 2019, live 2022), cùng code cho lịch sử và live, không cấp phát trên hot path [[janestreet-2026-flex-model-feature-engineering]]. Năm 2026 họ tự viết object store Depot và một FUSE server để công cụ cũ đọc được [[janestreet-2026-fuse-storage-backend]], đánh index message bus Aria khi tip recovery làm server lên 100% CPU [[janestreet-2026-message-bus-indexing]], lần ra sáu bug (cả glibc) sau các lần bảo trì network làm relay Kafka sập [[janestreet-2026-network-maintenance-6-bugs]], và thử model sinh dữ liệu sổ lệnh trong một dự án thực tập [[janestreet-2026-diffusion-market-data]].""", [
 (2012, "4. Điều chỉnh", "Build system: Jenga (2012) → Jbuilder (2016) thành Dune ngoài cộng đồng → chuyển repo 70 triệu dòng OCaml sang Dune; build gần như toàn cache nhanh 2–3 lần (bài 1/2025).", "janestreet-2025-build-system-ocaml"),
 (2012, "4. Điều chỉnh", "Monolith tín hiệu (khoảng 2012, file 17k dòng) → Flex Model: bắt đầu 2019 ở Hồng Kông, live 2022 với một chiến lược; handler + eval, planner, `[@zero_alloc]`, OxCaml giảm tail latency khoảng 25% (bài 10/2026).", "janestreet-2026-flex-model-feature-engineering"),
 (2014, "2. Tăng trưởng", "Build-bot test trước khi tích hợp nghẽn tới 24 giờ (build cả cây trên 2 giờ): đầu cơ, gộp batch, Jenga incremental, review trước khi tích hợp (hàng trăm → 30–40 request/tuần), release phân cấp trong Iron.", "janestreet-2014-never-break-the-build"),
 (2015, "3. Quy mô lớn", "GC OCaml low latency cùng Damien Doligez: aging, incremental hơn, tách major slice khỏi minor GC, ứng dụng tự lên lịch GC lúc rảnh; tail latency giảm 3 lần.", "janestreet-2015-lower-latency-gc"),
 (2018, "4. Điều chỉnh", "Python cho notebook: Conda dùng chung trên NFS (khởi động vài phút) → XAR một file, liên kết tĩnh thư viện nội bộ + binding OCaml, tag nightly/stable, code core/leaf (bài 4/2023).", "janestreet-2023-python-xar"),
 (2021, "3. Quy mô lớn", "magic-trace: Intel Processor Trace chụp 10 ms trước một hàm, attach bằng hardware breakpoint, xem từng lần gọi ở thang ns; tìm regression 100 ns do mất inline (bài 1/2022).", "janestreet-2022-magic-trace"),
 (2026, "3. Quy mô lớn", "Aria (message bus, nhiều TB/ngày): index theo topic partition + block pool cho tip recovery, chia subtree store theo khối lượng topic; CPU giảm 30% ở staging.", "janestreet-2026-message-bus-indexing"),
 (2026, "3. Quy mô lớn", "Bảo trì network 4–7/2026 làm lộ sáu bug quanh relay Kafka (glibc res_init, rò socket, timeout Async không bao DNS từ 2012, retry không huỷ, lookup trùng, giới hạn FD giảm 8 lần); thundering herd 474.033 kết nối.", "janestreet-2026-network-maintenance-6-bugs"),
 (2026, "3. Quy mô lớn", "Object store Depot thay Isilon/VAST cho nghiên cứu; FUSE server chỉ đọc tự cài giao thức bằng OCaml, bỏ copy buffer: 30 MiB/s → 1,3 GiB/s.", "janestreet-2026-fuse-storage-backend"),
 (2026, "4. Điều chỉnh", "(Dự án thực tập nghiên cứu) Model sinh sự kiện sổ lệnh bằng autoregressive diffusion trên bốn năm cổ phiếu Mỹ; flow matching thay DDPM, atom smoothing; chưa đủ chính xác.", "janestreet-2026-diffusion-market-data"),
]),
"hudson-river-trading": ("Hudson River Trading", """Công ty giao dịch thuật toán (HRT), phần lớn hạ tầng on-premises, nhiều site trên thế giới. Năm 2021 họ scale Prometheus bằng shard chỉ ingest cộng query node đọc remote, vì federation mất khả năng tổng hợp ad-hoc trên cả cluster nghiên cứu [[hrt-2021-scaling-prometheus]]; tới 2025 giám sát chạy trên VictoriaMetrics với hàng nghìn alert, được viết lại bằng một DSL Python có kiểu [[hrt-2025-heraclesql-alerts]]. Ở hot path, năm 2022 họ giải thích huge page và TLB cùng các bẫy của THP và hugetlbfs [[hrt-2022-huge-pages-phan-1]] [[hrt-2022-huge-pages-phan-2]]. Về nghiên cứu, các researcher viết về cách chọn dữ liệu (tránh lookahead, dữ liệu đã "priced in") [[hrt-2022-how-hrt-thinks-about-data]], về việc paper ML hiếm khi áp dụng thẳng và backtest dễ tự lừa ở miền nhiễu cao [[hrt-2022-ml-benchmarks-trading]], và về factor model làm khung đo rủi ro và quy PnL [[hrt-2023-modeling-equities-returns]]. Hạ tầng phía sau thì đổi mạnh: fork CPython với lazy import từ hackathon 2023 tới mặc định toàn công ty 2025 [[hrt-2025-python-fork-lazy-imports]], filesystem Blobby tự xây cho hàng trăm PB thay Lustre/NFS/appliance [[hrt-2025-distributed-filesystem-research]], và năm 2026 quy bandwidth WAN giữa các site cho từng workflow bằng eBPF [[hrt-2026-research-bandwidth]].""", [
 (2021, "3. Quy mô lớn", "Prometheus: shard chỉ ingest + query node remote read, recording rule theo shard, HA qua Consul, remote read đồng thời lên upstream; khoảng 150 triệu series.", "hrt-2021-scaling-prometheus"),
 (2022, "2. Tăng trưởng", "(Bài quan điểm) Heuristic chọn dataset cho chiến lược: liên quan, độc nhất, tránh lookahead, cỡ mẫu/nhiễu; market data, alternative data, biến đổi dữ liệu.", "hrt-2022-how-hrt-thinks-about-data"),
 (2022, "3. Quy mô lớn", "(Bài quan điểm, HRT AI Lab) Đánh giá paper ML theo đơn giản/tái lập/tổng quát; backtest chuẩn hoá nội bộ, dễ tự lừa ở miền tín hiệu/nhiễu thấp.", "hrt-2022-ml-benchmarks-trading"),
 (2022, "3. Quy mô lớn", "Huge page phần 1: TLB 4 KiB phủ khoảng 8 MiB, 2 MiB phủ khoảng 4 GiB; truy cập ngẫu nhiên nhanh 4,5 lần.", "hrt-2022-huge-pages-phan-1"),
 (2022, "3. Quy mô lớn", "Huge page phần 2: THP always/madvise, hugetlbfs và SIGBUS sau fork, allocator, code trên huge page, cấu trúc iTLB/dTLB.", "hrt-2022-huge-pages-phan-2"),
 (2023, "3. Quy mô lớn", "(Bài giảng) Factor model: hiệp phương sai m×n thay n², tối ưu Sharpe, alpha song song/trực giao, quy PnL theo tilt và timing.", "hrt-2023-modeling-equities-returns"),
 (2023, "4. Điều chỉnh", "Fork CPython + lazy import (từ Cinder): hackathon Q1/2023, khoảng 50% monorepo Q2/2024, gộp vào nâng cấp 3.12, mặc định toàn công ty Q2/2025 (bài 8/2025).", "hrt-2025-python-fork-lazy-imports"),
 (2025, "3. Quy mô lớn", "Blobby: filesystem phân tán tự xây (append-only, erasure coding 6+3, copyset, FoundationDB metadata sau proxy, prober) thay Lustre/NFS/appliance.", "hrt-2025-distributed-filesystem-research"),
 (2025, "3. Quy mô lớn", "HeraclesQL: DSL Python sinh MetricsQL cho hàng nghìn alert trên VictoriaMetrics; meta-alert absent() tự sinh từ AST; đã open source.", "hrt-2025-heraclesql-alerts"),
 (2026, "3. Quy mô lớn", "Bandwidth WAN giữa các site: eBPF (tcp_recvmsg, NFS) + log DupeDog/Cashy + bộ đếm switch để quy byte cho từng workflow; thủ phạm là job đọc thẳng filer xa.", "hrt-2026-research-bandwidth"),
]),
"two-sigma": ("Two Sigma", """Quỹ đầu tư định lượng; blog nghiêng về nền tảng cho researcher. Khoảng 2015, scheduler Cook đưa công bằng và preemption vào một cluster compute dùng chung để job interactive của researcher không phải chờ batch qua đêm [[twosigma-2016-cook-scheduler]]. Giữa 2017 họ ghép Kafka, Logstash, Elasticsearch để đo từng query trên một nền tảng dữ liệu nghiên cứu tới 50.000 query/giây [[twosigma-2019-metrics-system]]; năm 2018 open source Flint, thư viện time series trên Spark với asof join [[twosigma-2018-flint]]. Năm 2021, migration hạ tầng chuyển từ project manager và bảng tính sang ADMIRE, nơi phạm vi là code và ticket là tự động [[twosigma-2021-admire-migrations]]. Năm 2025, theo Two Sigma, dữ liệu từ hàng nghìn nguồn được quản lý như code: BigQuery, dbt, Terraform, version để replay [[twosigma-2025-data-as-code]].""", [
 (2015, "3. Quy mô lớn", "Cook: scheduler công bằng (Cumulative Resource Share) + preemption cho job interactive và batch; replay trace 7 ngày, utilization giảm dưới 2% (bài 11/2016).", "twosigma-2016-cook-scheduler"),
 (2017, "2. Tăng trưởng", "Usage metric từng query (tới 50.000 query/giây/node): Kafka làm bộ đệm, Logstash, Elasticsearch/Kibana, Marathon (bài 1/2019).", "twosigma-2019-metrics-system"),
 (2018, "2. Tăng trưởng", "Flint open source: thư viện time series cho PySpark (asof join có hướng, cycle, summarizer theo cửa sổ).", "twosigma-2018-flint"),
 (2021, "3. Quy mô lớn", "ADMIRE: migration định nghĩa bằng code, ticket Jira tự mở/đóng cho từng host, service tra chủ sở hữu, dashboard; project manager thành đại sứ.", "twosigma-2021-admire-migrations"),
 (2025, "4. Điều chỉnh", "(Bài tổng quan) Data as code: snapshot DB → BigQuery + dbt, Terraform, version dataset để replay, giám sát chất lượng tự động, data contract.", "twosigma-2025-data-as-code"),
]),
"optiver": ("Optiver", """Công ty market making (quyền chọn và nhiều loại tài sản khác) trên nhiều sàn. Theo Optiver, độ dài vòng nghiên cứu là chỉ tiêu cốt lõi; nền tảng nghiên cứu chạy hybrid on-prem và cloud với vị trí chạy quyết định trước để tránh data gravity, và một GraphRunner giữ DAG trong process của researcher (bài 12/2025) [[optiver-2025-research-at-scale]]. Năm 2026 họ phát thay đổi của các bảng cấu hình/giá nhỏ trong Postgres tới hàng nghìn process bằng logical decoding và một tầng fan-out riêng [[optiver-2026-postgres-beyond-storage]], dựng observability cho CI GitHub Actions vì runner gắn phần cứng (FPGA, bare metal) không autoscale được [[optiver-2026-ci-visibility]], và một researcher mảng HFT giải thích vì sao họ chuyển dần từ feature thủ công sang học feature từ dữ liệu sổ lệnh Level 3 [[optiver-2026-market-data-deep-learning]].""", [
 (2025, "3. Quy mô lớn", "Nền tảng nghiên cứu: hơn 100.000 job feature, hybrid on-prem/cloud với vị trí quyết định trước, catalog dữ liệu chung, GraphRunner định tuyến từng node.", "optiver-2025-research-at-scale"),
 (2026, "3. Quy mô lớn", "PG feed: ghi thẳng Postgres, logical decoding plugin tự viết, một slot fan-out tới hàng nghìn subscriber theo bảng, khâu snapshot Repeatable Read với luồng WAL.", "optiver-2026-postgres-beyond-storage"),
 (2026, "3. Quy mô lớn", "CI GitHub Actions trên runner bare metal/FPGA: dựng trạng thái từ webhook, p90 queue time, utilisation theo lớp phần cứng, metadata build để đo nâng cấp compiler/OS.", "optiver-2026-ci-visibility"),
 (2026, "4. Điều chỉnh", "(Bài của researcher HFT) Từ feature thủ công sang học feature từ dữ liệu Level 3; tín hiệu/nhiễu thấp, không dừng, lấy mẫu không đều, chuỗi dài; inference trong ngân sách latency.", "optiver-2026-market-data-deep-learning"),
]),
"man-group": ("Man Group", """Quỹ đầu tư giao dịch hệ thống hơn 35 năm; Python là nền tảng phát triển chính, đội Python Platform phục vụ hàng trăm người dùng mỗi ngày. Năm 2025 đội này profile pip và gửi loạt PR upstream làm `pip install` nhanh gấp đôi và download nhanh gấp 7 [[mangroup-2025-pip-install-nhanh-gap-doi]]; năm 2026 tiếp tục xuống CPython, đưa zlib-ng vào Python 3.14 và sửa mức nén mặc định của `gzip` tồn tại từ 1997 [[mangroup-2026-faster-python-3-14]].""", [
 (2025, "3. Quy mô lớn", "Profile pip: lỗi bậc hai khi in tóm tắt, tạo thư mục từng file, chunk tải 10 KB, thanh tiến trình 30% thời gian, cache requirement nhỏ; install ×2, download ×7, CPU /3.", "mangroup-2025-pip-install-nhanh-gap-doi"),
 (2025, "4. Điều chỉnh", "Python 3.14 (Windows, cuối 2025) chuyển zlib → zlib-ng: giải nén khoảng ×2, nén khoảng ×3, CRC ×10–100; sửa mức nén mặc định 9 của gzip/tarfile cho 3.15 (bài 5/2026).", "mangroup-2026-faster-python-3-14"),
]),
"lmax": ("LMAX", """Sàn giao dịch phái sinh cho nhà đầu tư cá nhân, thuộc Betfair. Nguồn duy nhất trong wiki là bài năm 2011 của Martin Fowler, viết theo lời kể của đội LMAX: sau khi prototype actor model cho thấy CPU bận quản lý queue hơn chạy logic, họ đưa toàn bộ logic sàn lên một thread trong RAM (6 triệu lệnh/giây), bền nhờ event sourcing và ba bản chạy song song, với I/O xung quanh qua Disruptor, một ring buffer không lock [[lmax-2011-lmax-architecture]].""", [
 (2011, "2. Tăng trưởng", "(Theo Fowler) Logic sàn một thread trong RAM, event sourcing + snapshot đêm + ba bản xử lý song song, Disruptor ring buffer không lock, single-writer principle.", "lmax-2011-lmax-architecture"),
]),
})
LABEL[("jane-street", 2012, "janestreet-2025-build-system-ocaml")] = "2012→2025"
LABEL[("jane-street", 2012, "janestreet-2026-flex-model-feature-engineering")] = "2012→2022"
LABEL[("hudson-river-trading", 2023, "hrt-2025-python-fork-lazy-imports")] = "2023→2025"

# Đợt 51 (2026-10-21): dựng lại WhatsApp từ blog (như Stack Overflow); 19 bài ngoài sheet (HighScalability 2014 talk Rick Reed, Signal 2014/2016, engineering.fb.com 2021–2026); concept mới ma-hoa-dau-cuoi-va-quyen-rieng-tu
WA_STORY = """WhatsApp là ca hiếm: blog kỹ thuật gần như chỉ kể hai giai đoạn, và hai giai đoạn ấy giải hai bài khác hẳn nhau. **Giai đoạn Erlang (2011–2014)** là câu chuyện tối ưu một hệ nhỏ người: năm 2012, một server FreeBSD + Erlang giữ 2,28 triệu kết nối TCP mà vẫn dư CPU [[whatsapp-2012-2-trieu-ket-noi]]. Bản tóm tắt của HighScalability đầu 2014 (nguồn thứ cấp) kể phần nền: server bắt đầu từ ejabberd rồi viết lại phần lớn, đổi XMPP sang giao thức riêng; tin nhắn chỉ xếp hàng trên server tới khi client lấy; đi từ 200K lên 2,8 triệu kết nối mỗi máy bằng cách gỡ tranh chấp lock trong BEAM và FreeBSD; đầu 2014 có 450 triệu user, 50 tỉ tin/ngày, 32 kỹ sư [[whatsapp-2014-kien-truc-erlang]]. Talk của Rick Reed tháng 3/2014 (cũng qua HighScalability) cho bức ảnh backend sau khi traffic tăng 10 lần: khoảng 550 server thuê bare metal ở SoftLayer, 147 triệu kết nối đồng thời, khoảng 10 người làm Erlang kiêm ops. Họ chủ động **hạ** xuống 1 triệu kết nối/máy để có chỗ hấp thụ đỉnh, cô lập theo node đích để chỗ chậm không lan, cho Mnesia chạy không transaction bằng cách dồn mọi truy cập một record về một process, thêm write-back cache cho kho tin offline. Incident 210 phút ngày 22/2/2014 đến từ một router bỏ VLAN khiến pg2 nhắn tin bậc n³ [[whatsapp-2014-rick-reed-11000-core]]. Nguyên tắc nối hai giai đoạn: server không giữ tin lâu dài.

**Giai đoạn mã hoá đầu cuối (từ 2014)** biến nguyên tắc đó thành lời hứa: server không được đọc. Theo Open Whisper Systems, cuối 2014 Signal Protocol vào client Android cho tin 1:1 [[whatsapp-2014-hop-tac-signal-protocol]], và tới 4/2016 phủ mọi loại liên lạc trên mọi client cho hơn 1 tỉ user, với chặn hạ cấp và security code toàn số [[whatsapp-2016-e2ee-hoan-tat]]. Từ đó gần như mọi bài trên engineering.fb.com là cách làm lại một việc "bình thường" khi server mù: thu metric vận hành bằng token ẩn danh (DIT, 2021) [[whatsapp-2021-de-identified-telemetry]] trên một dịch vụ multi-tenant chung của Meta [[meta-2022-anonymous-credential-service]]; bỏ mô hình "điện thoại là source of truth" để có multi-device, fan-out dời về client [[whatsapp-2021-multi-device]]; sao lưu bằng khoá trong HSM [[whatsapp-2021-e2ee-backup]], năm 2026 thành đội HSM replication theo đa số [[whatsapp-2026-e2ee-backup-hsm]]. Lớp kế tiếp là chống chính nhà vận hành: Code Verify cho web [[whatsapp-2022-code-verify]], key transparency với thư mục append-only gom batch theo epoch [[whatsapp-2023-key-transparency]], rồi IPLS ghép HSM với thư mục đó để lưu danh bạ [[whatsapp-2024-ipls-danh-ba]]. Tấn công dời về thiết bị, nên có Device Verification chống malware [[whatsapp-2023-device-verification]], giao thức tắt chuông do server thực thi chống zero-click [[whatsapp-2023-cuoc-goi-qua-relay]], và thư viện media viết lại bằng Rust (160K dòng C++ → 90K dòng Rust) [[whatsapp-2026-rust-wamedia]].

**Giai đoạn điều chỉnh (từ 2024)** đến từ bên ngoài: luật DMA buộc mở cho bên thứ ba, và theo Meta lời hứa E2EE không giữ nguyên được khi không kiểm soát client bên kia [[whatsapp-2024-interoperability-eu]]; AI buộc đưa tính toán phía server vào TEE với attestation và định tuyến ẩn danh [[whatsapp-2025-private-processing]], còn phân loại lừa đảo chạy trên máy và chỉ đo bằng số đếm gộp có differential privacy [[whatsapp-2026-canh-bao-lua-dao]]. Phía cuộc gọi, codec MLow (2024) tối ưu cho máy cũ và network kém, nơi có hàng chục triệu cuộc gọi WhatsApp mỗi ngày [[whatsapp-2024-mlow-codec]]. Về tải, World Cup 2026 lập kỷ lục hơn 30 triệu tin/giây; Meta không dời tải liên vùng (mọi vùng đỉnh cùng lúc) và không đóng băng deploy [[meta-2026-world-cup-ky-luc-traffic]]. **Khoảng trống:** chưa có bài blog nào kể server WhatsApp đổi ra sao sau khi về Facebook (SoftLayer/FreeBSD → hạ tầng Facebook, Linux, container); phần đó mới chỉ có trong các talk hội nghị."""
C["whatsapp"] = (C["whatsapp"][0], WA_STORY, C["whatsapp"][2] + [
 (2014, "3. Quy mô lớn", "(Qua HighScalability, talk Rick Reed 3/2014) 465 triệu user, ~550 server SoftLayer, 147 triệu kết nối đồng thời; hạ xuống 1 triệu kết nối/máy, cô lập theo node đích, Mnesia không transaction (một process mỗi record), write-back cache kho offline; incident 210 phút ngày 22/2 do pg2 nhắn bậc n³.", "whatsapp-2014-rick-reed-11000-core"),
 (2014, "3. Quy mô lớn", "(Theo Open Whisper Systems) Signal Protocol vào client Android, mã hoá mặc định tin 1:1; group, media, nền tảng khác làm sau.", "whatsapp-2014-hop-tac-signal-protocol"),
 (2015, "3. Quy mô lớn", "Stagefright: thư viện media wamedia (C++) được sửa để chặn file MP4 không chuẩn trước khi tới thư viện Android (kể lại trong bài 2026).", "whatsapp-2026-rust-wamedia"),
 (2016, "3. Quy mô lớn", "(Theo Open Whisper Systems) E2EE hoàn tất trên mọi loại liên lạc và mọi client, hơn 1 tỉ user; chặn hạ cấp, security code 12 nhóm 5 chữ số.", "whatsapp-2016-e2ee-hoan-tat"),
 (2020, "3. Quy mô lớn", "DIT: metric vận hành không gắn danh tính bằng token VOPRF lấy trước, log qua kết nối không xác thực; dùng lại token 64 lần/ngày; rollout toàn cầu 2021 (100 tỉ tin, 1 tỉ cuộc gọi/ngày).", "whatsapp-2021-de-identified-telemetry"),
 (2021, "4. Điều chỉnh", "Multi-device: mỗi thiết bị một identity key, client fan-out mã hoá N lần, trạng thái app sync dạng mã hoá; bỏ mô hình điện thoại là source of truth.", "whatsapp-2021-multi-device"),
 (2021, "3. Quy mô lớn", "Sao lưu E2EE: khoá trong Backup Key Vault trên HSM giới hạn số lần thử mật khẩu, phân tán nhiều data center; hơn 2 tỉ user.", "whatsapp-2021-e2ee-backup"),
 (2022, "3. Quy mô lớn", "(Bài của Meta) ACS: dịch vụ xác thực ẩn danh multi-tenant, hàng trăm nghìn request/giây cho DIT; giới hạn dùng lại credential, dithering, rate limiter toàn cục, SDK tự phục vụ.", "meta-2022-anonymous-credential-service"),
 (2022, "3. Quy mô lớn", "Code Verify: extension so hash mã WhatsApp Web với hash do Cloudflare giữ.", "whatsapp-2022-code-verify"),
 (2023, "3. Quy mô lớn", "Key transparency: thư mục public key append-only (AKD, Rust), hàng chục nghìn lần đổi key/phút gom thành epoch, audit proof công khai.", "whatsapp-2023-key-transparency"),
 (2023, "3. Quy mô lớn", "Device Verification chống malware lấy authentication key: security-token làm mới khi lấy tin offline, challenge ẩn.", "whatsapp-2023-device-verification"),
 (2023, "3. Quy mô lớn", "Cuộc gọi: tắt chuông người lạ bằng giao thức server thực thi + privacy token; tuỳ chọn relay giấu IP.", "whatsapp-2023-cuoc-goi-qua-relay"),
 (2024, "4. Điều chỉnh", "Interop theo DMA: bên thứ ba nối vào server WhatsApp bằng giao thức của WhatsApp + Signal Protocol, xác thực OpenID/JWT trong Noise handshake.", "whatsapp-2024-interoperability-eu"),
 (2024, "3. Quy mô lớn", "(Bài của Meta) Codec MLow: gấp đôi chất lượng Opus ở 6 kbps, ít tính toán hơn 10%; đang rollout cho WhatsApp.", "whatsapp-2024-mlow-codec"),
 (2024, "3. Quy mô lớn", "IPLS lưu danh bạ mã hoá: khoá trong HSM, danh tính kiểm qua AKD, Cloudflare ký mỗi epoch.", "whatsapp-2024-ipls-danh-ba"),
 (2025, "4. Điều chỉnh", "Private Processing: AI trên chat trong TEE, RA-TLS đối chiếu ledger, OHTTP + credential ẩn danh, stateless.", "whatsapp-2025-private-processing"),
 (2026, "4. Điều chỉnh", "wamedia viết lại song song bằng Rust (160K dòng C++ → 90K dòng Rust), differential fuzzing; bộ kiểm Kaleidoscope.", "whatsapp-2026-rust-wamedia"),
 (2026, "3. Quy mô lớn", "Đội HSM sao lưu replication theo đa số; khoá đội HSM cho Messenger phân phối qua network, Cloudflare ký.", "whatsapp-2026-e2ee-backup-hsm"),
 (2026, "3. Quy mô lớn", "(Bài của Meta) World Cup: hơn 30 triệu tin/giây, 8,4 tỉ tin trong 5 phút; không dời tải liên vùng, không đóng băng deploy.", "meta-2026-world-cup-ky-luc-traffic"),
 (2026, "4. Điều chỉnh", "Scam Alert: model trên máy, model đưa lên ledger trước khi phục vụ, đo bằng confidential federated analytics, client tự chia nhóm A/B.", "whatsapp-2026-canh-bao-lua-dao"),
])
LABEL[("whatsapp", 2020, "whatsapp-2021-de-identified-telemetry")] = "2020→2021"
for k, add, story in [
 ("meta", [(2022, "3. Quy mô lớn", "ACS: dịch vụ xác thực ẩn danh multi-tenant (Twine, Thrift, ZippyDB); khoá riêng mỗi use case, giới hạn dùng lại credential, dithering + rate limiter toàn cục, cổng tự phục vụ và SDK.", "meta-2022-anonymous-credential-service"),
           (2026, "3. Quy mô lớn", "World Cup 2026: đỉnh theo giờ nghỉ của trận; đệm capacity cấp trước, giảm cấp theo quốc gia, chặn lan xuống hệ dữ liệu; WhatsApp không dời tải liên vùng, không đóng băng deploy.", "meta-2026-world-cup-ky-luc-traffic")],
  " Ở tầng quyền riêng tư, năm 2022 Meta biến xác thực ẩn danh thành dịch vụ multi-tenant (ACS), với bài học về chi phí tăng theo traffic và đỉnh nhân tạo từ client gửi theo lịch [[meta-2022-anonymous-credential-service]]. World Cup 2026 là bài load testing lớn nhất: đệm capacity cấp trước, giảm cấp theo quốc gia, và lần đầu không đóng băng deploy trong sự kiện [[meta-2026-world-cup-ky-luc-traffic]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 52 (2026-10-21): phần còn lại của ứng viên quant/trading (Jane Street ×7, HRT ×5, Optiver ×2); không có công ty hay concept mới
for k, add, story in [
 ("jane-street", [(2018, "3. Quy mô lớn", "Xáo trộn tập huấn luyện lớn hơn RAM (220 triệu mẫu) bằng hai lượt tuần tự gộp vào tiền xử lý: khoảng một ngày thay vì khoảng 2,75 năm nếu đọc ngẫu nhiên.", "janestreet-2018-shuffle-big-dataset"),
                  (2020, "3. Quy mô lớn", "Chuyển allocator OCaml next-fit → best-fit; so bằng đường cong không gian–thời gian khi quét `space_overhead`, đo bằng RSS.", "janestreet-2020-memory-allocator-showdown"),
                  (2020, "3. Quy mô lớn", "Memtrace: profile bộ nhớ lấy mẫu (OCaml 4.11) chạy được trong production, thay Spacetime ghi mọi lần cấp phát.", "janestreet-2020-memtrace"),
                  (2025, "4. Điều chỉnh", "Đặt tên OxCaml cho nhánh compiler production: tập cha của OCaml, phần mở rộng hiệu năng không hứa ổn định, hướng về upstream.", "janestreet-2025-introducing-oxcaml"),
                  (2025, "3. Quy mô lớn", "Bug kernel NFS/Kerberos làm hệ dữ liệu giao dịch Gord thỉnh thoảng nhận `-EACCES`; tái hiện bằng FUSE + bpftrace, hai bản vá vào Linux 6.16.", "janestreet-2025-higgs-bugson-linux-kernel"),
                  (2025, "3. Quy mô lớn", "Thêm Antithesis cho Aria bên cạnh network mô phỏng, fuzz, chaos; bắt bug trả dữ liệu hỏng khi phục vụ client vùng khác sau restart từ snapshot.", "janestreet-2025-tested-to-battle-tested"),
                  (2026, "4. Điều chỉnh", "Mode `local`/`unique` của OxCaml cho cầu nối PyOCaml: object Python lớn được giải phóng ngay thay vì chờ GC của OCaml.", "janestreet-2026-oxcaml-refcount-python")],
  " Các bài cũ hơn cho thấy cùng một thói quen đo kỹ trước khi đổi: năm 2018 một researcher kể cách xáo trộn tập huấn luyện lớn hơn RAM bằng hai lượt tuần tự [[janestreet-2018-shuffle-big-dataset]]; năm 2020 họ chuyển allocator sang best-fit sau khi so cả đường cong không gian–thời gian [[janestreet-2020-memory-allocator-showdown]] và đưa profile bộ nhớ lấy mẫu Memtrace vào production [[janestreet-2020-memtrace]]. Năm 2025 nhánh compiler production được đặt tên OxCaml [[janestreet-2025-introducing-oxcaml]], và tới 2026 mode của nó được dùng để cầu nối Python giải phóng data frame đúng lúc [[janestreet-2026-oxcaml-refcount-python]]. Cũng năm 2025, một bug giao thức trong kernel làm hệ dữ liệu giao dịch Gord thỉnh thoảng nhận lỗi quyền trên NFS [[janestreet-2025-higgs-bugson-linux-kernel]], và Aria thêm Antithesis vào bộ test vốn đã dày [[janestreet-2025-tested-to-battle-tested]]."),
 ("hudson-river-trading", [(2021, "3. Quy mô lớn", "Kiểm chứng FPGA bằng co-simulation cocotb + Verilator: dùng lại code C++/Python, hàng nghìn mô phỏng mỗi developer, cùng test chạy trong lab.", "hrt-2021-verify-custom-hardware"),
                           (2023, "4. Điều chỉnh", "Codebase Python nghiên cứu bị tangle (import trên 30 s): Tangle Tools dựng dependency graph, max-flow chỉ chỗ cắt, refactor bằng libcst, luật phụ thuộc trong CI.", "hrt-2023-dependency-graph-python"),
                           (2024, "4. Điều chỉnh", "Type annotation + mypy cho logic nghiệp vụ dùng chung (lịch thị trường): đổi API thì type checker chỉ ra chỗ gọi bị ảnh hưởng.", "hrt-2024-python-type-annotations"),
                           (2025, "3. Quy mô lớn", "HRTWorker bọc SharedWorker để nhiều tab GUI vận hành dùng chung một lần nạp dữ liệu realtime.", "hrt-2025-hrtworker-sharedworker"),
                           (2026, "4. Điều chỉnh", "slang-server: language server SystemVerilog open source, indexer nhanh khoảng 10 lần; cùng test chạy trên Verilator và simulator thương mại.", "hrt-2026-systemverilog-language-server")],
  " Ở phía phần cứng, năm 2021 họ kiểm chứng FPGA bằng cocotb và Verilator để test viết bằng Python và không bị license giới hạn [[hrt-2021-verify-custom-hardware]]; năm 2026 thêm language server SystemVerilog open source [[hrt-2026-systemverilog-language-server]]. Codebase Python được gỡ tangle bằng dependency graph và luật trong CI năm 2023 [[hrt-2023-dependency-graph-python]], rồi dựa vào type annotation để đổi logic dùng chung an toàn [[hrt-2024-python-type-annotations]]. Năm 2025, GUI vận hành dùng SharedWorker để nhiều tab chia nhau một lần nạp dữ liệu [[hrt-2025-hrtworker-sharedworker]]."),
 ("optiver", [(2026, "4. Điều chỉnh", "Stack HFT châu Á qua ba thế hệ: đồ thị trực quan → DSL biên dịch → native end-to-end (năm từng thế hệ không nêu).", "optiver-2026-latency-and-iteration"),
              (2026, "4. Điều chỉnh", "Agent viết component quản lý phiên cho sàn mới, chạy theo pha có cổng kiểm chứng; theo Optiver thời gian ra thị trường giảm 75%.", "optiver-2026-agentic-sdlc")],
  " Cũng năm 2026, một trưởng nhóm ở Thượng Hải kể stack HFT qua ba thế hệ, từ đồ thị trực quan qua DSL biên dịch tới native end-to-end, với chi phí lặp được coi ngang latency [[optiver-2026-latency-and-iteration]], và đội platform cho agent viết component kết nối sàn mới qua một quy trình nhiều pha có cổng kiểm chứng [[optiver-2026-agentic-sdlc]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 53 (2026-10-21): danh sách ứng viên đợt 48 trong sheet 'Tất cả bài' (24 bài); 6 công ty mới: square, box, basecamp, heroku, youtube, plentyoffish
C.update({
"square": ("Square", """Công ty thanh toán; nguồn duy nhất trong wiki là bài 11/2018 về Cash App. Cash App bắt đầu từ một thử nghiệm Hack Week trên một MySQL; cuối 2016 đã dùng hết cache, chuyển dữ liệu cũ, replica đọc và phần cứng đắt, nên shard bằng Vitess. Vì giữ tiền của khách, họ không chấp nhận transaction xuyên shard trong đường xử lý tiền và đổi domain model quanh entity group (khách hàng); split đầu tiên khoảng 11/2017 là vertical split dưới một giây downtime [[square-2018-sharding-cash]].""", [
 (2016, "2. Tăng trưởng", "Một MySQL hết cách scale (cache, chuyển dữ liệu lịch sử, replica, phần cứng); chọn Vitess thay vì tự làm.", "square-2018-sharding-cash"),
 (2017, "2. Tăng trưởng", "Shard split đầu tiên: vertical split bằng replay binlog + `MigrateServedFrom`, dưới 1 giây downtime; entity group theo khách hàng, không transaction xuyên shard cho tiền.", "square-2018-sharding-cash"),
]),
"box": ("Box", """Dịch vụ lưu trữ và chia sẻ file cho doanh nghiệp; nguồn duy nhất trong wiki là bài 11/2018 về hạ tầng analytics. Box coi S3 là source of truth cho dữ liệu analytics, nên tính nhất quán cuối của `list()` (lúc đó) biến thành nguy cơ mất dữ liệu ở bước dedupe và ETL; họ viết Snitch, một filesystem kế thừa S3A với metastore DynamoDB, và phải ép mọi thành phần dùng nó qua cấu hình Hadoop chung [[box-2018-snitch-s3-consistency]].""", [
 (2017, "3. Quy mô lớn", "Snitch: S3A + metastore DynamoDB phát hiện và chờ list nhất quán, salt lock chống hot partition, ép qua core-site.xml; chạy hơn một năm (bài 11/2018).", "box-2018-snitch-s3-consistency"),
]),
"basecamp": ("Basecamp", """Phần mềm quản lý dự án (37signals); hai nguồn đầu trong wiki là báo cáo incident gửi khách. Tháng 3/2019 network incident phía nhà cung cấp cloud làm Basecamp 2 và search của Basecamp 3 offline khoảng 8,5 giờ, vì đường chính, đường dự phòng và đường tạm cùng đi qua nhà cung cấp đó [[basecamp-2019-search-outage]]. Cuối 8/2020, ba incident trong năm ngày ở hai data center on-prem: hai đường network "độc lập" chung một điểm ở nhà mạng, Redis liên DC rơi vào vòng resync, hardware load balancer crash và router không theo kịp failover; họ tính chuyển sang software load balancer [[basecamp-2020-ba-su-co-mot-tuan]].""", [
 (2019, "3. Quy mô lớn", "Network incident nhà cung cấp cloud: Basecamp 2 và search Basecamp 3 offline khoảng 8,5 giờ; mọi đường dự phòng cùng nhà cung cấp.", "basecamp-2019-search-outage"),
 (2020, "3. Quy mô lớn", "Ba incident trong 5 ngày: phụ thuộc ẩn giữa hai nhà mạng, Redis vượt replication buffer, hardware LB crash + router không đồng bộ; kế hoạch thay LB phần cứng bằng phần mềm.", "basecamp-2020-ba-su-co-mot-tuan"),
]),
"heroku": ("Heroku", """Nền tảng PaaS, quản lý hàng triệu database cho khách. Nguồn duy nhất trong wiki là bài 6/2018: vá một lỗ hổng Redis bị cấm công bố trên toàn fleet trong năm tuần nhờ image bất biến, thay standby trước rồi failover trong cửa sổ maintenance của từng khách, và lên lịch thay máy theo giờ làm việc của on-call engineer [[heroku-2018-rolling-redis-fleet]].""", [
 (2018, "3. Quy mô lớn", "Fleet roll Redis (CVE-2018-11218): image mới, thay standby, failover theo cửa sổ maintenance, giới hạn song song, chỉ chạy trong giờ làm việc của on-call; xong trong 5 tuần.", "heroku-2018-rolling-redis-fleet"),
]),
"youtube": ("YouTube", """Nguồn duy nhất trong wiki là bản tóm tắt của HighScalability (2007) cho một talk của YouTube, nguồn thứ cấp với số liệu 2006–2007: 100 triệu lượt xem/ngày với một nhóm rất nhỏ, vòng lặp tìm và sửa bottleneck nhiều lần mỗi ngày. Video phổ biến lên CDN, video long tail phục vụ từ colo nơi cache ít tác dụng; thumbnail nhiều file nhỏ khó hơn video và được chuyển sang BigTable; database đi từ master + read slave sang shard theo user, giảm 30% phần cứng [[youtube-2007-highscalability-kien-truc]].""", [
 (2006, "2. Tăng trưởng", "(Qua HighScalability) 100 triệu lượt xem/ngày (7/2006); Python + MySQL + lighttpd; CDN cho video phổ biến, BigTable cho thumbnail; master + read slave → shard theo user.", "youtube-2007-highscalability-kien-truc"),
]),
"plentyoffish": ("PlentyOfFish", """Site hẹn hò do nhà sáng lập Markus Frind vận hành một mình. Nguồn duy nhất trong wiki là bản tóm tắt của HighScalability (2007, cập nhật tới 2009), nguồn thứ cấp: 1,2 tỉ page view/tháng trên 2 web server và 3 DB server Windows/SQL Server, sticky session ở load balancer phần cứng, CDN cho ảnh, tách đọc/ghi và denormalize; tới 2009 vẫn scale up lên máy DB 512 GB RAM [[plentyoffish-2007-highscalability-kien-truc]].""", [
 (2007, "1. Khởi đầu", "(Qua HighScalability) Một người, 2 web + 3 DB server, ServerIron sticky session, Akamai, gzip mọi output, tách đọc/ghi; 2009 máy DB 512 GB RAM, RamSan.", "plentyoffish-2007-highscalability-kien-truc"),
]),
})
for k, add, story in [
 ("zalando", [(2022, "3. Quy mô lớn", "Transactional outbox trên AWS: DynamoDB Streams làm outbox, Lambda phát lên Nakadi, SQS DLQ + CronJob gửi lại; không giữ thứ tự event.", "zalando-2022-transactional-outbox-dynamodb")],
  " Năm 2022, Zalando Payments tách việc phát event khỏi synchronous request bằng transactional outbox dựa trên DynamoDB Streams và Lambda, chấp nhận event lệch thứ tự để request chỉ còn phụ thuộc DynamoDB [[zalando-2022-transactional-outbox-dynamodb]]."),
 ("dropbox", [(2014, "3. Quy mô lớn", "Script nâng OS cài lại cả cặp master-replica đang chạy; khôi phục từ backup mất gần hai ngày; thêm kiểm trạng thái tại máy và replay binlog song song.", "dropbox-2014-outage-post-mortem"),
              (2018, "3. Quy mô lớn", "Bandaid (Go): service proxy với queue LIFO user-space, worker pool cố định, canary theo trọng số, nhiều thuật toán LB, retry loại host đã thử.", "dropbox-2018-bandaid-service-proxy"),
              (2019, "3. Quy mô lớn", "Kafka: test tự động tìm biên throughput bằng binary search, khoảng 60 MB/s/broker, cấp 50 MB/s để chịu 20% broker offline.", "dropbox-2019-kafka-throughput-limit"),
              (2015, "4. Điều chỉnh", "Python 2 → 3 cho app desktop: Hack Week 2015/2016, CI chế độ Python 3, bật dần test và mypy, code chạy cả hai, giai đoạn lai khoảng 7 tháng (bài 2/2019).", "dropbox-2019-python-3-tang-dan"),
              (2019, "3. Quy mô lớn", "Bandaid LB dùng utilization do backend gắn vào response + lỗi gần đây + decay; tải giữa backend đều hơn.", "dropbox-2019-bandaid-load-balancing")],
  " Các bài cũ hơn kể nền móng: tháng 1/2014 một script nâng OS cài lại cả cặp master-replica đang chạy và việc khôi phục từ backup kéo dài gần hai ngày, dẫn tới kiểm trạng thái ngay trên máy đích [[dropbox-2014-outage-post-mortem]]. Bandaid, service proxy tự viết bằng Go, dùng queue LIFO trong user-space và canary theo trọng số (2018) [[dropbox-2018-bandaid-service-proxy]], rồi load balancing theo utilization do backend tự báo (2019) [[dropbox-2019-bandaid-load-balancing]]. Năm 2019 đội Jetstream tự động tìm biên throughput của Kafka [[dropbox-2019-kafka-throughput-limit]], và đội desktop kể cách chuyển hơn 1 triệu dòng Python sang Python 3 mà vẫn phát bản Python 2 [[dropbox-2019-python-3-tang-dan]]."),
 ("slack", [(2025, "3. Quy mô lớn", "Anomaly Event Response: phát hiện bất thường theo ngưỡng từng tổ chức, tự cắt session trong vài phút, audit log nối về session gốc.", "slack-2025-anomaly-event-response")],
  " Về bảo mật, năm 2025 Slack thêm phản ứng tự động: phát hiện hành vi bất thường theo baseline của từng tổ chức và tự cắt session của user trong vài phút [[slack-2025-anomaly-event-response]]."),
 ("airbnb", [(2011, "2. Tăng trưởng", "Incident EBS us-east 4/2011: khoảng 30 phút downtime nhờ RDS Multi-AZ; job nền và search phụ thuộc slave, deploy giữa incident làm hết RAM.", "airbnb-2011-aws-outage"),
             (2015, "3. Quy mô lớn", "Nebula: delta DynamoDB + snapshot HFile sau một API versioned, pipeline Spark merge; làm lại search indexing build offline, deploy như binary (bài 12/2016).", "airbnb-2016-nebula")],
  " Ngược về đầu: incident AWS tháng 4/2011 chỉ gây khoảng 30 phút downtime nhờ RDS Multi-AZ, nhưng lộ ra phụ thuộc ngầm của job nền và search vào slave [[airbnb-2011-aws-outage]]. Năm 2015–2016, Nebula ghép delta store trên DynamoDB với snapshot tĩnh để vừa phục vụ ms vừa thao tác hàng loạt, và search indexing được làm lại theo kiểu build offline rồi deploy như binary [[airbnb-2016-nebula]]."),
 ("pinterest", [(2011, "2. Tăng trưởng", "Sharding MySQL: 4.096 shard ảo, ID 64 bit chứa shard/type/local, object JSON + bảng mapping, chỉ đọc/ghi master; chạy từ đầu 2012 (bài 8/2015).", "pinterest-2015-sharding-mysql")],
  " Chi tiết storage layer được kể năm 2015: 4.096 shard ảo trên MySQL, ID 64 bit tự chỉ shard, object dạng JSON để không phải ALTER, và nguyên tắc không đọc slave trong production [[pinterest-2015-sharding-mysql]]."),
 ("quora", [(2020, "3. Quy mô lớn", "Từ vertical sharding (chuyển bảng giữa partition) sang horizontal sharding theo bảng, range-based; migrate qua dark read/write, cutover bằng rename, replay ngược.", "quora-2020-mysql-sharding")],
  " Năm 2020, Quora kể việc tự làm sharding MySQL: từ chuyển cả bảng giữa các partition sang shard theo dải cho vài bảng lớn, migrate qua dark read/write và replay ngược để có đường lùi [[quora-2020-mysql-sharding]]."),
 ("twitter", [(2014, "3. Quy mô lớn", "(Qua HighScalability, talk Yao Yue) Redis 105 TB RAM, 39 triệu QPS: fork 2.4 thêm Hybrid List và BTree, cluster qua proxy, log tổng hợp tại máy.", "twitter-2014-redis-105tb")],
  " Ở cache layer, theo talk của Yao Yue năm 2014 (qua HighScalability), Redis giữ timeline trên hơn 10.000 instance với kiểu dữ liệu tự thêm để latency ghi khi fan-out dự đoán được [[twitter-2014-redis-105tb]]."),
 ("jepsen", [(2013, "3. Quy mô lớn", "Kafka 0.8 (thiết kế replication): ISR co về một node rồi chạy leader election, mất 520/987 ghi đã ack.", "jepsen-2013-kafka-0-8"),
             (2013, "3. Quy mô lớn", "Cassandra 2.0.0: last-write-wins mất 28% ghi khi sửa cell, row isolation theo xác suất, lightweight transaction mất 1–5% ghi.", "jepsen-2013-cassandra-2-0"),
             (2022, "3. Quy mô lớn", "Redpanda 21.10.1: 10 vấn đề (ghi trùng mặc định, aborted read, mất ghi transaction); transaction Kafka không cô lập ghi.", "jepsen-2022-redpanda-21-10-1"),
             (2025, "3. Quy mô lớn", "RDS for PostgreSQL Multi-AZ: Long Fork khi đọc từ replica do thứ tự visibility của primary và WAL khác nhau.", "jepsen-2025-rds-postgresql-17-4"),
             (2025, "3. Quy mô lớn", "NATS 2.12.1: fsync mỗi 2 phút + crash OS hoặc file hỏng gây mất message đã ack và split-brain.", "jepsen-2025-nats-2-12-1")],
  " Các báo cáo khác cho thấy cùng một mẫu qua hơn một thập kỷ: năm 2013, thiết kế replication của Kafka 0.8 mất một nửa số ghi đã ack khi ISR co về một node [[jepsen-2013-kafka-0-8]], và Cassandra mất ghi khi sửa cell do last-write-wins [[jepsen-2013-cassandra-2-0]]; năm 2022 Redpanda ghi trùng với cấu hình mặc định [[jepsen-2022-redpanda-21-10-1]]; năm 2025 RDS for PostgreSQL vi phạm Snapshot Isolation khi đọc từ replica [[jepsen-2025-rds-postgresql-17-4]] và NATS mất dữ liệu khi crash cấp OS vì fsync lười [[jepsen-2025-nats-2-12-1]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
LABEL[("dropbox", 2015, "dropbox-2019-python-3-tang-dan")] = "2015→2019"
LABEL[("airbnb", 2015, "airbnb-2016-nebula")] = "2015→2016"
LABEL[("pinterest", 2011, "pinterest-2015-sharding-mysql")] = "2011→2012"
LABEL[("box", 2017, "box-2018-snitch-s3-consistency")] = "~2017"

# Đợt 54 (2026-10-21): lọc lại sheet 'Tất cả bài' (24 bài + 2 phần ngoài sheet của series Etsy Vitess); 1 công ty mới: asana
C.update({
"asana": ("Asana", """Phần mềm quản lý công việc; hai nguồn trong wiki đều về data layer. Asana shard theo domain (tenant) từ 2015, nhưng một phần dữ liệu dùng chung cho mọi workspace vẫn nằm trong một MySQL trên RDS. Mùa hè 2019, ba lần downtime vì database đó: failover thành công nhưng máy mới cũng quá tải do positive feedback loop, nên họ thêm admission control ở cả InnoDB lẫn ứng dụng và load test tới khi hỏng [[asana-2019-phan-tich-downtime]]. Cuối 2019, vùng EU cho data residency buộc đổi giả định "đọc được mọi DB" thành "mỗi session chỉ chạm master shard và một domain shard" [[asana-2020-data-center-eu]].""", [
 (2019, "3. Quy mô lớn", "Ba lần downtime (92/51/34 phút) vì DB dùng chung: positive feedback loop sau failover; admission control (innodb_thread_concurrency + ứng dụng), Redis lock, load test tới khi hỏng.", "asana-2019-phan-tich-downtime"),
 (2019, "3. Quy mô lớn", "Vùng EU: domain DB không mở qua ranh giới vùng, master shard ở Mỹ qua mesh xuyên vùng, mỗi session một domain shard (bài 3/2020).", "asana-2020-data-center-eu"),
]),
})
for k, add, story in [
 ("discord", [(2019, "3. Quy mô lớn", "Sorted set cho member list bằng Rust NIF trong Elixir: 0,6–3,7 µs tới 1 triệu phần tử (bản Elixir thuần 640 µs ở 250.000).", "discord-2019-rust-scale-elixir"),
              (2022, "3. Quy mô lớn", "Super-disk cho ScyllaDB trên GCP: md RAID0 Local SSD + RAID1 write-mostly với Persistent Disk; đọc local, bền nhờ network disk.", "discord-2022-super-disk"),
              (2023, "3. Quy mô lớn", "Guild hơn 1 triệu người online: passive session (−90% fan-out), relay, ETS + worker, sửa GC virtual binary heap.", "discord-2023-maxjourney"),
              (2024, "3. Quy mô lớn", "Gateway zlib → zstandard streaming qua dark launch, passive update delta; −40% bandwidth.", "discord-2024-giam-websocket-40"),
              (2026, "4. Điều chỉnh", "Scylla Control Plane (Rust): task có precondition, idempotent, workflow YAML theo zone, resume bằng SQLite; dựng cluster 36 giờ → dưới 2 giờ.", "discord-2026-tu-dong-hoa-scylladb")],
  " Quanh tầng realtime, Discord hạ cấu trúc hot data xuống Rust qua NIF (2019) [[discord-2019-rust-scale-elixir]], rồi đẩy một guild lên hơn 1 triệu người online bằng passive session, relay và ETS, kèm một lần sửa GC của BEAM (2023) [[discord-2023-maxjourney]], và giảm 40% bandwidth gateway bằng zstandard streaming (2024) [[discord-2024-giam-websocket-40]]. Ở storage layer, họ ghép Local SSD với network disk bằng software RAID để ScyllaDB đọc nhanh mà vẫn bền (2022) [[discord-2022-super-disk]], và năm 2026 thay script vận hành bằng một control plane có precondition và resume cho hàng trăm node ScyllaDB [[discord-2026-tu-dong-hoa-scylladb]]."),
 ("airbnb", [(2016, "2. Tăng trưởng", "Fork MaxScale làm proxy pool kết nối MySQL: N:M kết nối, throttle khi pool cạn, blocklist query nguy hiểm; hơn 15 service proxy.", "airbnb-2016-maxscale-proxy"),
             (2012, "3. Quy mô lớn", "Báo cáo tài chính: ETL MySQL bằng trigger (2012–2016, cuối đời hơn 24 giờ) → Spark/Scala theo event handler, subledger kế toán kép, 4–5 giờ (bài 3/2017).", "airbnb-2017-financial-reporting"),
             (2019, "3. Quy mô lớn", "Orpheus: thư viện idempotency cho thanh toán SOA, Pre-RPC/RPC/Post-RPC, lease, chỉ đọc master; nhất quán five nines.", "airbnb-2019-tranh-thanh-toan-kep")],
  " Ở data layer và thanh toán: năm 2016 một proxy MaxScale tự fork gỡ trần số kết nối MySQL để scale tầng web ngang [[airbnb-2016-maxscale-proxy]]; báo cáo tài chính chuyển từ ETL SQL bằng trigger sang Spark theo event và kế toán kép [[airbnb-2017-financial-reporting]]; năm 2019 thư viện idempotency Orpheus chống trả tiền hai lần giữa các service, với luật không network call trong transaction và không đọc replica [[airbnb-2019-tranh-thanh-toan-kep]]."),
 ("etsy", [(2017, "3. Quy mô lớn", "memcached/Varnish: consistent hashing Ketama; cache smearing cho hot key làm bão hoà network card.", "etsy-2017-consistent-hashing-cache-smearing"),
           (2020, "3. Quy mô lớn", "Mùa lễ 2020: Slush, báo GCP cận trên, scale day 15+ đội ở 3x traffic; Cyber Monday 1,5 triệu QPS MySQL, deploy giờ cao điểm (bài 2/2021).", "etsy-2021-chuan-bi-mua-le-2020"),
           (2020, "4. Điều chỉnh", "Thanh toán lên Vitess (12/2020–5/2022): 23 bảng, 40 tỉ dòng, 40 shard; shard theo shop_id cho ledger, khoá sẵn có cho payments; giảm 60% tải.", "etsy-2023-payments-vitess-phan-1"),
           (2020, "4. Điều chỉnh", "Cutover bằng MoveTables: staging từ snapshot production, scatter query làm query x40, sửa bằng lookup vindex; không downtime.", "etsy-2023-payments-vitess-phan-2"),
           (2020, "4. Điều chỉnh", "Giảm rủi ro cutover: transaction_mode=single, giữ reverse VReplication, --no_scatter, test mọi query.", "etsy-2023-payments-vitess-phan-3")],
  " Các bài khác lấp những năm ở giữa: năm 2017 Etsy kể cách giữ cache hàng terabyte bằng consistent hashing và trải hot key bằng cache smearing [[etsy-2017-consistent-hashing-cache-smearing]]; mùa lễ 2020 họ chuẩn bị capacity bằng quota GCP xin sớm và một scale day nhiều đội [[etsy-2021-chuan-bi-mua-le-2020]]; từ cuối 2020 tới 5/2022 các database thanh toán được shard bằng Vitess, kể thành ba phần: mô hình dữ liệu [[etsy-2023-payments-vitess-phan-1]], cutover [[etsy-2023-payments-vitess-phan-2]] và các loại lỗi chỉ hiện sau cutover [[etsy-2023-payments-vitess-phan-3]]."),
 ("netflix", [(2012, "3. Quy mô lớn", "Lịch sử xem trên Cassandra: wide row + EVCache → LiveVH/CompressedVH + chunk; dữ liệu −6x, latency đọc −5x (bài 1/2018).", "netflix-2018-time-series-storage-phan-1"),
              (2016, "3. Quy mô lớn", "Preview và mở 130 nước: shard cluster theo loại dữ liệu rồi theo tuổi (Recent/Past/Historical), TTL, chỉ lưu thay đổi (bài 11/2018).", "netflix-2018-time-series-storage-phan-2"),
              (2018, "3. Quy mô lớn", "Load balancer edge Zuul: choice-of-2 + utilization server báo qua header, probation, warmup; lỗi giảm nhiều bậc.", "netflix-2018-edge-load-balancing"),
              (2018, "3. Quy mô lớn", "DBLog: CDC + dump theo chunk xen kẽ log bằng watermark, không khoá bảng; nền của Delta từ 2018 (bài 12/2019).", "netflix-2019-dblog-cdc"),
              (2019, "3. Quy mô lớn", "Studio Edge: GraphQL Federation, Domain Graph Service, schema registry, gateway query plan; 70 DGS (bài 11/2020).", "netflix-2020-graphql-federation")],
  " Ở data layer và edge sau khi lên cloud: kho lịch sử xem trên Cassandra đi từ wide row + cache tới tách dữ liệu sống/nén rồi shard theo loại và tuổi (2012–2018) [[netflix-2018-time-series-storage-phan-1]] [[netflix-2018-time-series-storage-phan-2]]; load balancer của Zuul chuyển sang choice-of-2 với utilization do server tự báo (2018) [[netflix-2018-edge-load-balancing]]; DBLog đưa CDC kèm dump không khoá bảng vào nền tảng sync Delta [[netflix-2019-dblog-cdc]]; và mảng Studio chuyển API gộp tập trung sang GraphQL Federation để đội domain tự sở hữu phần graph của mình [[netflix-2020-graphql-federation]]."),
 ("gitlab", [(2019, "3. Quy mô lớn", "Sidekiq: mỗi job một role, mọi thread chạy mọi job, phân loại urgency/resource trong code + queue selector; fleet 49 → 26 node (bài 6/2020).", "gitlab-2020-scale-sidekiq")],
  " Queue nền Sidekiq được sắp lại sau các incident giữa 2019: developer khai báo urgency và loại tài nguyên của job để định tuyến tự động, SLA chờ và SLA chạy chia cho hai đội khác nhau [[gitlab-2020-scale-sidekiq]]."),
 ("stripe", [(2026, "4. Điều chỉnh", "mesh-proxy (Go) thay Envoy: mỗi host một kết nối thay vì mỗi core, nối thẳng registry; CPU −50%, latency −50%.", "stripe-2026-data-plane-proxy")],
  " Năm 2026 Stripe thay Envoy sau gần 10 năm bằng proxy service mesh tự viết bằng Go, chủ yếu vì số kết nối tăng theo core của cả fleet và nâng cấp ngày càng rủi ro [[stripe-2026-data-plane-proxy]]."),
 ("doordash", [(2018, "2. Tăng trưởng", "statement_timeout PostgreSQL 30 giây → 2 giây; timeout con không vượt cha.", "doordash-2018-enforce-timeout"),
               (2020, "3. Quy mô lớn", "Iguazu: Kafka Rest Proxy + Flink (DataStream/SQL) + S3 Parquet → Snowpipe; hàng trăm tỉ event/ngày, onboard tự động (bài 8/2022).", "doordash-2022-iguazu-kafka-flink")],
  " Sớm hơn, năm 2018 DoorDash hạ timeout query PostgreSQL xuống 2 giây như một phương pháp reliability [[doordash-2018-enforce-timeout]]; từ khoảng 2020 họ thay các pipeline event riêng lẻ bằng nền tảng Iguazu trên Kafka và Flink [[doordash-2022-iguazu-kafka-flink]]."),
 ("twitter", [(2020, "3. Quy mô lớn", "Sparrow: pipeline log batch (vài giờ) → streaming trên GCP (Beam/Dataflow → BigQuery), còn phút/giây (bài 6/2022).", "twitter-2022-sparrow")],
  " Cùng đợt lên GCP, pipeline nạp log chuyển từ batch sang streaming, latency từ vài giờ xuống vài phút [[twitter-2022-sparrow]]."),
 ("pinterest", [(2015, "2. Tăng trưởng", "Bài quan điểm: sau khi chạy bảy kho dữ liệu, quay về MySQL; độ trưởng thành là tiêu chí chính.", "pinterest-2015-yeu-mysql")],
  " Cùng năm, một bài quan điểm của Marty Weiner giải thích lý do: Pinterest từng chạy cùng lúc bảy kho dữ liệu và, theo tác giả, chỉ MySQL chưa từng làm mất dữ liệu [[pinterest-2015-yeu-mysql]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
LABEL[("airbnb", 2012, "airbnb-2017-financial-reporting")] = "2012→2017"
LABEL[("netflix", 2012, "netflix-2018-time-series-storage-phan-1")] = "2012→2018"
LABEL[("netflix", 2016, "netflix-2018-time-series-storage-phan-2")] = "2016→2018"
LABEL[("netflix", 2019, "netflix-2020-graphql-federation")] = "2019→2020"
LABEL[("etsy", 2020, "etsy-2023-payments-vitess-phan-1")] = "2020→2022"
LABEL[("etsy", 2020, "etsy-2023-payments-vitess-phan-2")] = "2020→2022"
LABEL[("etsy", 2020, "etsy-2023-payments-vitess-phan-3")] = "2020→2022"
LABEL[("gitlab", 2019, "gitlab-2020-scale-sidekiq")] = "2019→2020"
LABEL[("doordash", 2020, "doordash-2022-iguazu-kafka-flink")] = "2020→2022"
LABEL[("twitter", 2020, "twitter-2022-sparrow")] = "2020→2022"

# Đợt 55 (2026-10-22): 16 bài LinkedIn ngoài sheet để dựng lại LinkedIn (profile, đồ thị, feed); không có công ty mới
for k, add, story in [
 ("linkedin", [(2009, "2. Tăng trưởng", "Voldemort (KV kiểu Dynamo, open source 2/2009) cho tính năng nhiều ghi như Who's Viewed My Profile và dữ liệu tính offline; hơn 400 ms → dưới 10 ms.", "linkedin-2009-voldemort-phan-1"),
               (2005, "2. Tăng trưởng", "Databus (2005; bản production từ 2011, open source 2/2013): CDC theo thứ tự commit, relay + bootstrap snapshot cho infinite lookback; nuôi search index và read replica profile.", "linkedin-2013-databus"),
               (2013, "3. Quy mô lớn", "Rest.li open source (2/2013): REST+JSON, IDL, batch, R2 trên Netty, D2 discovery + client-side load balancing qua ZooKeeper; chuyển toàn bộ service sang.", "linkedin-2013-restli"),
               (2014, "3. Quy mô lớn", "Rest.li 2.0 không tương thích ngược: handshake phiên bản qua cấu hình D2, beta kín ramp bằng A/B, khoảng 100 service trong Q4/2014 (bài 3/2015).", "linkedin-2015-restli-2x-nang-cap-giao-thuc"),
               (2014, "3. Quy mô lớn", "Bài viết của member toả ra feed (Feed-Mixer đọc Activities Index trên Espresso), thông báo cho kết nối mạnh qua Rest.li, email Pulse bằng Hadoop.", "linkedin-2014-network-distribution"),
               (2012, "3. Quy mô lớn", "Pinot (bắt đầu khoảng 2012): OLAP dạng cột trên Helix, ingest Kafka + Hadoop; Who's Viewed Your Profile vài chục ms, 18 sản phẩm cho member (bài 9/2014).", "linkedin-2014-pinot"),
               (2015, "3. Quy mô lớn", "Feed ba tầng: các first pass ranker trả top-k, second pass ranker (logistic regression) trong feed mixer, re-ranker đa dạng hoá.", "linkedin-2015-feed-relevance-phan-1"),
               (2014, "3. Quy mô lớn", "FollowFeed thay Sensei (2014→2016): timeline theo entity trên RocksDB, fan-out-on-read (on-write lớn gấp 62 lần), 720 partition, relevance chạy trên index node, ingest qua Kafka; p99 nhanh 5 lần, capex −50%.", "linkedin-2016-followfeed"),
               (2017, "3. Quy mô lớn", "Activity Graph: feature lưu chuẩn hoá trong EntityFeatureStore (Bloom filter + Caffeine + RocksDB, cache không cold start); PathsToRoots để decorate URN song song.", "linkedin-2017-activity-graph-phan-2"),
               (2018, "3. Quy mô lớn", "Load test 2/2018 làm FollowFeed sụp: queue Jetty 5.000 → 500, retry budget toàn cục → theo host, timeout thư viện khớp timeout ứng dụng.", "linkedin-2018-feed-chiu-tai-dinh"),
               (2019, "3. Quy mô lớn", "Đo feature coverage của FollowFeed: response lấy mẫu 0,1% từ broker dark canary, Spark so với 30 ngày ingest, alert qua ThirdEye.", "linkedin-2019-followfeed-features-auditing"),
               (2019, "3. Quy mô lớn", "Chọn ứng viên feed: engine Quasar, model deploy như data pack (3 ngày → 30 phút), tracking feature join bằng Samza, một cây XGBoost, đo bằng recall.", "linkedin-2019-feed-cong-dong"),
               (2016, "3. Quy mô lớn", "LIquid (khoảng 2016→2020): graph DB quan hệ, cạnh là bộ ba chuỗi, graph log một writer + index wait-free; network cấp 2 tính lúc đọc vì materialize write amplification khoảng 250 lần.", "linkedin-2020-liquid-phan-1"),
               (2020, "3. Quy mô lớn", "LIquid: index băm (2–3 L3 miss mỗi cạnh), Datalog, query planner động theo kích thước tập, compound edge cho quan hệ n-ngôi.", "linkedin-2020-liquid-phan-2"),
               (2023, "3. Quy mô lớn", "PYMK chuyển từ GAIA sang LIquid: 120 → 18.000 QPS, hơn 1 s → dưới 50 ms; Economic Graph 270 tỷ cạnh, 2 triệu query/giây.", "linkedin-2023-liquid-ket-noi"),
               (2014, "4. Điều chỉnh", "Profile: Oracle → Espresso (2014), rồi Couchbase làm cache layer không fallback (bài 2023): SCN last-writer-wins, tombstone, bootstrap định kỳ; storage node −90%, đỉnh 4,8 triệu profile/giây.", "linkedin-2023-profile-datastore")],
  "\n\nĐợt 55 lấp phần sản phẩm lõi. Về lưu trữ sớm: Voldemort (2009) cho tính năng nhiều ghi [[linkedin-2009-voldemort-phan-1]], Databus làm CDC nuôi search index và replica [[linkedin-2013-databus]], Pinot cho phân tích hướng member như Who's Viewed Your Profile [[linkedin-2014-pinot]]. Giao thức giữa service là Rest.li với D2 (2013) [[linkedin-2013-restli]], nâng cấp không tương thích bằng handshake qua D2 [[linkedin-2015-restli-2x-nang-cap-giao-thuc]]. Profile đi từ Oracle sang Espresso năm 2014 rồi thêm Couchbase làm cache layer không fallback khi Espresso chạm trần [[linkedin-2023-profile-datastore]]. Feed là bài toán fan-out: năm 2014 Feed-Mixer đọc Activities Index [[linkedin-2014-network-distribution]], kiến trúc first/second pass ranker [[linkedin-2015-feed-relevance-phan-1]], rồi FollowFeed thay Sensei, chọn fan-out-on-read và chạy relevance ngay trên index node [[linkedin-2016-followfeed]], kèm kho feature chuẩn hoá [[linkedin-2017-activity-graph-phan-2]], một lần sụp ở load test vì queue và retry [[linkedin-2018-feed-chiu-tai-dinh]], đo coverage feature [[linkedin-2019-followfeed-features-auditing]] và tách model khỏi deploy [[linkedin-2019-feed-cong-dong]]. Đồ thị kết nối đi từ graph service chỉ lưu `(source, dest, score)` tới LIquid, graph DB quan hệ dùng Datalog [[linkedin-2020-liquid-phan-1]] [[linkedin-2020-liquid-phan-2]], đủ nhanh để PYMK chuyển từ tính offline sang online [[linkedin-2023-liquid-ket-noi]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
LABEL[("linkedin", 2005, "linkedin-2013-databus")] = "2005→2013"
LABEL[("linkedin", 2014, "linkedin-2015-restli-2x-nang-cap-giao-thuc")] = "2014→2015"
LABEL[("linkedin", 2012, "linkedin-2014-pinot")] = "2012→2014"
LABEL[("linkedin", 2014, "linkedin-2016-followfeed")] = "2014→2016"
LABEL[("linkedin", 2016, "linkedin-2020-liquid-phan-1")] = "2016→2020"
LABEL[("linkedin", 2014, "linkedin-2023-profile-datastore")] = "2014→2023"

# Đợt 56 (2026-10-26): luồng mới "công ty chưa có trang trong wiki" từ sheet 'Tất cả bài'; 17 bài Vercel / Next.js; 1 công ty mới: vercel (slug khớp /blogs/vercel của site)
C.update({
"vercel": ("Vercel", """Công ty làm framework Next.js (open source) và nền tảng chạy nó; nhận định về sản phẩm của chính họ trong các nguồn đều là "theo Vercel". Câu chuyện chia hai nửa. Về framework: Next.js bắt đầu bằng router theo file và render ở client; năm 2019 bản build phải sửa webpack để khỏi hết bộ nhớ khi có hàng trăm trang [[vercel-2019-webpack-memory]], và năm 2020 họ khuyên chuyển dần từng route qua proxy thay vì viết lại [[vercel-2020-incremental-adoption]]. Từ 2022 Vercel đề xuất (RFC) App Router đổi mô hình sang layout lồng nhau, Server Components và routing hướng server [[vercel-2022-layouts-rfc]], kéo theo hướng dẫn bảo mật cho ranh giới server/client [[vercel-2023-bao-mat-server-components-actions]] và lỗ hổng RCE ở giao thức RSC cuối 2025 [[vercel-2025-cve-2025-66478]]. Cache ngầm của `fetch()` bị thay bằng `use cache` với khoá suy từ phụ thuộc [[vercel-2024-hanh-trinh-caching]] [[vercel-2025-composable-caching]]; điều hướng tức thì với shell dùng chung theo route [[vercel-2026-next-16-3-instant-navigations]], được áp dụng cho v0 bằng vòng lặp agent [[vercel-2026-v0-navigations-instant]]. Bundler đổi từ webpack sang Turbopack: một compiler đa môi trường và tính toán gia tăng [[vercel-2024-turbopack-dev-stable]] [[vercel-2026-turbopack-incremental]], rồi tối ưu chunking theo đánh đổi request và byte [[vercel-2026-turbopack-chunking]]; Adapter API mở build output cho nền tảng khác [[vercel-2026-nextjs-across-platforms]]. Về nền tảng (2026): một lớp compute chung cho build, function và sandbox [[vercel-2026-fluid-compute-moi-hinh-dang]], firewall ngoài microVM [[vercel-2026-sandbox-network-boundary]], migrate trạng thái warm pool của build từ Redis sang DynamoDB [[vercel-2026-migrate-database-moi-build]], và một software factory cho repo AI SDK [[vercel-2026-software-factory-ai-sdk]].""", [
 (2019, "2. Tăng trưởng", "Next.js 8: build hàng trăm trang vượt heap 1,4 GB; semaphore 15 file đồng thời và bỏ CachedSource giữ RAM; sửa ở thượng nguồn webpack (lần cấp phát 548 MB → 182 KB).", "vercel-2019-webpack-memory"),
 (2020, "2. Tăng trưởng", "Hướng dẫn chuyển dần sang Next.js: subpath bằng basePath, rewrites về app cũ, micro-frontend monorepo + subdomain (bài 11/2020).", "vercel-2020-incremental-adoption"),
 (2022, "4. Điều chỉnh", "Đề xuất (RFC) App Router, chưa phát hành: thư mục app/ cạnh pages/, layout lồng nhau, Server Components mặc định, routing hướng server + cache theo segment, trạng thái loading qua Suspense.", "vercel-2022-layouts-rfc"),
 (2023, "3. Quy mô lớn", "Hướng dẫn bảo mật cho Server Components/Actions: gom truy cập dữ liệu vào Data Access Layer trả DTO, Server Action là endpoint công khai, taint/server-only chỉ là lưới an toàn.", "vercel-2023-bao-mat-server-components-actions"),
 (2024, "4. Điều chỉnh", "Turbopack cho next dev stable: một compiler đa môi trường, song song bằng Rust, Fast Refresh theo kích thước thay đổi, trace chẩn đoán; chưa có cache đĩa và production build.", "vercel-2024-turbopack-dev-stable"),
 (2024, "4. Điều chỉnh", "Cache: bỏ mặc định cache fetch, ép chọn động (Suspense) hay tĩnh (use cache) bằng lỗi lúc build; cacheTag/cacheLife (bài 10/2024, thử nghiệm).", "vercel-2024-hanh-trinh-caching"),
 (2025, "4. Điều chỉnh", "use cache là directive để compiler suy khoá từ tham số và closure; tham chiếu cho đầu vào không serialize (mẫu donut) (bài 1/2025).", "vercel-2025-composable-caching"),
 (2025, "3. Quy mô lớn", "CVE-2025-66478: RCE CVSS 10.0 ở giao thức RSC (gốc ở React) trên App Router 15.x/16.x; vá theo nhánh, không có workaround, xoay secret.", "vercel-2025-cve-2025-66478"),
 (2026, "3. Quy mô lớn", "Turbopack tính toán gia tăng: value cells, đồ thị bẩn lan truyền theo yêu cầu, aggregation graph, cache đĩa cho next dev (16.1).", "vercel-2026-turbopack-incremental"),
 (2026, "3. Quy mô lớn", "Chunking: chunk group, ước lượng lợi hại khi gộp, giả định 2/3 phiên một trang; 16.3 thêm chunk chưa gộp cho runtime chọn, cấu hình theo số liệu thật, runtime dùng chung.", "vercel-2026-turbopack-chunking"),
 (2026, "3. Quy mô lớn", "Adapter API ổn định (16.2): mô tả build có kiểu và phiên bản, bộ test dùng chung, adapter verified, working group với OpenNext và nhà cung cấp (bài 3/2026).", "vercel-2026-nextjs-across-platforms"),
 (2026, "4. Điều chỉnh", "16.3 Instant Navigations: Stream/Cache/Block, một shell prefetch cho mỗi route, Instant Insights, instant() test helper (bài 6/2026).", "vercel-2026-next-16-3-instant-navigations"),
 (2026, "4. Điều chỉnh", "v0: agent chạy vòng lặp test fail → sửa → pass với Skill, 16 test hồi quy giữ điều hướng tức thì (bài 8/2026).", "vercel-2026-v0-navigations-instant"),
 (2026, "4. Điều chỉnh", "Trạng thái warm pool của build chuyển từ Redis sang DynamoDB (tháng 2–4): schema theo access pattern, dual write → shadow read, supply loop thành N+1 bị Redis che, sửa bằng gọi đồng thời (bài 8/2026).", "vercel-2026-migrate-database-moi-build"),
 (2026, "3. Quy mô lớn", "Fluid: một lớp compute cho build, function, sandbox; Hive, Fluid images (VHS), Drives; quy mô theo Vercel hơn 15 triệu build/ngày (bài 9/2026).", "vercel-2026-fluid-compute-moi-hinh-dang"),
 (2026, "3. Quy mô lớn", "Sandbox: firewall ngoài microVM (SNI, DNS), credential tiêm ở biên network bằng CA riêng, request forwarding qua proxy của khách (bài 8/2026).", "vercel-2026-sandbox-network-boundary"),
 (2026, "4. Điều chỉnh", "Software factory cho AI SDK: mỗi agent một việc, sandbox + chặn network, người merge mọi thay đổi; 25–35% PR merge do factory viết sau bốn tuần (bài 8/2026).", "vercel-2026-software-factory-ai-sdk"),
]),
})
# Đợt 57 (2026-10-26): luồng "công ty chưa có trang"; 13 bài Replicate (46 dòng trong sheet, phần lớn là tutorial); 1 công ty mới: replicate (slug khớp /blogs/replicate của site)
C.update({
"replicate": ("Replicate", """Nền tảng chạy model ML bằng API, và là tác giả của Cog (công cụ đóng gói model vào container); mọi số đo và nhận định về sản phẩm trong các nguồn là "theo Replicate", họ tự đo. Blog của họ phần lớn là hướng dẫn, nên wiki chỉ giữ 13 bài có nội dung hệ thống. Năm 2023 họ nêu lý do lập công ty: model ML khó chạy và khó triển khai, cần một "hộp chuẩn" (Cog) và nơi đặt model có API sinh sẵn [[replicate-2023-ml-needs-better-tools]]; ý đó thể hiện ở LoRA, nơi mọi người chạy chung một model luôn bật và chỉ khác file nhỏ đầu vào nên không cold boot [[replicate-2023-lora-nhanh-hon-dreambooth]], ở việc phát token qua server-sent events [[replicate-2023-streaming-llm-sse]], ở AutoCog dùng GPT-4 sinh cấu hình Cog [[replicate-2023-autocog]], ở grammar để ép đầu ra LLM khớp JSON Schema [[replicate-2023-llama-2-grammars]] và ở phép so chi phí embedding theo giây phần cứng [[replicate-2023-embedding-ma-nguon-re-hon]]. Năm 2024 trọng tâm chuyển sang tốc độ và độ an toàn: lỗ hổng network namespace dùng chung giữa model và director do Wiz báo, sửa bằng bỏ quyền network thô và mã hoá TLS nội bộ [[replicate-2024-shared-network-lo-hong]]; FLUX nhanh nhờ fp8, torch.compile và synchronous API, kèm cờ tắt tối ưu [[replicate-2024-flux-nhanh-va-mo-nguon]], rồi bản fine-tune nhanh bằng gộp LoRA vào model nền và định tuyến theo bản đã nạp [[replicate-2024-flux-fine-tune-nhanh]]; GPU A40 bị bỏ để chuyển sang L40S với phép tính chi phí trên mỗi công việc [[replicate-2024-doi-gpu-a40-sang-l40s]]. Năm 2025: cache artifact torch.compile cắt cold boot 2–3 lần [[replicate-2025-torch-compile-caching]], TaylorSeer bỏ bớt bước khử nhiễu bằng cache đạo hàm [[replicate-2025-flux-kontext-taylorseer]], và server MCP remote chạy trên Cloudflare Workers, lọc phản hồi bằng jq để khỏi đầy context window [[replicate-2025-remote-mcp-server]].""", [
 (2023, "1. Khởi đầu", "Bài luận lý do lập công ty: ML khó chạy và khó triển khai; Cog là hộp chuẩn, Replicate là nơi đặt model với API sinh sẵn (bài 2/2023).", "replicate-2023-ml-needs-better-tools"),
 (2023, "1. Khởi đầu", "LoRA cho Stable Diffusion: train vài phút, file nhỏ, mọi người chạy chung một model luôn bật nên không cold boot (bài 2/2023).", "replicate-2023-lora-nhanh-hon-dreambooth"),
 (2023, "1. Khởi đầu", "AutoCog: GPT-4 sinh cog.yaml và predict.py, vòng chạy-sửa tối đa năm lần, xếp hạng file vì giới hạn ngữ cảnh (bài 4/2023).", "replicate-2023-autocog"),
 (2023, "2. Tăng trưởng", "Server-sent events cho model ngôn ngữ: stream URL riêng, sự kiện output/error/done, Cog yield token (bài 8/2023).", "replicate-2023-streaming-llm-sse"),
 (2023, "2. Tăng trưởng", "Grammar của llama.cpp ép đầu ra Llama 2 khớp JSON Schema; thử trích thông tin chuyến bay từ email (bài 10/2023).", "replicate-2023-llama-2-grammars"),
 (2023, "2. Tăng trưởng", "Embedding BGE chạy trên Replicate: 5,12 triệu token trong khoảng 152 giây, khoảng 0,11 đô, theo Replicate rẻ hơn hơn 4 lần so với OpenAI Ada v2 (bài 11/2023).", "replicate-2023-embedding-ma-nguon-re-hon"),
 (2024, "3. Quy mô lớn", "Wiz báo model và director dùng chung network namespace; bỏ NET_ADMIN/NET_RAW ngày 2/2, TLS nội bộ từ 20/2; không thấy dấu hiệu khai thác (bài 5/2024).", "replicate-2024-shared-network-lo-hong"),
 (2024, "3. Quy mô lớn", "FLUX nhanh: fp8 + torch.compile + cuDNN attention + synchronous API; schnell 0,29 giây, dev 3,03 giây; go_fast tắt được, mã mở (bài 10/2024).", "replicate-2024-flux-nhanh-va-mo-nguon"),
 (2024, "4. Điều chỉnh", "A40 bị bỏ, chuyển sang L40S nhanh hơn khoảng 40%; giá theo công việc, đổi lịch hai đợt và giảm instance tối thiểu (bài 11/2024).", "replicate-2024-doi-gpu-a40-sang-l40s"),
 (2024, "3. Quy mô lớn", "Fine-tune FLUX nhanh bằng model gốc: lượng tử hoá LoRA fp8 rồi gộp vào nền, định tuyến tới instance đã nạp (bài 11/2024).", "replicate-2024-flux-fine-tune-nhanh"),
 (2025, "4. Điều chỉnh", "Cache artifact torch.compile theo version model, lưu gần node GPU; theo Replicate cold boot nhanh hơn 2–3 lần (thông báo ngắn, bài 9/2025).", "replicate-2025-torch-compile-caching"),
 (2025, "4. Điều chỉnh", "TaylorSeer: cache đạo hàm đặc trưng, ước lượng bước bỏ qua, giảm khoảng 30 bước xuống 10–15 lần gọi model (bài 7/2025).", "replicate-2025-flux-kontext-taylorseer"),
 (2025, "3. Quy mô lớn", "MCP remote trên Cloudflare Workers: token lưu trong KV sau OAuth, lọc phản hồi API bằng jq do model tự sinh (bài 8/2025).", "replicate-2025-remote-mcp-server"),
]),
})
# Đợt 58 (2026-10-28): luồng "công ty chưa có trang", vòng hai của Vercel (danh sách "chưa tải" trong HANDOFF): 18 bài, phần lớn là release note Next.js 2020–2026 giữ một quyết định kiến trúc mỗi bài; không có công ty mới
for k, add, story in [
 ("vercel", [(2020, "2. Tăng trưởng", "Next.js 9.5 (release note): ISR ổn định kiểu stale-while-revalidate; bundle băm theo nội dung thay build ID chung, cache immutable qua các lần deploy.", "vercel-2020-next-9-5-isr"),
             (2021, "3. Quy mô lớn", "Next.js 12 (release note): compiler Rust SWC thay Babel (theo Vercel nhanh hơn 17 lần), cấu hình Babel cũ tự rơi về đường cũ; Middleware; output file tracing @vercel/nft.", "vercel-2021-next-12-compiler-rust"),
             (2022, "2. Tăng trưởng", "Next.js 12.2 (release note): ISR theo yêu cầu ổn định (theo Vercel lan toàn cầu khoảng 300 ms); Edge Runtime thử nghiệm cho API Route và SSR, Node vẫn mặc định.", "vercel-2022-next-12-2-isr-theo-yeu-cau"),
             (2022, "4. Điều chỉnh", "Next.js 13 (release note): app/ beta theo RFC layouts, Server Components, streaming, fetch cache theo component; Turbopack alpha (số tự đo).", "vercel-2022-next-13-app-router-beta"),
             (2023, "4. Điều chỉnh", "Next.js 13.4 (release note): App Router stable, pages/ và app/ chạy song song theo route, Pages Router hứa hỗ trợ nhiều bản major; Server Actions alpha.", "vercel-2023-next-13-4-app-router-stable"),
             (2023, "4. Điều chỉnh", "Cập nhật 6/2023: đội Next.js chưa hài lòng với App Router, ưu tiên sửa lỗi, hiệu năng dev (Turbopack + vá webpack) và cold start trước tính năng mới.", "vercel-2023-app-router-uu-tien-thang-6"),
             (2023, "4. Điều chỉnh", "Next.js 14 (release note): Server Actions stable (một round-trip), Partial Prerendering preview theo ranh giới Suspense; Turbopack đo bằng 5.000 test tích hợp.", "vercel-2023-next-14-server-actions-ppr"),
             (2024, "4. Điều chỉnh", "Next.js 15 (release note): fetch, GET Route Handler, router cache thành không cache mặc định; API theo request thành async kèm codemod; ID Server Action không đoán được.", "vercel-2024-next-15-doi-mac-dinh-cache"),
             (2025, "4. Điều chỉnh", "Next.js 16 (release note): Cache Components opt-in, revalidateTag/updateTag/refresh tách theo mức nhất quán, proxy.ts trên Node thay middleware, Turbopack mặc định.", "vercel-2025-next-16-cache-components"),
             (2025, "3. Quy mô lớn", "Next.js 16.1 (release note): cache đĩa Turbopack cho next dev stable sau khoảng một năm dùng nội bộ; externalize phụ thuộc bắc cầu.", "vercel-2025-next-16-1-cache-dia-turbopack"),
             (2025, "3. Quy mô lớn", "Advisory 11/12/2025: soi bản vá React2Shell lộ thêm DoS và lộ mã Server Function ở giao thức RSC; không có workaround.", "vercel-2025-security-update-rsc-dos"),
             (2026, "4. Điều chỉnh", "Next.js cho agent (bài 2/2026): bỏ agent riêng trong trình duyệt, đưa ngữ cảnh vào terminal, MCP và AGENTS.md.", "vercel-2026-nextjs-cho-agent"),
             (2026, "3. Quy mô lớn", "Turbopack 16.2 (release note): Server Fast Refresh theo đồ thị module, Subresource Integrity (bài 3/2026).", "vercel-2026-turbopack-server-fast-refresh"),
             (2026, "4. Điều chỉnh", "16.2 cho agent (release note): tài liệu đóng gói trong package + AGENTS.md (theo eval của Vercel 100% so với 79% của skill), file khoá dev server, next-browser (bài 3/2026).", "vercel-2026-next-16-2-agents-md"),
             (2026, "4. Điều chỉnh", "16.3 cho agent (release note): next dev tự ghi AGENTS.md, bỏ Skill kiến thức và knowledge base của MCP, thêm công cụ compile, trang lỗi viết cho agent (bài 6/2026).", "vercel-2026-next-16-3-docs-cho-agent"),
             (2026, "3. Quy mô lớn", "Turbopack 16.3 (release note): đẩy cache khỏi RAM khi đã có trên đĩa, cache đĩa cho next build (CI phải giữ .next/cache), React Compiler bản Rust (bài 6/2026).", "vercel-2026-turbopack-giam-bo-nho"),
             (2026, "3. Quy mô lớn", "Vercel Connect GA (thông báo sản phẩm): token xin lúc chạy qua OIDC của deployment, ngắn hạn, hẹp theo bước; webhook không cần signing secret trong app (bài 8/2026).", "vercel-2026-connect-token-ngan-han"),
             (2026, "4. Điều chỉnh", "Backlog issue Next.js: agent nghiên cứu chỉ đọc trong sandbox thay bot đóng theo thời gian; theo Vercel đóng 1.462 issue trong khoảng 3 tuần (kể cả vài issue đóng ngoài luồng review của agent), có đường mở lại (bài 9/2026).", "vercel-2026-dong-1500-issue-bang-agent")],
  "\n\nĐợt 58 lấp các bản phát hành nối các mốc trên (đều là release note hoặc thông báo của chính Vercel). Cache đi từ ISR kiểu stale-while-revalidate và bundle băm theo nội dung [[vercel-2020-next-9-5-isr]], ISR theo yêu cầu [[vercel-2022-next-12-2-isr-theo-yeu-cau]], `fetch` cache mặc định của App Router beta [[vercel-2022-next-13-app-router-beta]], tới việc đảo mặc định ở bản 15 [[vercel-2024-next-15-doi-mac-dinh-cache]] và Cache Components opt-in ở bản 16 [[vercel-2025-next-16-cache-components]]. App Router ổn định ở 13.4 với hai router chạy song song theo route [[vercel-2023-next-13-4-app-router-stable]], rồi được thừa nhận còn nhiều lỗi [[vercel-2023-app-router-uu-tien-thang-6]]; Server Actions và Partial Prerendering đến ở bản 14 [[vercel-2023-next-14-server-actions-ppr]]. Công cụ build chuyển sang Rust từ bản 12 [[vercel-2021-next-12-compiler-rust]], cache đĩa của Turbopack cho dev [[vercel-2025-next-16-1-cache-dia-turbopack]], Server Fast Refresh [[vercel-2026-turbopack-server-fast-refresh]] và cache đĩa cho build cùng việc đẩy cache khỏi RAM [[vercel-2026-turbopack-giam-bo-nho]]. Advisory thứ hai sau CVE RSC [[vercel-2025-security-update-rsc-dos]]. Từ 2026 framework thêm lớp cho agent: bỏ agent riêng, đưa ngữ cảnh vào terminal, MCP và AGENTS.md [[vercel-2026-nextjs-cho-agent]] [[vercel-2026-next-16-2-agents-md]] [[vercel-2026-next-16-3-docs-cho-agent]], dọn backlog issue bằng agent nghiên cứu chỉ đọc [[vercel-2026-dong-1500-issue-bang-agent]]; nền tảng thay token sống lâu bằng token xin lúc chạy qua OIDC [[vercel-2026-connect-token-ngan-han]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
# Đợt 59 (2026-10-29): luồng timeline theo công ty, Meta đợt 1: 16 bài quyết định kỹ thuật và incident từ engineering.fb.com; không có công ty mới
for k, add, story in [
 ("meta", [
 (2009, "2. Tăng trưởng", "Haystack: gộp hàng trăm nghìn ảnh vào một file append-only, index trong RAM, mỗi lần đọc một I/O thay vì nhiều I/O metadata của NFS.", "meta-2009-haystack-luu-tru-anh"),
 (2010, "3. Quy mô lớn", "Outage khoảng 2,5 giờ: hệ tự kiểm config coi giá trị là invalid, mọi client cùng hỏi lại database và xoá cache nên tải không dừng; phải cắt traffic mới thoát feedback loop.", "meta-2010-outage-config-error"),
 (2013, "3. Quy mô lớn", "TAO: service đồ thị xã hội với cache write-through hai tầng và MySQL chia hàng trăm nghìn shard; API nhỏ, eventual consistency mặc định.", "meta-2013-tao"),
 (2013, "3. Quy mô lớn", "Wormhole: pub/sub đọc binlog database, một stream mỗi shard, at-least-once, rewind; phát invalidation cho cache. Hơn 1 nghìn tỉ message/ngày.", "meta-2013-wormhole-pubsub"),
 (2013, "3. Quy mô lớn", "Presto: SQL tương tác trên warehouse hơn 300 PB, pipeline stage trong bộ nhớ thay MapReduce; theo Facebook hơn Hive khoảng 10 lần.", "meta-2013-presto"),
 (2014, "3. Quy mô lớn", "Data center fabric: bỏ cluster, dùng pod 48 rack và bốn spine plane độc lập, cấu hình ở mức toàn network, tự phát hiện thiết bị, auto-remediation.", "meta-2014-data-center-fabric"),
 (2012, "3. Quy mô lớn", "Link imbalance kéo dài hơn hai năm: connection pool MRU của TAO biến một link nghẽn thành trạng thái metastable; sửa bằng LRU và giới hạn tuổi connection (bài 11/2014).", "meta-2014-link-imbalance-metastable"),
 (2017, "4. Điều chỉnh", "InnoDB sang MyRocks cho UDB: replicate hai chiều, migrate từng replica set, lùi được; storage giảm một nửa.", "meta-2017-innodb-sang-myrocks"),
 (2018, "4. Điều chỉnh", "Messenger từ HBase sang MyRocks trên flash cho hơn 1 tỉ tài khoản: state machine từng tài khoản, validate, revert; storage −90%, read latency thấp hơn 50 lần (theo Facebook).", "meta-2018-messenger-storage"),
 (2019, "3. Quy mô lớn", "Delos: VirtualLog nối các log qua thao tác seal, hot-swap ordering ZooKeeper sang log native không downtime, latency giảm 10 lần cho Resource Broker.", "meta-2019-delos"),
 (2019, "3. Quy mô lớn", "Twine: một control plane mỗi vùng, Resource Broker, TaskControl cho service stateful, elastic compute mượn/thu hồi server; hướng tới một fleet toàn cầu.", "meta-2019-twine"),
 (2020, "3. Quy mô lớn", "Shard Manager: nền tảng sharding dùng chung, interface add_shard/drop_shard, hàng chục triệu shard, bộ giải ràng buộc cho rebalance, phối hợp với bảo trì.", "meta-2020-shard-manager"),
 (2021, "3. Quy mô lớn", "ZippyDB: key-value strong consistency trên RocksDB, Data Shuttle (Multi-Paxos), μshard để reshard trong suốt, tier wildcard đa tenant.", "meta-2021-zippydb"),
 (2021, "4. Điều chỉnh", "MySQL 5.6 sang 8.0: phân loại hơn 2.300 patch, chuẩn hoá row-based replication, migrate từng replica set theo năm bước có thể lùi, mất vài năm.", "meta-2021-mysql-8"),
 (2021, "3. Quy mô lớn", "Outage toàn cầu 4/10: lệnh bảo trì làm mất backbone, DNS server tự rút BGP, công cụ nội bộ chết theo; phải cử người tới data center, bật lại từ từ vì tải điện.", "meta-2021-outage-4-thang-10"),
 (2023, "4. Điều chỉnh", "MySQL Raft (FlexiRaft): leadership trong mysqld, binlog là replicated log; failover khoảng 2 giây thay vì 20–40 giây.", "meta-2023-mysql-raft"),],
 " Đợt 59 (đợt đầu của luồng timeline theo công ty, chỉ bài quyết định kỹ thuật và incident) dựng thêm nền móng. Lưu trữ đi từ Haystack cho ảnh [[meta-2009-haystack-luu-tru-anh]] tới TAO cho đồ thị [[meta-2013-tao]], Wormhole để phát thay đổi và invalidation [[meta-2013-wormhole-pubsub]], Presto cho phân tích [[meta-2013-presto]]. Database chuyển từ InnoDB sang MyRocks [[meta-2017-innodb-sang-myrocks]] [[meta-2018-messenger-storage]], lên MySQL 8 [[meta-2021-mysql-8]] và đổi replication sang Raft [[meta-2023-mysql-raft]]; ở giữa là Delos [[meta-2019-delos]] và ZippyDB [[meta-2021-zippydb]]. Lớp nền tảng gồm Twine [[meta-2019-twine]] và Shard Manager [[meta-2020-shard-manager]]; network có data center fabric [[meta-2014-data-center-fabric]]. Ba incident cho bài học liên quan nhau: config tự sửa gây thundering herd [[meta-2010-outage-config-error]], link nghẽn thành metastable do chính sách connection pool [[meta-2014-link-imbalance-metastable]] và outage backbone cùng DNS [[meta-2021-outage-4-thang-10]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
# Đợt 60 (2026-11-01): luồng timeline theo công ty, Meta đợt 2: 16 bài quyết định kỹ thuật và incident từ engineering.fb.com; không có công ty mới
for k, add, story in [
 ("meta", [
 (2008, "2. Tăng trưởng", "memcached hơn 800 server, 28 TB RAM: buffer chung theo thread, get qua UDP, sửa lock và interrupt trong kernel; từ 50 nghìn lên 200 nghìn request UDP/giây (theo Facebook).", "meta-2008-scaling-memcached"),
 (2009, "2. Tăng trưởng", "Chat cho 175 triệu user: channel server Erlang, presence nén zlib; incident chập chờn vì load balancer chạm trần connection và client reconnect khuếch đại tải.", "meta-2009-chat-stability"),
 (2011, "3. Quy mô lớn", "Messages back end: cell gồm application server + ZooKeeper + HBase, consistent hash ring trong cell, cache write-through vì một server là chủ duy nhất của mỗi user.", "meta-2011-messages-back-end"),
 (2011, "3. Quy mô lớn", "Đo lỗi user nhìn thấy ở server và browser (mẫu 1%, Scribe, Hive), pipeline gần realtime và phát hiện bất thường; lỗi user thấy giảm 5 lần (theo Facebook).", "meta-2011-reliable-while-moving-fast"),
 (2013, "3. Quy mô lớn", "RocksDB: embedded key-value store LSM cho flash, fork từ LevelDB, ít lock, compaction multi-threaded, các phần cắm thay được.", "meta-2013-rocksdb"),
 (2014, "3. Quy mô lớn", "Warehouse Hive 300 PB đổi RCFile sang ORCFile tự sửa: dictionary encoding thích ứng, giải nén lười; nén từ 5 lên 8 lần, lấy lại hàng chục PB.", "meta-2014-data-warehouse-300-pb"),
 (2014, "3. Quy mô lớn", "HydraBase: mỗi region HBase do một quorum Raft phục vụ, witness chỉ giữ WAL, failover theo region qua nhiều data center (đang thử lúc viết).", "meta-2014-hydrabase"),
 (2014, "3. Quy mô lớn", "mcrouter: proxy protocol memcached cho mọi traffic cache, gần 5 tỉ request/giây; pool replicated, shadow traffic, warm-up, delete stream tin cậy.", "meta-2014-mcrouter"),
 (2015, "3. Quy mô lớn", "Cold storage cho ảnh cũ: tòa nhà ít điện, mỗi khay một ổ chạy, erasure coding 1,4 lần, quét chống bit rot, rebalancer khi thêm capacity.", "meta-2015-cold-storage"),
 (2016, "3. Quy mô lớn", "NetNORAD: server ping UDP lẫn nhau đo loss/RTT theo cluster và khoảng cách, alert trong 20–30 giây, bắt gray failure mà SNMP không thấy.", "meta-2016-netnorad"),
 (2016, "3. Quy mô lớn", "FBLearner Flow: nền tảng ML với workflow Python, DAG dựng bằng futures, UI sinh từ hệ kiểu; hơn một triệu model đã train (theo Facebook).", "meta-2016-fblearner-flow"),
 (2016, "3. Quy mô lớn", "MyRocks: RocksDB làm storage engine của MySQL, UDB dùng ít hơn một nửa dung lượng so với InnoDB nén; chạy song song làm secondary và so kết quả.", "meta-2016-myrocks"),
 (2017, "3. Quy mô lớn", "LogDevice: store cho log, tách sequencer khỏi nơi lưu bản sao, LSN theo epoch, rebuild nhiều-nhiều, LogsDB trên RocksDB.", "meta-2017-logdevice"),
 (2018, "3. Quy mô lớn", "Akkio: microshard đặt ở khoảng ba region gần nơi truy cập thay vì nhân bản mọi region; footprint −40%, traffic WAN −50% (theo Facebook).", "meta-2018-akkio"),
 (2019, "3. Quy mô lớn", "F16, HGRID và Minipack: 16 plane 100G thay 4 plane 400G vì điện và optics, gấp 4 capacity, network phẳng hơn, region lên sáu tòa nhà.", "meta-2019-f16-minipack"),
 (2019, "3. Quy mô lớn", "Scribe chuyển storage từ HDFS sang LogDevice: hơn 2,5 TB/giây vào, nới thứ tự và cho mất ít log để giữ availability, write quota theo category.", "meta-2019-scribe"),],
 " Đợt 60 lấp các hệ thống nền còn thiếu. Cache đi từ việc sửa memcached và kernel [[meta-2008-scaling-memcached]] tới proxy mcrouter [[meta-2014-mcrouter]]. Storage có RocksDB [[meta-2013-rocksdb]] rồi MyRocks [[meta-2016-myrocks]] (dẫn tới migration UDB 2017), HBase cho Messages theo cell [[meta-2011-messages-back-end]] và HydraBase [[meta-2014-hydrabase]], cold storage cho ảnh cũ [[meta-2015-cold-storage]], warehouse 300 PB [[meta-2014-data-warehouse-300-pb]]. Log và dữ liệu chuyển động có LogDevice [[meta-2017-logdevice]] và Scribe [[meta-2019-scribe]]; đặt dữ liệu theo người dùng có Akkio [[meta-2018-akkio]]. Network có F16 [[meta-2019-f16-minipack]] và NetNORAD [[meta-2016-netnorad]]. Vận hành có Chat 2009 với incident load balancer [[meta-2009-chat-stability]] và chương trình đo lỗi user nhìn thấy [[meta-2011-reliable-while-moving-fast]]; ML có FBLearner Flow [[meta-2016-fblearner-flow]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
# Đợt 61 (2026-11-01): luồng timeline theo công ty, Meta đợt 3: 16 bài quyết định kỹ thuật và incident từ engineering.fb.com; không có công ty mới
for k, add, story in [
 ("meta", [
 (2020, "3. Quy mô lớn", "Turbine quản lý stream processing: đặt task hai tầng qua shard manager, autoscaler dự đoán theo SLO, update job có tính ACID khi nhiều bên cùng sửa.", "meta-2020-turbine"),
 (2020, "3. Quy mô lớn", "Throughput autoscaling cho web tier: demand dự đoán cộng phần dồn khi mất region lớn nhất, supply đo bằng load test traffic thật; watchdog, reactive, giảm theo bước nhỏ; máy rảnh vào elastic compute.", "meta-2020-throughput-autoscaling"),
 (2020, "3. Quy mô lớn", "QUIC/HTTP/3 (mvfst) cho hơn 75% traffic internet: rollout từ traffic nội bộ rồi từng loại request; regression do heuristic của app tuned cho TCP.", "meta-2020-quic"),
 (2020, "3. Quy mô lớn", "Live cho broadcast chuyên nghiệp: ingest kiểu đài TV với stream dự phòng, request coalescing chống thundering herd ở edge, 7,2 triệu người xem đồng thời.", "meta-2020-live-streaming"),
 (2021, "3. Quy mô lớn", "FOQS: priority queue chung trên MySQL đã shard, lease, Prefetch Buffer, mô hình pull, namespace là đơn vị tenant; gần một nghìn tỉ item/ngày.", "meta-2021-foqs"),
 (2021, "3. Quy mô lớn", "Incident silent data corruption: một core CPU tính sai làm mất file khi giải nén; thu hẹp reproducer tới một core rồi đưa vào phát hiện cho cả fleet.", "meta-2021-silent-data-corruption"),
 (2021, "3. Quy mô lớn", "Peering tự phục vụ: OAuth PeeringDB, auditing queue, workflow cấu hình BGP session; hơn 1.400 session tự động.", "meta-2021-peering-automation"),
 (2021, "3. Quy mô lớn", "Network hose: lập kế hoạch backbone theo tổng ingress/egress mỗi data center thay vì traffic matrix từng cặp, reference demand set theo network cut.", "meta-2021-network-hose"),
 (2021, "3. Quy mô lớn", "Kangaroo: flash cache cho object rất nhỏ, KLog nhỏ gom ghi vào KSet, admission theo ngưỡng; miss −29% (paper SOSP).", "meta-2021-kangaroo"),
 (2021, "3. Quy mô lớn", "Power Loss Siren: switch rack báo mất điện khi còn pin, MySQL chủ động promote, web tier graceful shutdown (lỗi đỉnh giảm khoảng 100 lần); bỏ dãy rack cấp điện kép.", "meta-2021-power-loss-siren"),
 (2021, "4. Điều chỉnh", "FOQS từ regional sang global installation sau bão Florence 2018: queue node đi theo primary MySQL khi failover, routing service; migration Async không downtime (bài 1/2022).", "meta-2022-foqs-disaster-ready"),
 (2022, "4. Điều chỉnh", "LogDevice sửa Flexible Paxos: leader election theo write set đã ghi bền, hết stuck recovery chặn read.", "meta-2022-logdevice-flexible-paxos"),
 (2022, "3. Quy mô lớn", "Tìm silent data corruption bằng opportunistic testing (theo bảo trì) và ripple testing (trong production); cần cả hai.", "meta-2022-silent-errors"),
 (2022, "3. Quy mô lớn", "Delta: object storage ít dependency cho bootstrap và DR, chain replication, apportioned queries, control plane tự sửa chain.", "meta-2022-delta"),
 (2022, "4. Điều chỉnh", "Owl gộp ba hệ phân phối hot content: data plane P2P, tracker tập trung quyết policy theo chunk; hơn 700 PB/ngày (theo Meta).", "meta-2022-owl"),
 (2023, "3. Quy mô lớn", "Hạ tầng cho Threads: ZippyDB reshard qua logical shard và dồn capacity nhờ multi-tenancy; Async chạy follow hàng loạt trong rate limit.", "meta-2023-ha-tang-threads"),],
 " Đợt 61 thêm lớp nền tảng và vận hành của giai đoạn 2020–2023. Năng lực và chi phí có throughput autoscaling cho web tier [[meta-2020-throughput-autoscaling]] và network hose cho backbone [[meta-2021-network-hose]]. Network và phân phối có QUIC [[meta-2020-quic]], Live streaming [[meta-2020-live-streaming]], peering tự động [[meta-2021-peering-automation]] và Owl [[meta-2022-owl]]. Queue có FOQS [[meta-2021-foqs]], rồi bản global sau bão Florence [[meta-2022-foqs-disaster-ready]]; stream có Turbine [[meta-2020-turbine]]. Storage có Kangaroo [[meta-2021-kangaroo]], Delta cho bootstrap [[meta-2022-delta]] và bản sửa Flexible Paxos của LogDevice [[meta-2022-logdevice-flexible-paxos]]. Độ tin cậy phần cứng có incident silent data corruption [[meta-2021-silent-data-corruption]], cách tìm nó trên cả fleet [[meta-2022-silent-errors]] và Power Loss Siren [[meta-2021-power-loss-siren]]. Từ 10/2021 công ty mang tên Meta; năm 2023 hạ tầng chung đỡ Threads mà không cần hệ riêng [[meta-2023-ha-tang-threads]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
# Đợt 62 (2026-11-02): luồng timeline theo công ty, Meta đợt 4: 16 bài quyết định kỹ thuật và incident (2008–2012, 2025–2026); không có công ty mới
for k, add, story in [
 ("meta", [
 (2008, "2. Tăng trưởng", "Data center thứ hai ở Virginia, MySQL secondary chỉ đọc: secondary xoá memcache khi áp dụng replication stream; load balancer Layer 7 gửi trang chỉ đọc sang Virginia, vừa ghi thì về California 20 giây.", "meta-2008-scaling-out-virginia"),
 (2008, "2. Tăng trưởng", "Cassandra cho Inbox Search: column family, consistent hashing giữ thứ tự, gossip, eventual consistency và replication giữa data center.", "meta-2008-cassandra"),
 (2009, "2. Tăng trưởng", "Hive đưa table, partition và SQL lên Hadoop thay warehouse RDBMS thương mại; 2 PB, 15 TB nạp mỗi ngày.", "meta-2009-hive"),
 (2010, "2. Tăng trưởng", "Typeahead: cache sẵn ở browser, aggregator Thrift không state gọi song song các leaf service chuyên biệt; dark test bằng typeahead cũ.", "meta-2010-typeahead"),
 (2010, "2. Tăng trưởng", "BigPipe chia trang thành pagelet và pipeline giữa server và browser; latency cảm nhận giảm khoảng một nửa.", "meta-2010-bigpipe"),
 (2011, "3. Quy mô lớn", "Live commenting: push thay polling, write locally read globally cho 16 triệu association người xem mỗi giây.", "meta-2011-live-commenting"),
 (2011, "3. Quy mô lớn", "Backup MySQL từ mysqldump sang physical backup XtraBackup: full hằng tuần, incremental hybrid hằng ngày, restore từng table.", "meta-2011-mysql-backup-xtrabackup"),
 (2011, "3. Quy mô lớn", "Data center Prineville tự thiết kế (Open Compute): bỏ UPS tập trung, PDU và chiller; PUE 1,07, CapEx giảm 45%.", "meta-2011-data-center-prineville"),
 (2011, "3. Quy mô lớn", "Application server của Messages trên HBase: mỗi user một row và một app server, index ở application layer, action log để replay khi đổi schema hay migration.", "meta-2011-messages-application-server"),
 (2011, "3. Quy mô lớn", "Project Triforce giả lập region thứ ba bằng một cluster ở Virginia với traffic thật; Kobold bật cluster mới trong dưới 30 ngày.", "meta-2011-project-triforce"),
 (2011, "3. Quy mô lớn", "Dời warehouse Hadoop 30 PB sang data center mới: bulk copy DistCp, replicate theo audit log của Hive, cutover bằng DNS.", "meta-2011-migrate-hadoop-30-pb"),
 (2011, "3. Quy mô lớn", "FBAR tự khắc phục lỗi server từ alert monitoring bằng workflow plugin; làm việc của khoảng 200 sysadmin.", "meta-2011-fbar-tu-sua-loi"),
 (2012, "3. Quy mô lớn", "Timeline: denormalize dữ liệu nhiều năm, row sắp theo (user, time), aggregator chạy trên máy database, chỉ dùng công nghệ đã chứng minh.", "meta-2012-timeline"),
 (2025, "4. Điều chỉnh", "Reliability phần cứng AI: Fleetscanner, Ripple, Hardware Sentinel tìm silent data corruption; reductive triage, hyper-checkpointing cho training.", "meta-2025-do-tin-cay-phan-cung-ai"),
 (2026, "4. Điều chỉnh", "Instantaneous PowerLoss Storm: tắt điện tức thì cả region; Belljar và recovery kit cho circular dependency khi bootstrap Twine.", "meta-2026-instant-power-loss-storm"),
 (2026, "4. Điều chỉnh", "ZGateway: proxy không state trước ZippyDB, fan-in bị chặn, batching và coalescing giữa client, load shedding theo tenant.", "meta-2026-zgateway")],
 " Đợt 62 lấp giai đoạn 2008–2012 và thêm ba bài 2025–2026. Thời Facebook: data center thứ hai ở Virginia với cache invalidation theo replication stream [[meta-2008-scaling-out-virginia]], Cassandra cho Inbox Search [[meta-2008-cassandra]], Hive trên Hadoop [[meta-2009-hive]] rồi cuộc dời warehouse 30 PB [[meta-2011-migrate-hadoop-30-pb]]. Ở tầng web có typeahead [[meta-2010-typeahead]], BigPipe [[meta-2010-bigpipe]], live commenting [[meta-2011-live-commenting]] và Timeline [[meta-2012-timeline]]; Messages có application server trên HBase [[meta-2011-messages-application-server]]; MySQL có backup physical [[meta-2011-mysql-backup-xtrabackup]]. Năm 2011 Facebook tự thiết kế data center Prineville [[meta-2011-data-center-prineville]], chuẩn bị phần mềm bằng region giả lập Triforce [[meta-2011-project-triforce]] và tự động khắc phục lỗi server bằng FBAR [[meta-2011-fbar-tu-sua-loi]]. Thời Meta: reliability phần cứng AI [[meta-2025-do-tin-cay-phan-cung-ai]], bài tắt điện tức thì cả region [[meta-2026-instant-power-loss-storm]] và proxy ZGateway trước ZippyDB [[meta-2026-zgateway]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
# Đợt 63 (2026-11-03): luồng timeline theo công ty, Meta đợt 5: 16 bài priority 2 kế tiếp (2012–2015); không có công ty mới
for k, add, story in [
 ("meta", [
 (2012, "3. Quy mô lớn", "Avatarnode: Namenode HDFS có Standby nóng qua ZooKeeper, Datanode gửi block report cho cả hai, failover làm tay; ước bỏ khoảng 50% downtime bảo trì.", "meta-2012-hdfs-avatarnode"),
 (2012, "3. Quy mô lớn", "Claspin: heatmap mỗi pixel một host, màu theo stat nóng nhất so với threshold, để giám sát memcache và TAO.", "meta-2012-claspin-monitoring-cache"),
 (2012, "3. Quy mô lớn", "Corona thay scheduler Hadoop MapReduce: cluster manager tách khỏi job tracker mỗi job, push thay heartbeat, rollout theo team trong ba tháng.", "meta-2012-corona-mapreduce"),
 (2013, "3. Quy mô lớn", "McDipper: cache trên flash nói protocol memcache, delete hold-off; giảm tới 90% server ở pool lớn, hai tier McDipper cache ảnh trước Haystack.", "meta-2013-mcdipper-flash-cache"),
 (2013, "3. Quy mô lớn", "Windex: state machine cấp lại host MySQL cho spare pool, retry có giới hạn, kiểm tra lại state trước mỗi bước.", "meta-2013-windex-provisioning"),
 (2013, "3. Quy mô lớn", "Giraph cho graph 1.000 tỉ cạnh: input tách vertex và edge, HiveIO, byte array thay object, sharded aggregator.", "meta-2013-giraph-trillion-edges"),
 (2010, "3. Quy mô lớn", "Flashcache: flash trước disk dưới MySQL bằng device mapper (từ 2010); bản 3.x năm 2013 nâng hit rate từ 60% lên 80%.", "meta-2013-flashcache"),
 (2013, "3. Quy mô lớn", "MPS: state machine không state riêng tự động copy, promote, replace MySQL theo decision matrix (state, problem).", "meta-2013-mysql-pool-scanner"),
 (2014, "3. Quy mô lớn", "Graph partitioning trên Giraph để shard theo bạn bè thay hash ID; 76–77% cạnh cục bộ, page rank nhanh gấp đôi.", "meta-2014-giraph-graph-partitioning"),
 (2013, "3. Quy mô lớn", "HDFS RAID theo thư mục (XOR rồi Reed-Solomon theo tuổi dữ liệu) giải small file problem; hàng chục PB tiết kiệm tới cuối 2013.", "meta-2014-hdfs-raid"),
 (2014, "3. Quy mô lớn", "Autoscale: load balancer dồn tải vào active pool do PI controller chọn cỡ; điện web cluster giảm 10–15% mỗi ngày.", "meta-2014-autoscale-tiet-kiem-nang-luong"),
 (2014, "3. Quy mô lớn", "Messenger mobile-first: snapshot + delta qua MQTT, Thrift thay JSON, Iris là queue có thứ tự với con trỏ riêng cho app và storage.", "meta-2014-messenger-mobile-first"),
 (2011, "3. Quy mô lớn", "Proxygen: HTTP stack C++ tự viết (session, codec, transaction, handler) làm lõi chung cho load balancer và hơn một chục hệ (từ 2011).", "meta-2014-proxygen"),
 (2014, "3. Quy mô lớn", "Query engine Audience Insights: số nguyên trong memory, bitmap cộng dồn, fan-out cắt leaf chậm; p99 giảm hơn 90%.", "meta-2014-audience-insights-query-engine"),
 (2015, "3. Quy mô lớn", "Multifeed tách aggregator nặng CPU và leaf nặng memory ra hai loại server; RAM giảm 75–80%.", "meta-2015-multifeed-redesign"),
 (2015, "3. Quy mô lớn", "Software RAID 5 với write-ahead log trên SSD bịt write hole, rebuild chỉ replay log; merge vào Linux 4.4.", "meta-2015-software-raid-wal")],
 " Đợt 63 lấp giai đoạn 2012–2015, vẫn thời Facebook. Dữ liệu lớn: Standby cho Namenode [[meta-2012-hdfs-avatarnode]], scheduler Corona [[meta-2012-corona-mapreduce]], Giraph cho graph 1.000 tỉ cạnh [[meta-2013-giraph-trillion-edges]] rồi graph partitioning để shard theo bạn bè [[meta-2014-giraph-graph-partitioning]], HDFS RAID [[meta-2014-hdfs-raid]] và query engine Audience Insights [[meta-2014-audience-insights-query-engine]]. Cache và storage: heatmap Claspin [[meta-2012-claspin-monitoring-cache]], McDipper trên flash [[meta-2013-mcdipper-flash-cache]], Flashcache dưới MySQL [[meta-2013-flashcache]], write-ahead log cho software RAID [[meta-2015-software-raid-wal]]. MySQL được vận hành tự động bằng MPS [[meta-2013-mysql-pool-scanner]] và Windex [[meta-2013-windex-provisioning]]. Ở serving layer: Proxygen [[meta-2014-proxygen]], Autoscale tiết kiệm điện [[meta-2014-autoscale-tiet-kiem-nang-luong]], Messenger mobile-first với Iris [[meta-2014-messenger-mobile-first]] và Multifeed tách aggregator khỏi leaf [[meta-2015-multifeed-redesign]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
# Đợt 64 (2026-11-09): luồng timeline theo công ty, Meta đợt 6: 16 bài priority 2 kế tiếp (2016–2020); không có công ty mới
for k, add, story in [
 ("meta", [
 (2016, "3. Quy mô lớn", "Open/R: routing platform tự viết, KV-STORE phát tán state làm message bus, SPF kèm loop-free alternate tính sẵn, FIB gỡ next-hop hỏng không chờ SPF.", "meta-2016-open-r"),
 (2016, "3. Quy mô lớn", "Zstandard 1.0: format nén cho CPU hiện đại (stream song song, branchless, FSE), 22 level, dictionary cho dữ liệu nhỏ; giải nén gần gấp đôi zlib.", "meta-2016-zstandard"),
 (2016, "3. Quy mô lớn", "ORC restore thử liên tục backup MySQL (dump + binlog), chọn binlog cần replay bằng so tập GTID.", "meta-2016-mysql-backup-validation"),
 (2013, "3. Quy mô lớn", "Beringei/Gorilla (từ 2013, open source 2017): TSDB in-memory 24 giờ thay HBase, nén delta-of-delta + XOR ít nhất 90%; 10 tỉ series.", "meta-2017-beringei-time-series"),
 (2018, "3. Quy mô lớn", "Fabric Aggregator: thay chassis bằng nhiều switch Wedge 100 chạy BGP, hai lớp subswitch east/west và north/south scale độc lập.", "meta-2018-fabric-aggregator"),
 (2018, "3. Quy mô lớn", "Vending Machine: ZTP qua DHCP + Python agent, các bước của MOP thành step độc lập ghép workflow cho backbone.", "meta-2018-backbone-zero-touch-provisioning"),
 (2018, "3. Quy mô lớn", "Katran: L4 load balancer trên XDP/eBPF thay IPVS, Maglev hash có trọng số, chạy chung host với backend trong PoP.", "meta-2018-katran-l4-load-balancer"),
 (2018, "3. Quy mô lớn", "Spiral: classifier học online thay blocklist viết tay cho reactive cache; hỗ trợ query mới từ vài tuần xuống vài phút.", "meta-2018-spiral-self-tuning"),
 (2018, "3. Quy mô lớn", "Location-Aware Distribution thay watch của ZooKeeper bằng cây peer-to-peer phân phối config; file tới 100 MB, khoảng 40.000 subscriber mỗi distributor.", "meta-2018-location-aware-distribution"),
 (2018, "3. Quy mô lớn", "oomd: OOM killer ở userspace theo PSI và cgroup2, kill list theo workload; livelock 30 phút biến mất.", "meta-2018-oomd"),
 (2018, "3. Quy mô lớn", "Fizz: TLS 1.3 C++ thay Zero protocol, async mặc định, state machine kiểm lúc compile, 0-RTT có allowlist và replay cache; hơn 50% traffic.", "meta-2018-fizz-tls13"),
 (2018, "3. Quy mô lớn", "Presto mở sketch HyperLogLog (APPROX_SET, MERGE) để roll up và đếm distinct theo cửa sổ không quét lại dữ liệu; nhanh hơn 7–1.000 lần.", "meta-2018-hyperloglog-presto"),
 (2019, "3. Quy mô lớn", "DHCPLB viết bằng Go thay Kea single-thread làm DHCP server, A/B test qua pool stable/candidate; ít hơn 10 lần server.", "meta-2019-dhcplb-server"),
 (2012, "3. Quy mô lớn", "Encryption giữa service: Kerberos (từ 2012) sang mutual TLS, internal CA cấp certificate lúc dựng container và derive STEK theo identity (bài 2019).", "meta-2019-service-encryption"),
 (2019, "3. Quy mô lớn", "Aria: table scan của Presto đẩy filter xuống connector, đổi thứ tự filter theo hiệu quả, skip dòng trong reader; prototype giảm khoảng 20% CPU.", "meta-2019-aria-presto"),
 (2020, "4. Điều chỉnh", "Project LightSpeed: viết lại Messenger iOS quanh OS, SQLite/MSYS và server broker; core code từ 1,7 triệu xuống 360.000 dòng.", "meta-2020-messenger-lightspeed")],
 " Đợt 64 đi tiếp giai đoạn 2016–2020, vẫn thời Facebook. Network: routing platform Open/R [[meta-2016-open-r]], Fabric Aggregator ghép từ switch nhỏ [[meta-2018-fabric-aggregator]], tự động build backbone bằng Vending Machine [[meta-2018-backbone-zero-touch-provisioning]], L4 load balancer Katran trên XDP [[meta-2018-katran-l4-load-balancer]] và DHCPLB thay Kea [[meta-2019-dhcplb-server]]. Bảo mật: TLS 1.3 với Fizz [[meta-2018-fizz-tls13]] và mutual TLS thay Kerberos giữa các service [[meta-2019-service-encryption]]. Dữ liệu: Zstandard [[meta-2016-zstandard]], restore thử backup MySQL liên tục [[meta-2016-mysql-backup-validation]], TSDB in-memory Beringei [[meta-2017-beringei-time-series]], sketch HyperLogLog [[meta-2018-hyperloglog-presto]] và table scan Aria [[meta-2019-aria-presto]] trong Presto. Vận hành: config phân phối theo cây LAD [[meta-2018-location-aware-distribution]], oomd ở userspace [[meta-2018-oomd]], heuristic tự học Spiral [[meta-2018-spiral-self-tuning]]. Client: Messenger iOS viết lại trong Project LightSpeed [[meta-2020-messenger-lightspeed]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)
# Đợt 65 (2026-11-10): luồng timeline theo công ty, Meta đợt 7: 16 bài priority 2 kế tiếp (2020–2022); không có công ty mới
for k, add, story in [
 ("meta", [
 (2020, "3. Quy mô lớn", "Health Compass + Incident Tracker: một định nghĩa performance scenario cho mọi tool, phát hiện regression so release với release, gộp thành một task.", "meta-2020-health-compass-incident-tracker"),
 (2020, "3. Quy mô lớn", "Thay ntpd bằng chrony cho cả fleet; kiểm bằng 1PPS và thiết bị GNSS, từ khoảng 10 ms xuống khoảng 100 µs; dịch vụ public time.facebook.com.", "meta-2020-ntp-time-service"),
 (2020, "3. Quy mô lớn", "Async làm lại: delay tolerance mỗi job, queue riêng theo use case thay bảng MySQL, time shifting, batching, quota và rate limit trên pool multi-tenant.", "meta-2020-async-computing"),
 (2020, "3. Quy mô lớn", "100% ZooKeeper lên Twine shared pool, kể cả ensemble Twine phụ thuộc: task controller NACK thao tác nguy hại quorum, lối thoát DR, kernel patch cho kswapd theo container.", "meta-2020-zookeeper-twine"),
 (2017, "3. Quy mô lớn", "Sau incident Forest City 2017 (mất 3% capacity nhưng drain cả DC), chia fault domain, rải đều rack, service, replica và giữ buffer một domain (bài 2020).", "meta-2020-workload-placement-fault-tolerance"),
 (2020, "3. Quy mô lớn", "Twine một control plane mỗi region tới một triệu máy, host profile, một loại máy nhỏ: tiết kiệm 18% điện, 17% TCO.", "meta-2020-twine-shared-infrastructure"),
 (2020, "3. Quy mô lớn", "Sửa phần cứng theo tầng (MachineChecker, FBAR, Cyborg, ticket), báo lỗi memory lai CMCI + SMI, ML đoán cách sửa.", "meta-2020-hardware-remediation"),
 (2021, "3. Quy mô lớn", "Minesweeper: root cause analysis cho bug app bằng sequential pattern mining so trace lỗi với trace không lỗi; khoảng 85% đúng.", "meta-2021-minesweeper"),
 (2021, "3. Quy mô lớn", "Instagram Threads: route cả request ghi media tới region có backing store của write-through cache; send latency giảm khoảng 29%.", "meta-2021-send-latency"),
 (2021, "3. Quy mô lớn", "Routing BGP trong data center: AS number dùng lại, summarization phân cấp, backup path định sẵn, BGP agent tự viết qua emulation và canary.", "meta-2021-bgp-data-center"),
 (2021, "3. Quy mô lớn", "SSLWall bắt buộc encryption giữa service bằng eBPF trên mỗi host (passive trước, chặn sau); Transparent TLS cho phần đuôi qua proxy cục bộ.", "meta-2021-enforcing-encryption"),
 (2019, "3. Quy mô lớn", "SLICK (dựng 2019, bài 12/2021): SLO store chung, dữ liệu một phút giữ hai năm trong MySQL đã shard, SLO làm tiêu chí incident; hơn 1.000 service.", "meta-2021-slick-slo"),
 (2022, "3. Quy mô lớn", "BellJar: test khôi phục trong môi trường bị cắt mọi thứ, mở lại theo allowlist, runbook thành test trong CI.", "meta-2022-belljar"),
 (2021, "3. Quy mô lớn", "TMO (production từ 2021, bài 2022): PSI + Senpai đẩy memory lạnh ra zswap hoặc SSD, thuật toán swap mới; tiết kiệm 20–32% memory mỗi server.", "meta-2022-transparent-memory-offloading"),
 (2022, "3. Quy mô lớn", "Global capacity management cho 14 region: Global Reservations (solver MILP) và Regional Fluidity dời service theo demand source.", "meta-2022-global-capacity-management"),
 (2022, "3. Quy mô lớn", "Network Entitlement: quota bandwidth backbone theo service, region, class kèm SLO; phần vượt bị hạ class, chỉ drop khi congestion.", "meta-2022-network-entitlement")],
 " Đợt 65 đi tiếp giai đoạn 2020–2022 (Facebook tới 28/10/2021, Meta từ đó). Nền tảng và capacity: ZooKeeper lên chính Twine [[meta-2020-zookeeper-twine]], Twine một control plane mỗi region [[meta-2020-twine-shared-infrastructure]], rải workload qua fault domain [[meta-2020-workload-placement-fault-tolerance]], capacity toàn cầu [[meta-2022-global-capacity-management]] và memory offloading TMO [[meta-2022-transparent-memory-offloading]]. Network: BGP trong data center [[meta-2021-bgp-data-center]], quota bandwidth backbone [[meta-2022-network-entitlement]], route request theo vị trí backing store [[meta-2021-send-latency]], bắt buộc encryption bằng eBPF [[meta-2021-enforcing-encryption]], dịch vụ thời gian chrony [[meta-2020-ntp-time-service]]. Vận hành: job queue Async [[meta-2020-async-computing]], sửa phần cứng tự động [[meta-2020-hardware-remediation]], SLO store SLICK [[meta-2021-slick-slo]], test khôi phục BellJar [[meta-2022-belljar]], phát hiện regression [[meta-2020-health-compass-incident-tracker]] và root cause analysis Minesweeper [[meta-2021-minesweeper]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 66 (2026-11-11): luồng timeline theo công ty, Meta đợt 8: 16 bài priority 2 kế tiếp (2022–2024); không có công ty mới
for k, add, story in [
 ("meta", [
 (2022, "3. Quy mô lớn", "Tầng DPP tách khỏi trainer cho data ingestion của ML; feature flattening, reordering và FlatMaps cắt 35–45% power budget cho ingestion.", "meta-2022-ml-data-ingestion"),
 (2022, "3. Quy mô lớn", "Instagram đóng gói lại frame progressive thành ABR cơ bản thay vì transcode: chi phí giảm 94%, watch time encoding advanced tăng 33%.", "meta-2022-instagram-video-compute"),
 (2022, "3. Quy mô lớn", "Tulip: format logging binary trên Thrift, field ID do hệ thống gán và giữ vĩnh viễn, thay Hive Text và JSON.", "meta-2022-tulip"),
 (2022, "3. Quy mô lớn", "Code review: metric P75 Time In Review kèm guardrail Eyeball Time; Next Reviewable Diff, reviewer recommendation mới, Nudgebot.", "meta-2022-code-review-time"),
 (2022, "3. Quy mô lớn", "Quyết định đưa PTP vào mọi data center thay NTP: hardware timestamp, chỉ transparent clock, Time Appliance tự làm.", "meta-2022-ptp-future-computing"),
 (2022, "3. Quy mô lớn", "Kiến trúc PTP: Time Card, server ptp4u bằng Go hơn một triệu client mỗi máy, API fbclock trả Window of Uncertainty, linearizability check.", "meta-2022-ptp-deployment"),
 (2023, "3. Quy mô lớn", "Migrate hơn 30.000 logging schema sang Tulip: mixed mode trên cùng stream, Reader cho consumer, shadow logger, tự chọn schema đã sẵn sàng.", "meta-2023-tulip-migration"),
 (2023, "3. Quy mô lớn", "Async tier làm lại: tailer cho từng nguồn push tới scheduler chung, delay service để stream giữ at-least-once.", "meta-2023-async-computing-learnings"),
 (2014, "3. Quy mô lớn", "FBiOS 2014–2020: ComponentKit thay Core Data/MVC, dylib lazy load cho startup, plugin system sinh từ Buck, giấu C++ để dùng Swift (bài 2023).", "meta-2023-facebook-ios-architecture"),
 (2023, "3. Quy mô lớn", "Buck2 viết lại bằng Rust: rule Starlark tách khỏi core, một dependency graph incremental; build nhanh gấp đôi Buck1.", "meta-2023-buck2"),
 (2023, "3. Quy mô lớn", "Millisampler: tc filter eBPF lấy mẫu traffic ở chu kỳ 100 µs tới 10 ms trên mọi server.", "meta-2023-millisampler"),
 (2023, "3. Quy mô lớn", "Instagram Explore: retrieval Two Tower với ANN, rank hai tầng (distillation, MTML), tính sẵn giờ thấp điểm.", "meta-2023-instagram-explore"),
 (2024, "3. Quy mô lớn", "Hai cluster 24.576 GPU H100 (RoCE và InfiniBand) cho Llama 3; storage checkpoint trên Tectonic, scheduler theo topology.", "meta-2024-genai-infrastructure"),
 (2024, "3. Quy mô lớn", "Logarithm: service log multi-tenant hơn 100 GB/s, tách ingestion, query, storage theo tầng, dùng cho debug training AI.", "meta-2024-logarithm"),
 (2024, "3. Quy mô lớn", "Composable data management: execution engine Velox dùng chung cho hơn 10 engine, Presto hiệu quả hơn 3–10 lần.", "meta-2024-composable-data-management"),
 (2024, "3. Quy mô lớn", "Training LLM: Grand Teton sửa cho H100 700 W, capacity dự phòng để restart job, collective theo topology trên RoCE và InfiniBand.", "meta-2024-llm-training-at-scale")],
 " Đợt 66 đi tiếp giai đoạn 2022–2024 (Meta). Dữ liệu: ingestion cho training ML [[meta-2022-ml-data-ingestion]], format logging Tulip [[meta-2022-tulip]] và cuộc migration của nó [[meta-2023-tulip-migration]], execution engine Velox dùng chung [[meta-2024-composable-data-management]]. Hạ tầng AI: cluster GPU cho GenAI [[meta-2024-genai-infrastructure]], training LLM [[meta-2024-llm-training-at-scale]], gợi ý Instagram Explore [[meta-2023-instagram-explore]]. Thời gian và network: PTP [[meta-2022-ptp-future-computing]] [[meta-2022-ptp-deployment]], đo traffic dưới millisecond [[meta-2023-millisampler]]. Nền tảng và vận hành: Async tier làm lại [[meta-2023-async-computing-learnings]], log Logarithm [[meta-2024-logarithm]], compute video Instagram [[meta-2022-instagram-video-compute]]. Công cụ kỹ sư: code review [[meta-2022-code-review-time]], Buck2 [[meta-2023-buck2]], kiến trúc app iOS từ thời Facebook [[meta-2023-facebook-ios-architecture]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 67 (2026-11-12): luồng timeline theo công ty, Meta đợt 9: 16 bài priority 2 kế tiếp (2024–2026); không có công ty mới
for k, add, story in [
 ("meta", [
 (2024, "3. Quy mô lớn", "Maintenance train và OpsPlanner cho AI cluster: upgrade host stack cuốn chiếu theo domain, job stack (CUDA) luôn nhất quán, khoảng một triệu thao tác mỗi ngày.", "meta-2024-maintaining-ai-capacity"),
 (2024, "3. Quy mô lớn", "RCA bằng LLM: heuristic thu hẹp change trong monorepo, Llama 2 7B fine-tune xếp hạng; 42% có root cause trong top 5.", "meta-2024-ai-incident-response"),
 (2024, "3. Quy mô lớn", "Prediction robustness cho ads: Snapshot Validator chặn snapshot hỏng trước khi nhận traffic (giảm 74%), tự chặn feature và label lỗi.", "meta-2024-ml-prediction-robustness"),
 (2024, "3. Quy mô lớn", "Tail utilization của inference ads: polling load, load counter theo model, memory bandwidth khi đặt replica; thêm 35% load không thêm capacity.", "meta-2024-tail-utilization-ads-inference"),
 (2024, "3. Quy mô lớn", "Backend network RoCEv2 cho training: AI Zone Clos hai tầng, E-ECMP hash theo queue pair, tắt DCQCN và để bên nhận cấp phép gửi.", "meta-2024-roce-ai-training"),
 (2024, "3. Quy mô lớn", "Privacy Aware Infrastructure: Policy Zones kiểm luồng dữ liệu theo annotation ở runtime (HHVM, Presto, Spark) thay cho point checking.", "meta-2024-privacy-aware-infrastructure"),
 (2024, "3. Quy mô lớn", "Video app Facebook: gộp Watch và Reels (data model, UI, rồi ranking 8/2024); prefetch và head load song song, dynamic pagination do ranking quyết.", "meta-2024-video-delivery-system"),
 (2025, "3. Quy mô lớn", "Strobelight: orchestrator 42 profiler eBPF trên mọi host, dynamic sampling có trọng số, symbolize tập trung; LBR nuôi FDO cho 200 service lớn nhất.", "meta-2025-strobelight"),
 (2025, "3. Quy mô lớn", "Instagram hơn 1.000 model: model registry với criticality tier, launch tự động bằng replay traffic, SLO model stability theo calibration và NE.", "meta-2025-instagram-1000-models"),
 (2025, "3. Quy mô lớn", "10X Backbone: DC metro dựng sẵn, scale up và scale out Express Backbone, ZR giảm 80–90% điện; AI Backbone nối cluster nhiều campus.", "meta-2025-10x-backbone"),
 (2025, "3. Quy mô lớn", "LLM inference: tensor parallelism với allreduce DDA, context parallelism cho 1M token, expert parallelism cho MoE.", "meta-2025-llm-inference-parallelism"),
 (2025, "3. Quy mô lớn", "Disaggregated Scheduled Fabric: chassis tách thành RDSW/FDSW, rải cell trên mọi path theo credit, Input Balanced Mode khi link hỏng.", "meta-2025-disaggregated-scheduled-fabric"),
 (2025, "3. Quy mô lớn", "GEM: foundation model cỡ LLM cho ads, chuyển kiến thức xuống hàng trăm vertical model; effective training FLOPS tăng 23 lần.", "meta-2025-gem-ads-model"),
 (2025, "3. Quy mô lớn", "Zoomer: platform profiling và debug cho mọi job AI, tự profile quanh iteration 550–555, tìm straggler và bottleneck.", "meta-2025-zoomer"),
 (2026, "3. Quy mô lớn", "Cluster Prometheus 1 GW: tầng backend aggregation nối L2 fabric DSF và NSF giữa các toà, deep buffer cho đoạn dài.", "meta-2026-prometheus-backend-aggregation"),
 (2026, "3. Quy mô lớn", "Adaptive Ranking Model: model ads cỡ LLM ở latency khoảng 100 ms nhờ tính phần user một lần mỗi request, FP8 chọn lọc, embedding shard nhiều GPU.", "meta-2026-adaptive-ranking-model")],
 " Đợt 67 đi tiếp giai đoạn 2024–2026 (Meta), chủ yếu hạ tầng AI. Network cho training: RoCE [[meta-2024-roce-ai-training]], fabric DSF [[meta-2025-disaggregated-scheduled-fabric]], backbone [[meta-2025-10x-backbone]] và tầng aggregation của cluster Prometheus [[meta-2026-prometheus-backend-aggregation]]. Vận hành AI capacity: bảo trì cluster [[meta-2024-maintaining-ai-capacity]], profiling [[meta-2025-strobelight]] [[meta-2025-zoomer]], RCA bằng LLM [[meta-2024-ai-incident-response]]. Ranking và model: robustness [[meta-2024-ml-prediction-robustness]], tail utilization của inference [[meta-2024-tail-utilization-ads-inference]], hơn 1.000 model Instagram [[meta-2025-instagram-1000-models]], foundation model GEM [[meta-2025-gem-ads-model]], Adaptive Ranking Model [[meta-2026-adaptive-ranking-model]], LLM inference [[meta-2025-llm-inference-parallelism]]. Ngoài ra: privacy theo luồng dữ liệu [[meta-2024-privacy-aware-infrastructure]] và video app Facebook [[meta-2024-video-delivery-system]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 68 (2026-11-13): luồng timeline theo công ty, Meta đợt 10: 6 bài priority 2 cuối còn đọc được (2026); không có công ty mới
for k, add, story in [
 ("meta", [
 (2026, "3. Quy mô lớn", "SilverTorch (Index as Model): user tower, ANN, filter và scoring gộp thành một model PyTorch trên GPU thay cho mesh microservice; compute cost efficiency 20,9 lần so với FAISS-CPU.", "meta-2026-silvertorch-index-as-model"),
 (2026, "3. Quy mô lớn", "BLOB storage cho AI: metadata phẳng trên ZippyDB, SDK đọc thẳng Tectonic không qua proxy, cache trên GPU host, cache tầng L1–L3 và prefetch thay cho copy snapshot giữa region.", "meta-2026-ai-storage-blueprint"),
 (2026, "3. Quy mô lớn", "MetaRoCE: transport RDMA rải packet qua nhiều path, ghi thẳng không cần reorder buffer, SACK theo path, không cần PFC; mở spec qua OCP.", "meta-2026-metaroce-rdma-transport"),
 (2026, "3. Quy mô lớn", "NTS ở nts.meta.com: time service có xác thực, cookie niêm phong bằng khoá rút theo ngày nên server không giữ state.", "meta-2026-nts-authenticated-time"),
 (2026, "3. Quy mô lớn", "Instagram Live ingest chuyển từ RUSH sang Media over QUIC: edge dịch về định dạng RUSH, rollout theo nhóm experiment ở server, đạt ngang RUSH.", "meta-2026-media-over-quic-instagram-live"),
 (2026, "3. Quy mô lớn", "Prometheus: hàng trăm nghìn GPU GB200/GB300, 8 GPU spare mỗi NVL72, PAFT và checkpoint theo phạm vi lỗi; gián đoạn giảm 99% sau một năm.", "meta-2026-prometheus-gigawatt-supercluster")],
 " Đợt 68 đóng phần priority 2 còn đọc được của Meta (2026). Retrieval recommendation thành một model [[meta-2026-silvertorch-index-as-model]]; storage cho AI [[meta-2026-ai-storage-blueprint]]; transport RDMA mới [[meta-2026-metaroce-rdma-transport]]; giờ có xác thực [[meta-2026-nts-authenticated-time]]; transport ingest live mới [[meta-2026-media-over-quic-instagram-live]]; vận hành supercluster Prometheus [[meta-2026-prometheus-gigawatt-supercluster]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 69 (2026-11-15): luồng timeline theo công ty, Meta đợt 11: 16 bài priority 3 sớm nhất (2008–2011) qua đọc intro; không có công ty mới
for k, add, story in [
 ("meta", [
 (2008, "2. Tăng trưởng", "Scribe bản đầu: server xếp thành directed graph, spool xuống disk khi mất kết nối nhưng không sync từng message; message chỉ là category + string; hơn 100 use case.", "meta-2008-scribe-open-source"),
 (2008, "2. Tăng trưởng", "Counter bầu cử dựng trong khoảng 12 giờ: click vào Scribe, script gộp ghi một key memcached nhân 20 bản; hơn 3,6 tỉ request trong chưa tới 24 giờ.", "meta-2008-election-counter"),
 (2009, "2. Tăng trưởng", "XHProfLive: profile mọi function PHP trên một sample request production, gộp theo page và data center, bot alert regression kèm diff report.", "meta-2009-xhproflive"),
 (2009, "2. Tăng trưởng", "Live feed lễ nhậm chức (đỉnh hơn 1 triệu user đồng thời): tab chung qua memcache và CDN, dark launch JavaScript vài tuần trước, ba mươi lever giảm tải.", "meta-2009-live-feed-inauguration"),
 (2009, "2. Tăng trưởng", "Launch username cho 200 triệu user: 1 TB memcache riêng, trang đăng ký tối giản, dark launch hai tuần, lever giảm tải và \"nuclear option\" không phải dùng.", "meta-2009-hammering-usernames"),
 (2009, "2. Tăng trưởng", "Username: tier memcache replicate làm nguồn đọc chính khi kiểm tên, database quyết định cuối, optimistic concurrency control, dựng lại node từ log Scribe.", "meta-2009-username-land-rush"),
 (2009, "2. Tăng trưởng", "Uploader ảnh bỏ ActiveX/Java applet, thay bằng plug-in chỉ cấp JavaScript API với local web server và kill switch theo version.", "meta-2009-photo-uploader-plugin"),
 (2009, "2. Tăng trưởng", "Dyno đo capacity web node bằng traffic production (nhóm control và nhóm đổi một thành phần); Nehalem hơn Harpertown 62% RPS, chọn CPU theo performance per watt.", "meta-2009-real-world-benchmarking"),
 (2010, "3. Quy mô lớn", "Capability browser mobile lấy từ survey hàng triệu user và experiment tự dò, ước lượng theo nhóm device, vá vào WURFL.", "meta-2010-crowdsource-mobile-device-capabilities"),
 (2010, "3. Quy mô lớn", "Data center thuê thứ nhất: cold aisle containment, chỉnh fan server, tắt 15 CRAH, nâng nhiệt độ khí hồi và nước lạnh; gần 2,5 triệu kWh/năm.", "meta-2010-data-center-energy"),
 (2010, "3. Quy mô lớn", "Data center thuê thứ hai: thay tấm sàn đục lỗ, nâng nhiệt độ cấp 51 lên 67 °F để dùng khí ngoài trời 6.800 giờ/năm.", "meta-2010-data-center-cooling"),
 (2010, "3. Quy mô lớn", "Hadoop ba cách dùng (warehouse 30 PB, realtime HBase, backup MySQL) trên hai nhánh: AvatarNode, HDFS-RAID, append + sync cho HBase.", "meta-2010-hadoop-three-uses"),
 (2010, "3. Quy mô lớn", "Hive tự đổi common join sang map join theo kích thước lúc chạy, phát bảng nhỏ qua distributed cache; nhanh hơn 12–26 lần trên benchmark.", "meta-2010-hive-join-optimization"),
 (2011, "3. Quy mô lớn", "jemalloc: viết lại thread cache, mutex theo size class và nhả trước madvise, heap profiling trên production; nhanh hơn tcmalloc khoảng 4,5% trên server HipHop.", "meta-2011-jemalloc"),
 (2011, "3. Quy mô lớn", "Một site mobile cho mọi máy thay m. và touch.: component XHP tự render theo capability WURFL.", "meta-2011-one-mobile-site"),
 (2011, "3. Quy mô lớn", "Server Open Compute: nguồn 277VAC + 48VDC hiệu suất 94,5%, tủ pin thay UPS (giá 1/8), chassis 1,5U fan 60 mm, rack 90 server.", "meta-2011-open-compute-server")],
 " Đợt 69 mở priority 3 của Meta, bắt đầu từ các bài sớm nhất (2008–2011). Gom log chung [[meta-2008-scribe-open-source]] và một counter dựng trên nó [[meta-2008-election-counter]]; profiling production [[meta-2009-xhproflive]]; hai sự kiện tải đỉnh được chuẩn bị bằng dark launch và lever giảm tải [[meta-2009-live-feed-inauguration]] [[meta-2009-hammering-usernames]] [[meta-2009-username-land-rush]]; uploader ảnh mới [[meta-2009-photo-uploader-plugin]]; đo hardware bằng traffic thật [[meta-2009-real-world-benchmarking]]; tiết kiệm điện ở data center thuê [[meta-2010-data-center-energy]] [[meta-2010-data-center-cooling]] trước server Open Compute [[meta-2011-open-compute-server]]; Hadoop và Hive [[meta-2010-hadoop-three-uses]] [[meta-2010-hive-join-optimization]]; allocator [[meta-2011-jemalloc]]; web mobile [[meta-2010-crowdsource-mobile-device-capabilities]] [[meta-2011-one-mobile-site]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 70 (2026-11-15): luồng timeline theo công ty, Meta đợt 12: 16 bài priority 3 kế tiếp (2011–2012) qua đọc intro; không có công ty mới
for k, add, story in [
 ("meta", [
 (2011, "3. Quy mô lớn", "Video calling dựa trên Skype: plugin cài inline theo từng cặp OS/browser, user ID mã hoá khi gọi API Skype, JavaScript phân xử state giữa server và plugin.", "meta-2011-video-calling"),
 (2011, "3. Quy mô lớn", "Doppler: probe JavaScript trên mẫu nhỏ page hit (5–50 triệu experiment/ngày) đo DNS latency và RTT tới từng data center, rollup theo quốc gia và autonomous system.", "meta-2011-doppler-internet-radar"),
 (2011, "3. Quy mô lớn", "HPHPi nhanh hơn: dùng chung parse tree giữa sandbox, AST node chuyên biệt, type prediction, unit test chạy ở server mode; bench.php 72,33 xuống 33,5 giây.", "meta-2011-hphpi-faster"),
 (2012, "3. Quy mô lớn", "Mobile Timeline một codebase HTML5 cho web và app: adaptive hardware acceleration theo viewport, ảnh đúng kích thước do CDN resize theo URL.", "meta-2012-mobile-timeline"),
 (2012, "3. Quy mô lớn", "Site Integrity chống fake account, self-XSS rồi browser extension độc hại bằng automation giám sát tín hiệu tiêu cực của user.", "meta-2012-fighting-spam"),
 (2012, "3. Quy mô lớn", "DMARC: publish record đầu tiên, dùng aggregate report để sửa DKIM/SPF, áp policy chặn theo phần trăm traffic.", "meta-2012-dmarc"),
 (2012, "3. Quy mô lớn", "Messenger for Windows: thin client tải UI HTML/JavaScript từ server, một kết nối MQTT luôn mở, cập nhật nền bằng Omaha.", "meta-2012-messenger-for-windows"),
 (2012, "3. Quy mô lớn", "Place search toàn cầu: index bốn cấp polygon cộng ba chữ cái đầu của tên; timeline map chia chunk ID cho nhiều server fetch và kiểm privacy.", "meta-2012-location-api"),
 (2012, "3. Quy mô lớn", "Color profile sRGB rút từ 3 KB xuống 524 byte để gắn vào mọi ảnh kể cả thumbnail.", "meta-2012-improving-photos"),
 (2012, "3. Quy mô lớn", "World IPv6 Launch: Layer 3 DSR bằng IP-in-IP, bản IPv6 cần IP6-in-IP6 và patch kernel; IPv6 tới tận server terminate kết nối.", "meta-2012-ipv6-launch-network"),
 (2012, "3. Quy mô lớn", "Mercury project viết lại client chat/messages: module system kiểu CommonJS, coverage trên 85%, dữ liệu thuần qua continuation.", "meta-2012-mercury-messages-reliability"),
 (2012, "3. Quy mô lớn", "Facebook for iOS viết lại từ HTML5 sang native: việc nặng rời main thread, module và dependency injection dùng chung code Messenger, fallback renderer.", "meta-2012-rebuilding-ios-app"),
 (2012, "3. Quy mô lớn", "App mobile chuyển sang release theo lịch 4–8 tuần, sau khi cắt chỉ nhận fix có mục tiêu.", "meta-2012-timed-mobile-releases"),
 (2012, "3. Quy mô lớn", "Gợi ý App Center: aggregator-leaf trên shard, latent feature từ matrix factorization, cập nhật index và feature theo thời gian thực.", "meta-2012-app-center-recommendation"),
 (2012, "3. Quy mô lớn", "JavaScript SDK: guard bọc mọi entry point để báo lỗi từ site bên thứ ba, tách lỗi do callback của caller.", "meta-2012-js-sdk-error-handling"),
 (2012, "3. Quy mô lớn", "JavaScript SDK transpile ES5 sang ES3 qua hàm ES5 và method cache, không sửa runtime dùng chung bằng polyfill.", "meta-2012-js-sdk-polyfills")],
 " Đợt 70 đi tiếp priority 3 sang 2011–2012, giai đoạn Facebook chuyển lên mobile và client. Đo network từ phía user [[meta-2011-doppler-internet-radar]] và đưa IPv6 vào cluster L3 [[meta-2012-ipv6-launch-network]]; tool cho developer PHP [[meta-2011-hphpi-faster]]; client mới ngoài trang web: plugin video calling [[meta-2011-video-calling]], app desktop [[meta-2012-messenger-for-windows]], viết lại chat [[meta-2012-mercury-messages-reliability]]; mobile từ HTML5 [[meta-2012-mobile-timeline]] sang native [[meta-2012-rebuilding-ios-app]] cùng release theo lịch [[meta-2012-timed-mobile-releases]]; ảnh [[meta-2012-improving-photos]]; search và gợi ý [[meta-2012-location-api]] [[meta-2012-app-center-recommendation]]; SDK chạy trên site bên thứ ba [[meta-2012-js-sdk-error-handling]] [[meta-2012-js-sdk-polyfills]]; chống spam và phishing [[meta-2012-fighting-spam]] [[meta-2012-dmarc]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 71 (2026-11-15): luồng timeline theo công ty, Meta đợt 13: 16 bài priority 3 kế tiếp (12/2012–2014) qua đọc intro; không có công ty mới
for k, add, story in [
 ("meta", [
 (2012, "3. Quy mô lớn", "Messenger for Firefox: WebSocket tới chat server chạy MQTT, Shared Worker fetch và sync state cho mọi panel.", "meta-2012-messenger-for-firefox"),
 (2012, "3. Quy mô lớn", "JavaScript SDK tải bằng Friendly iFrame để không chặn `window.onload` của site nhúng.", "meta-2012-js-sdk-async-loading"),
 (2012, "3. Quy mô lớn", "Facebook for Android sang native: giảm GC trên đường cuộn, event bus không reflection, bitmap ở native heap, recycler riêng.", "meta-2012-rebuilding-android-app"),
 (2013, "3. Quy mô lớn", "Backup MySQL ba stage (RBU trong rack, Hadoop, region khác), restore liên tục để kiểm, điểm alert tăng luỹ thừa theo tuổi.", "meta-2013-mysql-automated-backups"),
 (2013, "3. Quy mô lớn", "Graph Search beta: search có cấu trúc bằng tiêu đề trang, substring parser, gom ba hệ search về Unicorn, privacy check trên mọi cạnh.", "meta-2013-graph-search-beta"),
 (2013, "3. Quy mô lớn", "Like Box viết lại: CSS inline, một JavaScript tải không chặn; first paint 2,1 xuống 0,3 giây.", "meta-2013-like-box-plugin"),
 (2013, "3. Quy mô lớn", "Patch Dalvik: nhiều dex inject vào class loader, JNI thay buffer LinearAlloc 5 MB lúc khởi động, kiểm trên 70 model.", "meta-2013-dalvik-patch-android"),
 (2013, "3. Quy mô lớn", "Ranking Graph Search trên Unicorn: vertical theo loại entity, top aggregator, weak-and/strong-or, result set scoring, blending.", "meta-2013-graph-search-ranking"),
 (2013, "3. Quy mô lớn", "LinkBench: benchmark dựng từ trace workload MySQL của social graph để so database thay thế.", "meta-2013-linkbench"),
 (2013, "3. Quy mô lớn", "Giao diện ngôn ngữ tự nhiên của Graph Search: weighted context-free grammar, n-gram entity detection, top K parse tree.", "meta-2013-graph-search-natural-language"),
 (2013, "3. Quy mô lớn", "Buck thay Ant cho Android: module khai báo rẻ, build 3 phút 40 giây xuống 1 phút 30 giây.", "meta-2013-buck-android-build"),
 (2013, "3. Quy mô lớn", "Watchman: service theo dõi filesystem cho build incremental; build time p50 giảm 60%.", "meta-2013-watchman"),
 (2013, "3. Quy mô lớn", "Posts search: hơn 1.000 tỉ post, index dựng từ HBase bằng MapReduce, cập nhật qua Wormhole, phần lớn index trên flash.", "meta-2013-posts-search"),
 (2013, "3. Quy mô lớn", "Messenger nhanh hơn: sửa bytecode để dependency injection không chậm 30%, test startup trên thiết bị thật mỗi diff.", "meta-2013-faster-messenger"),
 (2014, "3. Quy mô lớn", "Monorepo sang Mercurial: status qua Watchman, remotefilelog lấy nội dung file qua memcache; clone/pull nhanh gấp 10.", "meta-2014-scaling-mercurial"),
 (2014, "3. Quy mô lớn", "Crash corruption Core Data do SSL ghi vào file descriptor đã cấp lại; honeypot file và hook `write`; crash rate iOS giảm một nửa.", "meta-2014-ios-file-corruption")],
 " Đợt 71 đi tiếp priority 3 sang 12/2012–2014. Client: Firefox [[meta-2012-messenger-for-firefox]], SDK nhúng [[meta-2012-js-sdk-async-loading]] [[meta-2013-like-box-plugin]], Android native [[meta-2012-rebuilding-android-app]] kéo theo patch Dalvik [[meta-2013-dalvik-patch-android]], tốc độ Messenger [[meta-2013-faster-messenger]] và một bug corruption trên iOS [[meta-2014-ios-file-corruption]]; tool cho engineer: Buck [[meta-2013-buck-android-build]], Watchman [[meta-2013-watchman]], Mercurial cho monorepo [[meta-2014-scaling-mercurial]]; series Graph Search [[meta-2013-graph-search-beta]] [[meta-2013-graph-search-ranking]] [[meta-2013-graph-search-natural-language]] [[meta-2013-posts-search]]; MySQL: backup tự động [[meta-2013-mysql-automated-backups]] và benchmark từ workload thật [[meta-2013-linkbench]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 72 (2026-11-23): luồng timeline theo công ty, Meta đợt 14: 16 bài priority 3 kế tiếp (10/2014–7/2015) qua đọc intro; không có công ty mới
for k, add, story in [
 ("meta", [
 (2014, "3. Quy mô lớn", "Chef cho hàng trăm nghìn server: cookbook nhận cả file config dạng hash, quản lý cả file idempotent; Grocery Delivery sync Chef server từ repo.", "meta-2014-configuration-management-chef"),
 (2014, "3. Quy mô lớn", "News Feed iOS bỏ Core Data: model immutable, lưu denormalized theo phần app, consistency opt-in chạy nền; nhanh hơn khoảng 50% theo tiêu đề bài.", "meta-2014-news-feed-ios-faster"),
 (2014, "3. Quy mô lớn", "Flow: static type checker cho JavaScript, suy kiểu không cần annotation, check incremental qua persistent server.", "meta-2014-flow-type-checker"),
 (2015, "3. Quy mô lớn", "FBOSS trên switch Wedge: bộ ứng dụng trên Linux, điều khiển qua thrift API thay CLI, chỉ L3/ECMP/BGP.", "meta-2015-fboss-wedge"),
 (2015, "3. Quy mô lớn", "Reader ORC/DWRF mới cho Presto: đọc theo cột, predicate pushdown, lazy read; nhanh 2–4x so với reader cũ.", "meta-2015-presto-orc"),
 (2015, "3. Quy mô lớn", "Augmented Traffic Control: Wi-Fi có shaping theo profile 2G/3G/LTE, có API cho test tự động; thay dự án dựng network 2G thật.", "meta-2015-augmented-traffic-control"),
 (2015, "3. Quy mô lớn", "Year Class và Connection Class: gom máy Android và chất lượng network thành vài class cho analytics và code.", "meta-2015-android-device-network-classes"),
 (2015, "3. Quy mô lớn", "React Native: React chạy trong JavaScriptCore, render component native, message bất đồng bộ batch theo frame.", "meta-2015-react-native"),
 (2015, "3. Quy mô lớn", "CT-Scan: thí nghiệm hiệu năng mobile cho diff chưa commit, continuous experiment mỗi N diff, rồi chạy lại có profile từng diff trong khoảng.", "meta-2015-ct-scan-mobile-performance"),
 (2015, "3. Quy mô lớn", "Đo browser cache facebook.com: 25,5% request miss, cache desktop p50 không quá 47 giờ tuổi; release hai lần/ngày không phải nguyên nhân.", "meta-2015-web-cache-efficiency"),
 (2015, "3. Quy mô lớn", "osquery: daemon log diff query theo lịch, pub/sub event trong máy lưu ở RocksDB nhúng, tự expire khi query.", "meta-2015-rocksdb-osquery"),
 (2015, "3. Quy mô lớn", "Collaborative filtering trên Giraph cho 100 tỉ rating: quay phần item quanh vòng worker, top-K bằng ball tree.", "meta-2015-collaborative-filtering-giraph"),
 (2015, "3. Quy mô lớn", "Moments: client sở hữu data model, server lưu blob không kiểu, optimistic update mặc định, logic chung bằng C++.", "meta-2015-moments-client-data-model"),
 (2015, "3. Quy mô lớn", "Scroll News Feed iOS: app tự lấy backtrace main thread bằng signal khi đang scroll, trên build nội bộ.", "meta-2015-ios-scroll-performance"),
 (2015, "3. Quy mô lớn", "Sigma đổi FXL sang Haskell: Haxl tự batch data fetch, hot-swap code, allocation limit; hơn 1 triệu request/giây.", "meta-2015-sigma-haskell"),
 (2015, "3. Quy mô lớn", "Linux IPv6: routing cache /128 chỉ tạo khi có PMTU khác, route gateway riêng mỗi CPU; GC dọn 500 thay vì 200K entry.", "meta-2015-linux-ipv6-routing-cache")],
 " Đợt 72 đi tiếp priority 3 sang 10/2014–7/2015. Client: model layer iOS mới [[meta-2014-news-feed-ios-faster]], React Native [[meta-2015-react-native]], data model do client sở hữu của Moments [[meta-2015-moments-client-data-model]], phân loại máy và network [[meta-2015-android-device-network-classes]], đo browser cache [[meta-2015-web-cache-efficiency]]; đo và chặn regression hiệu năng: CT-Scan [[meta-2015-ct-scan-mobile-performance]], profile scroll trên máy [[meta-2015-ios-scroll-performance]], network mô phỏng [[meta-2015-augmented-traffic-control]]; ngôn ngữ: Flow [[meta-2014-flow-type-checker]] và Haskell cho Sigma [[meta-2015-sigma-haskell]]; hạ tầng: Chef [[meta-2014-configuration-management-chef]], FBOSS/Wedge [[meta-2015-fboss-wedge]], routing cache IPv6 trong kernel [[meta-2015-linux-ipv6-routing-cache]], osquery trên RocksDB [[meta-2015-rocksdb-osquery]]; dữ liệu và ML: reader ORC của Presto [[meta-2015-presto-orc]], collaborative filtering trên Giraph [[meta-2015-collaborative-filtering-giraph]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 73 (2026-11-24): luồng timeline theo công ty, Meta đợt 15: 16 bài priority 3 kế tiếp (7/2015–3/2016) qua đọc intro; không có công ty mới
for k, add, story in [
 ("meta", [
  (2015, "3. Quy mô lớn", "App Android chuyển từ JSON sang FlatBuffers và Flat Models: UI đọc thẳng storage; load story từ disk cache 35 ms → 4 ms.", "meta-2015-flatbuffers-android"),
  (2015, "3. Quy mô lớn", "Framework render của Place Tips: client khai báo style template nó hỗ trợ, server chỉ trả card dùng các style đó.", "meta-2015-place-tips-server-rendering"),
  (2015, "3. Quy mô lớn", "Giảm FOOM trên iOS: đếm OOM bằng loại trừ, chuyển sang WKWebView, memory vào CT-Scan và allocation tracker trong app.", "meta-2015-ios-fooms"),
  (2012, "3. Quy mô lớn", "GraphQL cho app native: client khai báo field, API không version; 2015 phục vụ gần 1.000 version app.", "meta-2015-graphql"),
  (2015, "3. Quy mô lớn", "Ads Manager, app React Native cross-platform đầu tiên: khoảng 85% code chung, repo iOS là source of truth sync sang repo Android.", "meta-2015-react-native-android"),
  (2015, "3. Quy mô lớn", "360 video: equirectangular → cube map ít hơn 25% pixel, distributed encoding trên tier máy riêng.", "meta-2015-360-video-cube-map"),
  (2015, "3. Quy mô lớn", "Telemetry hiệu năng Android: bytecode rewriter chèn trace lúc build, nối async qua thread, lock-free ring buffer.", "meta-2015-android-performance-instrumentation"),
  (2015, "3. Quy mô lớn", "Wedge/FBOSS lên vài nghìn switch: update tuần qua canary và Warm Boot, bỏ circular dependency, giới hạn traffic lên CPU switch.", "meta-2015-wedge-fboss-operations"),
  (2015, "3. Quy mô lớn", "Cold start iOS: rút dependency của feed request, UDP priming, fetch story 1+1+X, hoãn việc không gấp; nhanh hơn nhiều giây.", "meta-2015-ios-start-time"),
  (2015, "3. Quy mô lớn", "Live video: edge và origin cache với request coalescing cho triệu người xem; RTMP push chunk nhỏ, latency 2–3 giây.", "meta-2015-live-video-broadcasting"),
  (2015, "3. Quy mô lớn", "Video web từ Flash sang HTML5: so log hai player, mở dần theo browser/version.", "meta-2015-html5-video"),
  (2016, "3. Quy mô lớn", "Friends Day: load test pipeline sinh hàng trăm triệu video, chạy trên hạ tầng dùng chung có blocklist và throttle, rollout so le theo giờ thấp điểm.", "meta-2016-friendsday-videos"),
  (2016, "3. Quy mô lớn", "Facebook Lite: thin client là VM, product code và layout ở server, một connection TLS nén theo session; APK dưới 1 MB.", "meta-2016-facebook-lite"),
  (2016, "3. Quy mô lớn", "Web server Xeon-D một socket 65 W (Mono Lake, Yosemite): gấp đôi CPU mỗi rack trong cùng ngân sách 11 kW.", "meta-2016-front-end-server-mono-lake"),
  (2016, "3. Quy mô lớn", "Dragon: graph query engine trên TAO, index một phần trong RocksDB, đặt bạn bè cùng cluster trên một host; query 1–2 ms.", "meta-2016-dragon-graph-query"),
  (2016, "3. Quy mô lớn", "Startup React Native nhanh gấp đôi: test CT-Scan không được regress, lazy require, bỏ gom call qua bridge.", "meta-2016-react-native-performance")],
 " Đợt 73 đi tiếp priority 3 sang 7/2015–3/2016. Client và API: GraphQL [[meta-2015-graphql]], FlatBuffers trên Android [[meta-2015-flatbuffers-android]], server-driven UI của Place Tips [[meta-2015-place-tips-server-rendering]] và Facebook Lite [[meta-2016-facebook-lite]], React Native cross-platform [[meta-2015-react-native-android]] rồi tối ưu startup [[meta-2016-react-native-performance]], cold start iOS [[meta-2015-ios-start-time]], FOOM trên iOS [[meta-2015-ios-fooms]], telemetry Android [[meta-2015-android-performance-instrumentation]], HTML5 video [[meta-2015-html5-video]]; video: 360 [[meta-2015-360-video-cube-map]], live cho triệu người xem [[meta-2015-live-video-broadcasting]], Friends Day [[meta-2016-friendsday-videos]]; hạ tầng: vận hành Wedge/FBOSS [[meta-2015-wedge-fboss-operations]], web server một socket [[meta-2016-front-end-server-mono-lake]]; dữ liệu: graph query engine Dragon [[meta-2016-dragon-graph-query]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 74 (2026-11-27): luồng timeline theo công ty, Meta đợt 16: 16 bài priority 3 kế tiếp (8/2015–10/2016) qua đọc intro; không có công ty mới
for k, add, story in [
 ("meta", [
  (2015, "3. Quy mô lớn", "Parse SDK open source: API nội bộ dựa trên `Task` của Bolts; tách object instance, state, controller để thêm tính năng không breaking change.", "meta-2015-parse-sdk-architecture"),
  (2016, "3. Quy mô lớn", "OpenBMC thêm storage Lightning: một BMC software cho switch, server và storage, thay tool độc quyền của từng hãng.", "meta-2016-openbmc"),
  (2016, "3. Quy mô lớn", "6-pack chạy FBOSS như tập Wedge nối bằng BGP; test lab gây lỗi, route programming 300 s còn khoảng 5 s, reroute trong 2 ms.", "meta-2016-wedge-100-6-pack-testing"),
  (2016, "3. Quy mô lớn", "App iOS tự dò retain cycle trên internal build, gom theo cycle tối thiểu, giao task qua blame; open source ba tool memory.", "meta-2016-ios-memory-leak-detection"),
  (2016, "3. Quy mô lớn", "Remodel: sinh immutable value model Objective-C từ schema, có plugin builder/coding và algebraic data type.", "meta-2016-remodel-ios-models"),
  (2016, "3. Quy mô lớn", "Safety Check: BFS trên social graph qua async tier, rate limit theo QPS, shadow launch mỗi 12 giờ, tool kích hoạt cho nhiều múi giờ.", "meta-2016-safety-check-deployment"),
  (2016, "3. Quy mô lớn", "Post nhiều ngôn ngữ: mỗi bản dịch là TAO object riêng, server chọn bản theo ngôn ngữ người xem lúc tải feed.", "meta-2016-multilingual-posts"),
  (2016, "3. Quy mô lớn", "Aggregate Maintenance Handlers và Dapper mở rộng FBAR lên maintenance cả rack: preflight check capacity rồi disable hàng loạt.", "meta-2016-rack-maintenance-automation"),
  (2016, "3. Quy mô lớn", "Lab thiết bị ở Prineville: khoảng 60 rack EMI, 32 điện thoại mỗi rack, Chef quản lý máy cho test hiệu năng của CT-Scan.", "meta-2016-mobile-device-lab"),
  (2016, "3. Quy mô lớn", "Robotron (FBNet từ 2008): quản lý network top-down, từ thiết kế sinh config theo vendor, deploy theo phase và monitor.", "meta-2016-robotron"),
  (2016, "3. Quy mô lớn", "BrowserLab: khử nhiễu bằng proxy record/replay và random deterministic, bắt regression web 20 ms, tự bisect và chặn push.", "meta-2016-browserlab"),
  (2016, "3. Quy mô lớn", "SSH vào production qua bastion bằng certificate do CA ký, principal theo security domain, accounting qua syslog vào Hive.", "meta-2016-ssh-certificates"),
  (2016, "3. Quy mô lớn", "dhcplb đứng sau anycast VIP chia đều DHCP cho KEA (ECMP dồn tải về server gần nhất), thêm A/B RC/STABLE cho bản KEA mới.", "meta-2016-dhcplb-load-balancer"),
  (2013, "3. Quy mô lớn", "HHVM JIT chuyển từ tracelet sang multi-gear có profile-guided optimization (làm từ hè 2013, rollout theo nấc 2014–2015), tính đến 2016 giảm khoảng 15% CPU.", "meta-2016-hhvm-jit-redesign"),
  (2016, "3. Quy mô lớn", "Yarn thay npm client: lockfile, install deterministic, global cache offline; install vài project từ vài phút xuống vài giây.", "meta-2016-yarn"),
  (2016, "3. Quy mô lớn", "News Feed mobile rank lại story trên client từ pool cache + server, ưu tiên story đã tải xong media.", "meta-2016-client-side-feed-ranking")],
 " Đợt 74 đi tiếp priority 3 sang 8/2015–10/2016. Client: kiến trúc Parse SDK [[meta-2015-parse-sdk-architecture]], dò retain cycle trên iOS [[meta-2016-ios-memory-leak-detection]], immutable model sinh từ schema [[meta-2016-remodel-ios-models]], rank feed trên client [[meta-2016-client-side-feed-ranking]], post nhiều ngôn ngữ [[meta-2016-multilingual-posts]]; test và build: lab điện thoại ở Prineville [[meta-2016-mobile-device-lab]], BrowserLab cho web [[meta-2016-browserlab]], Yarn [[meta-2016-yarn]]; runtime: HHVM JIT dựa trên profile [[meta-2016-hhvm-jit-redesign]]; vận hành: maintenance cả rack [[meta-2016-rack-maintenance-automation]], Safety Check theo sự kiện [[meta-2016-safety-check-deployment]], SSH bằng certificate [[meta-2016-ssh-certificates]]; hạ tầng: OpenBMC cho mọi hardware [[meta-2016-openbmc]], test 6-pack/Wedge 100 trong network [[meta-2016-wedge-100-6-pack-testing]], Robotron [[meta-2016-robotron]], dhcplb [[meta-2016-dhcplb-load-balancer]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 75 (2026-11-30): luồng timeline theo công ty, Meta đợt 17: 16 bài priority 3 kế tiếp (10/2016–8/2017) qua đọc intro; không có công ty mới
for k, add, story in [
 ("meta", [
  (2016, "3. Quy mô lớn", "Wedge 100, top-of-rack switch 100G thế hệ hai, chạy cùng FBOSS với Wedge 40; việc khó nhất là config và provisioning hai thế hệ song song.", "meta-2016-wedge-100-production"),
  (2016, "3. Quy mô lớn", "Benchmark Giraph với GraphX: Giraph xử lý graph lớn hơn ít nhất 50 lần, tốn ít machine hour hơn; GraphX dễ viết hơn nhờ SQL và REPL.", "meta-2016-graph-processing-comparison"),
  (2016, "3. Quy mô lớn", "Components for Android: UI declarative kiểu React, layout ở background thread, view phẳng, mount dần và recycle từng component cho News Feed.", "meta-2016-components-for-android"),
  (2016, "3. Quy mô lớn", "Keyframes export animation After Effects thành JSON vector tối thiểu, render native trên iOS và Android cho Reactions.", "meta-2016-keyframes-animations"),
  (2015, "3. Quy mô lớn", "Cluster IPv6-only phục vụ được user IPv4: L4LB bọc IPv4 trong tunnel IPv6, L7LB decapsulate bằng kernel module riêng rồi trả thẳng client bằng DSR.", "meta-2017-ipv6-only-legacy-support"),
  (2017, "3. Quy mô lớn", "Cùng Chrome và Firefox bỏ revalidation thừa lúc reload (Chrome đổi nút reload, Firefox thêm cache-control: immutable), cắt 60% request static resource tới server.", "meta-2017-browser-cache-revalidation"),
  (2017, "3. Quy mô lớn", "Zero protocol: crypto 0-RTT của QUIC chạy trên TCP cho mobile app, giảm 41% thời gian dựng connection ở p75 so với TLS 1.2.", "meta-2017-zero-protocol"),
  (2017, "3. Quy mô lớn", "Pipeline train N-gram language model chuyển từ Hive sang Spark RDD với progressive sharding chống data skew, train được trên data gấp 15 lần.", "meta-2017-spark-language-model-training"),
  (2017, "3. Quy mô lớn", "Nâng fabric lên 100G bằng single-mode fiber và spec transceiver CWDM4-OCP nới tầm, dải nhiệt; đóng góp cho Open Compute Project.", "meta-2017-100g-optical-connections"),
  (2017, "3. Quy mô lớn", "HALO gom dữ liệu phần cứng cả fleet, alert bằng anomaly detection và Systemic Issue Detection, đưa phát hiện vào thiết kế phần cứng mới.", "meta-2017-halo-hardware-analytics"),
  (2015, "3. Quy mô lớn", "FAIR bắt đầu xây Faiss, thư viện similarity search cho hàng tỉ vector có bản GPU; open source năm 2017.", "meta-2017-faiss-similarity-search"),
  (2017, "3. Quy mô lớn", "Relay Modern: compiler lưu sẵn query GraphQL static trên server, mutation tường minh, cache có garbage collection; Marketplace chuyển dần sang.", "meta-2017-relay-modern"),
  (2017, "3. Quy mô lớn", "Express Backbone tách traffic giữa data center khỏi backbone cũ: bốn plane, MPLS segment routing, controller traffic engineering tập trung cộng Open/R và LSP agent failover cục bộ.", "meta-2017-express-backbone"),
  (2017, "3. Quy mô lớn", "One World quản lý hàng chục nghìn thiết bị, emulator, browser sau một API, giữ nguyên adb qua TCP tunnel; chạy hơn 1 triệu job test mỗi ngày.", "meta-2017-one-world-test-resources"),
  (2017, "3. Quy mô lớn", "Jupiter: job-matching service theo capability cho CI Sandcastle và One World; worker tự xin job, shard không leader, không tự lưu job.", "meta-2017-jupiter-job-matching"),
  (2013, "3. Quy mô lớn", "Bắt đầu làm Edge Fabric: controller ở mỗi PoP dự báo utilization interface egress và inject BGP override để dời traffic, vì BGP không biết capacity và performance.", "meta-2017-edge-fabric")],
 " Đợt 75 đi tiếp priority 3 sang 10/2016–8/2017. Client: Components for Android [[meta-2016-components-for-android]], Keyframes cho animation Reactions [[meta-2016-keyframes-animations]], Relay Modern với static query [[meta-2017-relay-modern]], bớt revalidation của browser cache [[meta-2017-browser-cache-revalidation]], Zero protocol 0-RTT trên mobile [[meta-2017-zero-protocol]]; network: Wedge 100 trong production [[meta-2016-wedge-100-production]], optics 100G [[meta-2017-100g-optical-connections]], IPv6-only với legacy IPv4 [[meta-2017-ipv6-only-legacy-support]], Express Backbone [[meta-2017-express-backbone]], Edge Fabric [[meta-2017-edge-fabric]]; dữ liệu và ML: so sánh hệ graph processing [[meta-2016-graph-processing-comparison]], Spark cho language model [[meta-2017-spark-language-model-training]], Faiss [[meta-2017-faiss-similarity-search]]; vận hành và test: HALO [[meta-2017-halo-hardware-analytics]], One World [[meta-2017-one-world-test-resources]], Jupiter [[meta-2017-jupiter-job-matching]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 76 (2026-12-08): luồng timeline theo công ty, Meta đợt 18: 16 bài priority 3 kế tiếp (8/2017–7/2019) qua đọc intro; không có công ty mới
for k, add, story in [
 ("meta", [
  (2017, "3. Quy mô lớn", "FCR: service Thrift chạy lệnh trên hàng chục nghìn network device, giấu khác biệt vendor, có device database riêng và bulk_run song song; nền của active monitoring trong Robotron.", "meta-2017-fcr-command-runner"),
  (2016, "3. Quy mô lớn", "facebook.com chuyển từ ba push mỗi ngày bằng cherry-pick sang push từ master mỗi vài giờ; 4/2017 toàn bộ web server chạy code từ master.", "meta-2017-rapid-release"),
  (2017, "3. Quy mô lớn", "React 16 viết lại phần lõi giữ nguyên API: code mới nằm sau feature flag, dùng bộ test Jest làm tiêu chí parity, rollout từ messenger.com tới toàn site.", "meta-2017-react-16-rewrite"),
  (2017, "3. Quy mô lớn", "Buck biên dịch Java nhanh hơn: bỏ qua class không dùng, rule pipelining, source-only stub generation; build Instagram nhanh hơn 30%.", "meta-2017-buck-android-compilation"),
  (2017, "3. Quy mô lớn", "Chuẩn bị Facebook Live cho đêm giao thừa: ước lượng broadcast đồng thời tại đỉnh, gộp segment ghi 10 giây thành 20 giây, load test bằng shadow traffic; test 12/2017 lộ ca health check many-to-many.", "meta-2018-global-events-production-engineers"),
  (2018, "3. Quy mô lớn", "Profilo: thư viện tracing hiệu năng mobile cho production, cấu hình từ xa, stack unwinder riêng; root cause regression cold start từ nhiều tháng xuống dưới một giờ.", "meta-2018-profilo"),
  (2018, "3. Quy mô lớn", "BOLT sắp lại code layout của binary đã link theo profile từ perf; giảm CPU 2–15%, HHVM nhanh hơn tới 8%.", "meta-2018-bolt"),
  (2018, "3. Quy mô lớn", "XAR thay PAR: file squashfs tự mount qua FUSE và unmount khi idle, không giải nén, start nhanh hơn cho tool Python/Node phân phối khắp fleet.", "meta-2018-xars"),
  (2018, "3. Quy mô lớn", "SapFix sinh bản vá cho crash do Sapienz tìm ra (revert, template, mutation), tự kiểm rồi gửi người duyệt; không tự deploy.", "meta-2018-sapfix-sapienz"),
  (2018, "3. Quy mô lớn", "MobileLab bắt regression mobile nhỏ tới 1% bằng framework A/A, khoá tần số CPU, proxy record/replay, tmpfs; false positive giảm 75% và tự bisect ra commit.", "meta-2018-mobilelab"),
  (2018, "3. Quy mô lớn", "Zstandard sau khi thay zlib: multithread, long range mode, dictionary compression, managed compression dùng chung cho hàng trăm use case (ratio tốt hơn trung bình 50%).", "meta-2018-zstandard-5-ways"),
  (2018, "3. Quy mô lớn", "Pilot DNS over TLS với Cloudflare giữa resolver và authoritative name server; p99 ngang UDP nhờ tái dùng kết nối và session resumption.", "meta-2018-dns-over-tls"),
  (2019, "3. Quy mô lớn", "Hardware chuyên dụng: Zion (training, tách memory/compute/network), Kings Canyon (inference ASIC), Mount Shasta (video transcoding ASIC), Glow compiler vendor-agnostic.", "meta-2019-application-specific-hardware"),
  (2019, "3. Quy mô lớn", "OAM, form factor mezzanine chung cho accelerator module (12 V/48 V, tới tám link x16), thay PCIe CEM; đóng góp cho OCP.", "meta-2019-accelerator-modules"),
  (2019, "3. Quy mô lớn", "OIL+VCache: DAG cấu hình I/O theo từng file trên nhiều storage, read chờ thay vì báo lỗi quá end-of-file, distributed virtual memory làm cache layer.", "meta-2019-oil-vcache"),
  (2019, "3. Quy mô lớn", "Hermes: JavaScript engine cho React Native, bytecode biên dịch trước, không JIT, GC riêng; tối ưu TTI, kích thước app và memory.", "meta-2019-hermes")],
 " Đợt 76 đi tiếp priority 3 sang 8/2017–7/2019. Release và build: push từ master [[meta-2017-rapid-release]], Buck [[meta-2017-buck-android-compilation]], React 16 sau feature flag [[meta-2017-react-16-rewrite]]; hiệu năng client: Profilo [[meta-2018-profilo]], MobileLab [[meta-2018-mobilelab]], Hermes [[meta-2019-hermes]]; tối ưu và đóng gói: BOLT [[meta-2018-bolt]], XAR [[meta-2018-xars]], Zstandard [[meta-2018-zstandard-5-ways]]; tự động hoá: FCR cho network device [[meta-2017-fcr-command-runner]], SapFix [[meta-2018-sapfix-sapienz]]; vận hành: Facebook Live đêm giao thừa [[meta-2018-global-events-production-engineers]], DNS over TLS [[meta-2018-dns-over-tls]]; phần cứng và storage: hardware cho AI và transcoding [[meta-2019-application-specific-hardware]], OAM [[meta-2019-accelerator-modules]], OIL+VCache [[meta-2019-oil-vcache]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 77 (2026-12-09): luồng timeline theo công ty, Meta đợt 19: 16 bài priority 3 kế tiếp (9/2017–10/2021) qua đọc intro; không có công ty mới
for k, add, story in [
 ("meta", [
  (2017, "3. Quy mô lớn", "Infer: phân tích inter-procedural bằng summary tính độc lập call site; trên OpenSSL capture 5 phút, phân tích đủ 22 phút, còn incremental chỉ 41 giây, nên gắn được vào code review.", "meta-2017-finding-inter-procedural-bugs-at-scale-w"),
  (2019, "3. Quy mô lớn", "Cùng Mozilla và Chrome sửa web platform: isInputPending, đo bằng retired instruction counts, Self-Profiling API và BinAST để bỏ parse hàm không chạy.", "meta-2019-browser-contributions"),
  (2019, "3. Quy mô lớn", "Zoncolan: static analysis source→sink trên hơn 100 triệu dòng Hack, chạy trên mọi diff, toàn codebase dưới 30 phút; 2018 giúp triage hơn 1.100 issue mức significant.", "meta-2019-zoncolan"),
  (2019, "3. Quy mô lớn", "Off-Facebook Activity: ngắt liên kết thay vì xoá, vì data warehouse không sửa từng dòng; thay UID bằng SID rồi xoá mapping trong 48 giờ, MID cho đo lường, ASID kèm noise cho Login.", "meta-2019-off-facebook-activity"),
  (2019, "3. Quy mô lớn", "Đề xuất báo event chống fraud bằng partially blind signature thay cho tín hiệu thiết bị; browser/OS tạo nonce, blinding factor và gắn đích vào chữ ký.", "meta-2019-partially-blind-signatures"),
  (2019, "3. Quy mô lớn", "Delegated credentials cho TLS (cùng Cloudflare, Mozilla, IETF): server tự ký credential sống vài giờ bằng leaf certificate, bỏ phụ thuộc CA lúc cấp mới; cài trong Fizz.", "meta-2019-delegated-credentials"),
  (2019, "3. Quy mô lớn", "COPA trên QUIC cho Facebook Live Android: A/B test so với CUBIC, BBR; RTT P90 giảm 27%, goodput P50 tăng 16,3%; 10% user cuối retransmit nhiều, nghi network policing.", "meta-2019-copa"),
  (2019, "3. Quy mô lớn", "CCSM: contrast set mining liên tục cho crash, xử lý feature continuous bằng ANOVA không cần discretize; 60.000 crash report trong khoảng 8 phút, nhanh hơn 40 lần.", "meta-2019-ccsm"),
  (2020, "3. Quy mô lớn", "Pysa: taint analysis cho Python dựng trên Pyre và thuật toán Zoncolan; chạy trên diff Instagram trong khoảng một giờ, nửa đầu 2020 bắt 44% issue của security engineer; open source.", "meta-2020-pysa"),
  (2020, "3. Quy mô lớn", "Nemo: data discovery engine trên Unicorn, cá nhân hoá và hậu xếp hạng bằng GBDT; tỉ lệ tìm thành công tăng hơn 50% dù artifact gấp ba.", "meta-2020-nemo"),
  (2018, "3. Quy mô lớn", "Probabilistic flakiness score: đo mức flaky từng test từ kết quả CI bằng Bayesian inference; test xấu đi bị loại khỏi change-based testing.", "meta-2020-probabilistic-flakiness"),
  (2019, "3. Quy mô lớn", "Fix Fast: metric cost per developer, test trong IDE (signal sớm hơn 90%), loại bot noise, nút chuyển owner, multisect nhanh gấp ba, @NullSafe chặn land.", "meta-2021-fix-fast"),
  (2021, "3. Quy mô lớn", "Reverse debugging: Intel PT thu liên tục vào circular buffer, eBPF probe báo crash trong vài ms, LLDB dựng cây lời gọi để tua ngược crash production.", "meta-2021-reverse-debugging"),
  (2020, "3. Quy mô lớn", "Asicmon, Asimov, Atrace cho hàng trăm nghìn accelerator: metric trừu tượng, ngôn ngữ glue (onboard từ một tháng xuống dưới một tuần), trace từ xa; độ phủ metric từ 30% lên 75%.", "meta-2021-asicmon"),
  (2019, "3. Quy mô lớn", "Superpack nén code (Dex, ARM, Hermes) bằng kỹ thuật compiler cộng nén; trung bình nhỏ hơn Zip mặc định của Android hơn 20%; đánh đổi là update delta lớn hơn.", "meta-2021-superpack"),
  (2021, "3. Quy mô lớn", "Autonomous testing: integration test cho service Thrift với isolation bằng LD_PRELOAD và universal mock, fuzz tự sinh từ Thrift cộng request ghi lại; khoảng một phần ba service, hơn 1.000 bug.", "meta-2021-autonomous-testing")],
 " Đợt 77 đi tiếp priority 3 sang 2017–2021, phần lớn là công cụ nội bộ: phân tích tĩnh Infer [[meta-2017-finding-inter-procedural-bugs-at-scale-w]], Zoncolan [[meta-2019-zoncolan]] và Pysa [[meta-2020-pysa]]; test và regression với flakiness [[meta-2020-probabilistic-flakiness]], Fix Fast [[meta-2021-fix-fast]] và autonomous testing [[meta-2021-autonomous-testing]]; debug và hạ tầng accelerator với reverse debugging [[meta-2021-reverse-debugging]], Asicmon [[meta-2021-asicmon]]; privacy và security với Off-Facebook Activity [[meta-2019-off-facebook-activity]], blind signature [[meta-2019-partially-blind-signatures]], delegated credentials [[meta-2019-delegated-credentials]]; client và transport với browser [[meta-2019-browser-contributions]], COPA [[meta-2019-copa]], Superpack [[meta-2021-superpack]]; crash analysis [[meta-2019-ccsm]] và data discovery [[meta-2020-nemo]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 78 (2026-12-10): luồng timeline theo công ty, Meta đợt 20: 16 bài priority 3 kế tiếp (2020–2023) qua đọc intro; không có công ty mới
for k, add, story in [
 ("meta", [
  (2020, "3. Quy mô lớn", "Suggested Posts của Instagram: candidate generation bằng seed qua KNN (account embedding, co-occurrence), xếp hạng bằng value model log-linear, nguyên tắc feels like home ép nguồn bám Home Feed.", "meta-2020-how-instagram-suggests-new-content"),
  (2021, "3. Quy mô lớn", "Chọn feature cho model ads bằng linear programming: tối đa gain dưới ràng buộc capacity của từng service, có cả lựa chọn nén feature.", "meta-2021-linear-programming"),
  (2022, "3. Quy mô lớn", "Cloud gaming: edge site gần người chơi, GPU NVIDIA Ampere, encode bằng GPU, stream WebRTC/SRTP, tách biệt hoàn toàn khỏi core data infrastructure.", "meta-2022-cloud-gaming-infrastructure"),
  (2022, "3. Quy mô lớn", "Federated learning kèm differential privacy cho mobile: thiết bị học cục bộ, thêm noise trước khi cập nhật global model; developer speed chậm hơn ML tập trung vài bậc.", "meta-2022-federated-learning-differential-privacy"),
  (2022, "3. Quy mô lớn", "Thermal simulator dựa vật lý cho data hall, kiểm chứng bằng bão Texas 2/2021 với MAE 0,5 °F cho supply air temperature.", "meta-2022-thermal-simulation-data-centers"),
  (2019, "3. Quy mô lớn", "Dự án 0NPE: Nullsafe cho Java (type inference trên CFG, ba tier code, quick fix); Instagram Android từ 3% lên 90% code tuân thủ, NPE production giảm 27%.", "meta-2022-java-nullsafe"),
  (2022, "3. Quy mô lớn", "UPM biến SQL thành semantic tree dùng chung cho linter, type check theo user-defined type và column-level data lineage trên Presto, Spark, XStream.", "meta-2022-static-analysis-sql-queries"),
  (2022, "3. Quy mô lớn", "AV1 cho Reels: SVT-AV1 và dav1d, encode ABR hai giai đoạn hybrid hardware/software; iPhone tuần đầu giảm bit rate 12%.", "meta-2023-av1-reels"),
  (2023, "3. Quy mô lớn", "Short-lived certificate cho TLS ở edge: private key lộ tối đa 10 ngày, rotate mỗi ngày qua OffloadService, cấp cert sớm để CA không nằm trên critical path.", "meta-2023-short-lived-certificates"),
  (2023, "3. Quy mô lớn", "Schedule Jupyter notebook qua BentoOperator trong Dataswarm: container không network, đọc ghi dữ liệu qua custom cell trong suốt để giữ lineage và privacy.", "meta-2023-scheduling-jupyter-notebooks"),
  (2023, "3. Quy mô lớn", "Arcadia mô phỏng compute, memory, network của AI training cluster, workload synthesizer học từ production, làm source of truth chung của các team.", "meta-2023-arcadia-ai-simulator"),
  (2023, "3. Quy mô lớn", "SCARF phần một: workflow gỡ product với deletion roadmap tính từ dependency graph; asset có metric sử dụng thì chặn xoá tự động.", "meta-2023-automating-product-deprecation"),
  (2023, "3. Quy mô lớn", "SCARF phần hai: dead code subsystem trên augmented dependency graph (Glean cộng tín hiệu runtime), tự xoá hơn 100 triệu dòng trong hơn 370.000 change request sau năm năm.", "meta-2023-automating-dead-code-cleanup"),
  (2023, "3. Quy mô lớn", "SCARF phần ba: xoá loại dữ liệu không dùng sau thời gian chặn đọc ghi làm dry run; trong một năm qua 12,8 triệu loại dữ liệu ở 21 data system.", "meta-2023-automating-data-removal"),
  (2023, "3. Quy mô lớn", "Messenger bật E2EE mặc định: multi-device, web, tính năng viết lại và Labyrinth lưu lịch sử mã hoá trên server.", "meta-2023-end-to-end-security-messenger"),
  (2023, "3. Quy mô lớn", "HawkEye debug ML theo decision tree từ product tới snapshot, feature, lineage và dữ liệu train; tương quan real-time trước, feature ablation sau.", "meta-2023-hawkeye-ai-debugging")],
  ' Đợt 78 đi tiếp priority 3 sang 2020–2023. Ứng dụng ML: gợi ý bài của Instagram [[meta-2020-how-instagram-suggests-new-content]], chọn feature bằng linear programming [[meta-2021-linear-programming]], federated learning [[meta-2022-federated-learning-differential-privacy]], HawkEye debug model [[meta-2023-hawkeye-ai-debugging]], mô phỏng AI cluster [[meta-2023-arcadia-ai-simulator]]; dữ liệu và công cụ: UPM cho SQL [[meta-2022-static-analysis-sql-queries]], Nullsafe cho Java [[meta-2022-java-nullsafe]], notebook theo lịch [[meta-2023-scheduling-jupyter-notebooks]], SCARF dọn code và data [[meta-2023-automating-product-deprecation]] [[meta-2023-automating-dead-code-cleanup]] [[meta-2023-automating-data-removal]]; hạ tầng và bảo mật: cloud gaming [[meta-2022-cloud-gaming-infrastructure]], thermal simulation [[meta-2022-thermal-simulation-data-centers]], AV1 cho Reels [[meta-2023-av1-reels]], short-lived certificate [[meta-2023-short-lived-certificates]], E2EE Messenger [[meta-2023-end-to-end-security-messenger]].'),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 79 (2026-12-11): luồng timeline theo công ty, Meta đợt 21: 16 bài priority 3 kế tiếp (8/2023–11/2024) qua đọc intro; không có công ty mới
for k, add, story in [
 ("meta", [
  (2023, "3. Quy mô lớn", "Private Data Lookup (Private Set Intersection) kiểm password với danh sách breach mà server không thấy password; pre-process, shard theo vài byte đầu của hash và cắt ngắn hash để giảm latency và bandwidth.", "meta-2023-how-meta-is-improving-password-security"),
  (2023, "3. Quy mô lớn", "Chakra execution trace: graph chuẩn hoá của workload AI để replay và mô phỏng thay vì chạy full workload trên hàng nghìn GPU; làm cùng MLCommons, hạn chế là trace gắn với hệ thống đã thu.", "meta-2023-chakra-execution-traces-benchmarking-network-performance"),
  (2023, "3. Quy mô lớn", "Quest 2: team Native Assurance viết exploit cho lỗi ghi 8 byte tuỳ ý trong VR Runtime (chưa lên production), rút ra bài học đặt con trỏ hàm global read-only sau khởi tạo và chính sách SELinux cho app đặc quyền.", "meta-2023-meta-quest-2-defense-through-offense"),
  (2023, "3. Quy mô lớn", "Python 3.12: Immortal Objects, inline comprehension, eager asyncio task opt-in, benchmark mới và hook cho Cinder JIT, đưa dần Cinder vào upstream.", "meta-2023-python-312-meta-new-features"),
  (2024, "3. Quy mô lớn", "DotSlash: file text có digest thay executable theo platform, fetch và verify khi cần; file do CI sinh và tự land, chạy hàng trăm triệu lần mỗi ngày.", "meta-2024-dotslash-simplified-executable-deployment"),
  (2024, "3. Quy mô lớn", "SPTP: bỏ subscription và state của PTP unicast, 3 packet do client điều khiển; trên một time appliance giảm hơn 40% CPU, 70% memory, 50% network, độ chính xác không giảm.", "meta-2024-simple-precision-time-protocol-sptp-meta"),
  (2024, "3. Quy mô lớn", "Bandwidth estimation cho RTC: model ML nhận diện loại network và dự đoán congestion thay luật tune tay của GCC; tham số tune offline bằng simulation, A/B test giảm connection drop và video freeze.", "meta-2024-optimizing-rtc-bandwidth-estimation-machine-learning"),
  (2024, "3. Quy mô lớn", "Threads federate qua ActivityPub theo giai đoạn; quote post cài cả FEP-e232 và _misskey_quote vì chưa có spec chính thức.", "meta-2024-threads-has-entered-the-fediverse"),
  (2024, "3. Quy mô lớn", "Post-quantum cho TLS nội bộ: hybrid X25519 cộng Kyber trong Fizz, Kyber512 khi ClientHello vượt một packet; gặp race condition liboqs và handshake thrash khi resume, tăng khoảng 40% CPU.", "meta-2024-post-quantum-readiness-tls-pqr-meta"),
  (2024, "3. Quy mô lớn", "Bento chạy kernel Pyodide (WebAssembly) trong browser cho workload lite, không cần cấp phát remote compute; kernel bridge dùng chung Jupyter Protocol.", "meta-2024-serverless-jupyter-notebooks-bento-meta"),
  (2024, "3. Quy mô lớn", "MobileConfig (từ 2015) tái dùng cho Quest và Ray-Ban Meta: một service trung tâm, thin client cho microcontroller, chỉ sync khi sạc hoặc có Wi-Fi.", "meta-2024-mobileconfig-meta-mixed-reality-mr"),
  (2024, "3. Quy mô lớn", "PVF đo xác suất corruption ở tham số model làm output sai bằng fault injection (top-MLP DLRM 40% với 128 bit flip); Dr. DNA phát hiện SDC khi inference, trung bình 95%.", "meta-2024-parameter-vulnerability-factor-pvf-ai-silent"),
  (2024, "3. Quy mô lớn", "Animate của Meta AI: tối ưu model còn 8 solver step, sửa routing global thành theo region, rồi thêm exponential backoff khi retry không backoff gây cascade.", "meta-2024-how-meta-animates-ai-generated-images"),
  (2024, "3. Quy mô lớn", "RL offline trên simulator vật lý chọn setpoint airflow cooling (pilot từ 2021): giảm năng lượng supply fan 20% và nước 4% trung bình, nhiệt độ không vượt spec.", "meta-2024-simulator-based-reinforcement-learning-for-data"),
  (2024, "3. Quy mô lớn", "Cryptographic monitoring trong FBCrypto: aggregate count trong process rồi flush định kỳ, không sampling, flush ngẫu nhiên tránh spike; dùng phát hiện thuật toán yếu và theo dõi migration.", "meta-2024-how-meta-built-large-scale-cryptographic"),
  (2024, "3. Quy mô lớn", "Ads recommendation chuyển từ sparse feature thủ công sang event-based feature và sequence learning (transformer tuỳ biến, jagged tensor); theo bài 2–4% conversion nhiều hơn ở một số segment.", "meta-2024-sequence-learning-personalized-ads-recommendations")],
 " Đợt 79 đi tiếp priority 3 sang 2023–2024: bảo mật và mật mã với Private Data Lookup [[meta-2023-how-meta-is-improving-password-security]], post-quantum TLS [[meta-2024-post-quantum-readiness-tls-pqr-meta]], cryptographic monitoring [[meta-2024-how-meta-built-large-scale-cryptographic]] và exploit Quest 2 [[meta-2023-meta-quest-2-defense-through-offense]]; hạ tầng thời gian và network với SPTP [[meta-2024-simple-precision-time-protocol-sptp-meta]] và bandwidth estimation bằng ML [[meta-2024-optimizing-rtc-bandwidth-estimation-machine-learning]]; AI với Chakra [[meta-2023-chakra-execution-traces-benchmarking-network-performance]], PVF [[meta-2024-parameter-vulnerability-factor-pvf-ai-silent]], animate [[meta-2024-how-meta-animates-ai-generated-images]] và sequence learning cho ads [[meta-2024-sequence-learning-personalized-ads-recommendations]]; công cụ dev với DotSlash [[meta-2024-dotslash-simplified-executable-deployment]], Python 3.12 [[meta-2023-python-312-meta-new-features]] và Bento serverless [[meta-2024-serverless-jupyter-notebooks-bento-meta]]; còn MobileConfig cho thiết bị MR [[meta-2024-mobileconfig-meta-mixed-reality-mr]], Threads với fediverse [[meta-2024-threads-has-entered-the-fediverse]] và RL cho cooling [[meta-2024-simulator-based-reinforcement-learning-for-data]].")
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 80 (2026-12-14): luồng timeline theo công ty, Meta đợt 22: 16 bài priority 3 kế tiếp (12/2024–2025) qua đọc intro; không có công ty mới
for k, add, story in [
 ("meta", [
  (2024, "3. Quy mô lớn", "Andromeda: retrieval ads dựng cho Grace Hopper, hierarchical index train chung với model, model elasticity; recall +6%, QPS inference trên 3 lần theo Meta.", "meta-2024-andromeda-ads-retrieval"),
  (2024, "3. Quy mô lớn", "Kotlinator: pipeline sáu phase quanh J2K chạy từ xa, trên 200 bước tuỳ biến, diff do cron job sinh; hơn một nửa Java Android đã dịch, nullability là rủi ro chính.", "meta-2024-java-to-kotlin-at-scale"),
  (2024, "3. Quy mô lớn", "Threads iOS chọn việc theo %FIRE, TTNC, cPSR; boundary test chèn latency để đo độ nhạy của user, SLATE đo navigation latency và so REST với GraphQL; Drafts giảm 26% người báo lỗi đăng bài.", "meta-2024-threads-ios-performance"),
  (2024, "3. Quy mô lớn", "Glean: index code tập trung, fact theo schema từng ngôn ngữ, query Angle, incremental indexing theo layer để chi phí O(changes) trên monorepo.", "meta-2024-glean-code-indexing"),
  (2025, "3. Quy mô lớn", "ILA Evo: viết lại yêu cầu cho site khuếch đại quang (building FRP nhẹ, ít bê tông, ISP lắp sẵn, triển khai ba đến bốn ngày, PUE dưới 1,5 so với 2,5–3,0 thông thường).", "meta-2025-ila-evo-in-line-amplifier"),
  (2025, "3. Quy mô lớn", "Data lineage cho PAI: static analysis cộng Privacy Probes lấy mẫu payload ở source và sink (match-set, full-set), tạo graph để áp Policy Zones và giám sát liên tục.", "meta-2025-data-lineage-privacy-flows"),
  (2025, "3. Quy mô lớn", "Data logs trong DYI: loại query riêng cho từng user và cache online, chọn gom yêu cầu thành batch để một lần quét Hive phục vụ nhiều user, chạy trên Core Workflow Service.", "meta-2025-data-logs-access-tools"),
  (2025, "3. Quy mô lớn", "Tier QLC giữa HDD và TLC cho workload đọc nhiều ghi ít (BW/TB của HDD giảm), chọn U.2-15mm thay E1.S, mục tiêu byte density gấp 6 lần server TLC dày nhất.", "meta-2025-qlc-ssd-data-center"),
  (2025, "3. Quy mô lớn", "Data understanding cho PAI: shift-left schematization và annotation vào lúc phát triển, OneCatalog và taxonomy semantic type biên dịch ra mọi ngôn ngữ.", "meta-2025-data-understanding-pai"),
  (2025, "3. Quy mô lớn", "Web tenant riêng cho GenAI trên HHVM: nới timeout, khoảng 1.000 thread mỗi host, Jump-Start, warm-up và shadow traffic cho code path gating bằng config động.", "meta-2025-hhvm-genai-optimizations"),
  (2025, "3. Quy mô lớn", "Policy Zones cho batch: information flow control với governable data annotation theo dõi flow ở mức dataset, thay cho tách dữ liệu vật lý, chống label creep.", "meta-2025-policy-zones-batch"),
  (2025, "3. Quy mô lớn", "Diff Risk Score: dự đoán rủi ro theo diff cho code unfreeze (hơn 10.000 thay đổi land trong sự kiện đối tác 2024), Risk Awareness Platform với 19 use case.", "meta-2025-diff-risk-score"),
  (2025, "3. Quy mô lớn", "Federation Platform và Privacy Waves: workstream bằng code (scrape, ownership, group, verify) và batch task hằng tháng, hơn 100.000 task mỗi năm theo Meta.", "meta-2025-federation-platform-privacy-waves"),
  (2025, "3. Quy mô lớn", "Agent cho data access ở warehouse: data-user agent (ba sub-agent và triage agent) thương lượng với data-owner agent, vẫn giữ human-in-the-loop.", "meta-2025-agentic-warehouse-data-access"),
  (2025, "3. Quy mô lớn", "ACH: LLM sinh mutant theo mô tả lỗi bằng văn bản và test chứng minh bắt được mutant, giải các rào cản scale và mutant không thực tế của mutation testing.", "meta-2025-mutation-testing-llm"),
  (2025, "3. Quy mô lớn", "Sapling: directory branching và mergeable directory branching (sl subtree copy) giữ commit graph tuyến tính, thay full-repo branching cho luồng cần merge về main.", "meta-2025-sapling-directory-branching")],
  ' Đợt 80 đi tiếp priority 3 sang 12/2024–2025 (đọc intro 29 bài, nhận 16). Hạ tầng ML và web: ads retrieval [[meta-2024-andromeda-ads-retrieval]], tenant HHVM riêng cho GenAI [[meta-2025-hhvm-genai-optimizations]]; công cụ lập trình: [[meta-2024-java-to-kotlin-at-scale]], index code [[meta-2024-glean-code-indexing]], branch thư mục [[meta-2025-sapling-directory-branching]], dự đoán rủi ro diff [[meta-2025-diff-risk-score]], mutation testing bằng LLM [[meta-2025-mutation-testing-llm]]; client: [[meta-2024-threads-ios-performance]]; privacy và dữ liệu: [[meta-2025-data-understanding-pai]] → [[meta-2025-data-lineage-privacy-flows]] → [[meta-2025-policy-zones-batch]], [[meta-2025-data-logs-access-tools]], [[meta-2025-federation-platform-privacy-waves]], [[meta-2025-agentic-warehouse-data-access]]; phần cứng: [[meta-2025-qlc-ssd-data-center]], [[meta-2025-ila-evo-in-line-amplifier]].'),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 81 (2026-12-15): luồng timeline theo công ty, Meta đợt 23: priority 3 còn lại (10/2025–10/2026) qua đọc intro; không có công ty mới
for k, add, story in [
 ("meta", [
  (2025, "3. Quy mô lớn", "PAI cho GenAI (AI glasses): lineage xuyên stack web, logger, warehouse, inference, training; Policy Zones đặt theo lineage, training job chỉ chạy khi mọi asset được phép cho purpose; verifier bắt job mới đổi luồng.", "meta-2025-scaling-privacy-infrastructure-for-genai-product-innovation"),
  (2025, "3. Quy mô lớn", "Invisible watermarking: embed bằng custom filter trong FFmpeg chuyển từ GPU sang CPU (latency trong 5% so với GPU sau khi tune threading); BD-Rate ban đầu xấu đi khoảng 20%, giảm nhờ chọn frame để watermark; visual quality kiểm bằng người vì VMAF và SSIM bỏ sót artifact.", "meta-2025-video-invisible-watermarking-at-scale"),
  (2025, "3. Quy mô lớn", "StyleX thay cx: style viết bằng JavaScript nhưng compile về atomic CSS tĩnh bằng Babel plugin, cache theo từng file; merge có thứ tự xác định (style cuối thắng) nhờ priority số và @layer; theo Meta giảm 80% kích thước CSS.", "meta-2025-stylex-a-styling-library-for-css-at-scale"),
  (2025, "3. Quy mô lớn", "Dolby Vision và amve cho Instagram iOS: mang metadata trong AV1 profile 10 (FFmpeg, dav1d, Shaka sửa cùng community), tự trích ở client; A/B test đầu thua vì thêm 100 kbps, bản nén 25 kbps thì thắng, từ 6/2025 mọi AV1 từ HDR iPhone có metadata.", "meta-2025-enhancing-hdr-on-instagram-for-ios-with-dolby-vision"),
  (2025, "3. Quy mô lớn", "Secure-by-default framework (khoảng 15 cái cho Android và iOS): API giống API gốc, chỉ dùng API ổn định, phủ nhiều user; SecureLinkLauncher có bốn scope intent; adopt bằng Llama đoán scope và vòng validate lint/compile, tối đa năm lần thử.", "meta-2025-how-ai-transforming-secure-by-default-mobile-frameworks-adop"),
  (2026, "3. Quy mô lớn", "Passkey cross-device cho Quest không màn hình: thay QR bằng FIDO URL gửi qua push notification của companion app (Horizon), app mở URL và chạy hybrid thường; yêu cầu hết hạn sau năm phút, mở app cũng truy vấn yêu cầu đang chờ.", "meta-2026-cross-device-passkey-authentication-for-xr-devices-meta-ques"),
  (2026, "3. Quy mô lớn", "RCCLX cho GPU AMD: DDA đọc trực tiếp memory giữa các rank để AllReduce message nhỏ nhanh hơn RCCL 10–50% ở decode (MI300X); low-precision collective FP8 nén 4:1, giảm latency 9–10% với lệch khoảng 0,3% trên GSM8K.", "meta-2026-rrcclx-innovating-gpu-communications-amd-platforms-meta"),
  (2026, "3. Quy mô lớn", "Bỏ internal fork của FFmpeg: đưa multi-lane transcoding (6.0 đến 8.0) và real-time quality metrics qua in-loop decoding (7.0) lên upstream; patch cho ASIC MSVP vẫn giữ nội bộ, tự rebase.", "meta-2026-ffmpeg-at-meta-media-processing-at-scale"),
  (2026, "3. Quy mô lớn", "ABP trong Messenger: PIR với OPRF, bucket theo domain cân bằng bằng ruleset phát trước cho client; thêm confidential VM (SEV-SNP), Path ORAM và Oblivious HTTP để server không học được link.", "meta-2026-how-advanced-browsing-protection-works-in-messenger"),
  (2026, "3. Quy mô lớn", "Pre-compute engine hơn 50 agent đọc 4.100+ file của một pipeline config-as-code, sinh 59 context file ngắn (25–35 dòng) và 50+ pattern không hiển nhiên; tự làm tươi mỗi vài tuần; sơ bộ giảm khoảng 40% tool call và token của agent.", "meta-2026-how-meta-used-ai-to-map-tribal-knowledge-in-large-scale-data"),
  (2026, "3. Quy mô lớn", "Khung migrate post-quantum: thang PQC Migration Levels (Unaware đến Enabled), ưu tiên theo SNDL, crypto inventory, chọn ML-KEM768 và ML-DSA65, guardrail chặn RSA/ECDH ở build system, ưu tiên hybrid với thuật toán cổ điển.", "meta-2026-post-quantum-cryptography-migration-at-meta-framework-lesson"),
  (2026, "3. Quy mô lớn", "AV1 cho RTC: encoder low-complexity ngang H.264, dav1d, device eligibility bằng model ML (rtc_score), đổi preset hoặc quay về H.264 theo latency và pin, rate control giữ VBV delay dưới khoảng 200 ms, temporal layer và LTR chống mất packet.", "meta-2026-adopting-av1-for-real-time-communication-rtc-meta"),
  (2026, "3. Quy mô lớn", "Asset classification cho PAI: context mesh rút thành evidence brief, decision funnel (rule deterministic khoảng 85%, LLM fallback khoảng 15%, tốn khoảng 400 lần compute), distillation sang rule có version; reference set có người review tách khỏi output model.", "meta-2026-privacy-aware-infrastructure-in-the-ai-native-era-an-asset-c"),
  (2026, "3. Quy mô lớn", "MTIA 300 cho training recommendation: NIC RDMA nằm trong package (1,2 TB/s, không qua PCIe), 16 message engine offload communication nên GEMM chỉ giảm dưới 0,5% (so với hơn 20% trên GPU), HCCL biên dịch collective; communication nhanh gấp 3,9 lần cluster GPU trên một model 150 tỉ tham số.", "meta-2026-mtia-300-meta-training-chip-built-in-nics"),
  (2026, "3. Quy mô lớn", "PrivacyLib: library trong client của hàng trăm data system, tích hợp một lần, yêu cầu mới là module (enforcing như Policy Zones, observing như Privacy Probes); năm operation chung, cache trong process, rollout theo phần trăm; AgentLib gắn agent session vào tool call.", "meta-2026-privacylib")],
 " Đợt 81 đi nốt priority 3 của Meta (10/2025–10/2026): privacy infrastructure với PAI cho GenAI [[meta-2025-scaling-privacy-infrastructure-for-genai-product-innovation]], asset classification [[meta-2026-privacy-aware-infrastructure-in-the-ai-native-era-an-asset-c]] và PrivacyLib [[meta-2026-privacylib]], cùng ABP trong Messenger [[meta-2026-how-advanced-browsing-protection-works-in-messenger]]; mật mã và xác thực với migrate post-quantum [[meta-2026-post-quantum-cryptography-migration-at-meta-framework-lesson]], passkey cho Quest [[meta-2026-cross-device-passkey-authentication-for-xr-devices-meta-ques]] và secure-by-default framework [[meta-2025-how-ai-transforming-secure-by-default-mobile-frameworks-adop]]; video với watermarking [[meta-2025-video-invisible-watermarking-at-scale]], Dolby Vision [[meta-2025-enhancing-hdr-on-instagram-for-ios-with-dolby-vision]], AV1 cho RTC [[meta-2026-adopting-av1-for-real-time-communication-rtc-meta]] và bỏ fork FFmpeg [[meta-2026-ffmpeg-at-meta-media-processing-at-scale]]; frontend và công cụ với StyleX [[meta-2025-stylex-a-styling-library-for-css-at-scale]] và context cho agent [[meta-2026-how-meta-used-ai-to-map-tribal-knowledge-in-large-scale-data]]; hạ tầng AI với MTIA 300 [[meta-2026-mtia-300-meta-training-chip-built-in-nics]] và RCCLX [[meta-2026-rrcclx-innovating-gpu-communications-amd-platforms-meta]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 82 (2026-12-22): luồng timeline theo công ty, Meta đợt 24: bài mới đăng sau khi dựng queue (10/2026–12/2026); không có công ty mới
for k, add, story in [
 ("meta", [
  (2026, "3. Quy mô lớn", "Tăng tốc PQC: ký và trust anchor làm song song với encryption, inventory quét hằng ngày, key mới mặc định hybrid, đổi thuật toán qua key rotation; mốc cuối 2027.", "meta-2026-accelerating-pqc-migration"),
  (2026, "3. Quy mô lớn", "Anonymize text để train: bỏ metadata, PriNER (31 loại identifier, 63 ngôn ngữ), LLM đánh giá rủi ro, thay bằng dữ liệu synthetic, chỉ nhận dataset đạt RIDR ≤1%.", "meta-2026-anonymizing-unstructured-data"),
  (2026, "3. Quy mô lớn", "Thử nghiệm pipeline AI tìm privacy vulnerability: yêu cầu kiểm được, control, failure mode, skeptic agent bác finding; true-positive 76%.", "meta-2026-ai-privacy-vulnerability-discovery"),
  (2026, "3. Quy mô lớn", "Chuyển hàng trăm pipeline XStream từ state trong ZippyDB sang RocksDB local: shadow và reverse shadow, cutover theo event time, ngưỡng lệch 2%, rollback kèm backfill.", "meta-2026-batch-to-streaming-migration"),
  (2026, "3. Quy mô lớn", "OHTTP cho WhatsApp và Messenger: relay bên thứ ba thấy IP, gateway thấy nội dung, key config lấy từ bên thứ ba, xác thực bằng anonymous credential.", "meta-2026-oblivious-http"),
  (2026, "3. Quy mô lớn", "ASEA: orchestrator agent đề xuất chỉnh autoscaling, load balancing, retire deployment; engineer duyệt và canary; khoảng hai phần ba mục tiêu capacity efficiency trong bốn tháng đầu.", "meta-2026-ads-inference-fleet-agents"),
  (2026, "3. Quy mô lớn", "Long Memory Search: retrieval kiểu RAG trên lịch sử dài, MMR cho diversity, index vector theo tuần dựng async; CTR tăng 1% trên Feed và Reels.", "meta-2026-long-memory-search"),
  (2026, "3. Quy mô lớn", "Agent lan truyền kỹ thuật ML: discovery, generalization, adoption; ước tính hơn 60% việc propagation từ 3/2026, training compute giảm trung vị 4 lần trên một số tổ hợp.", "meta-2026-ai-agents-ads-ranking"),
  (2026, "3. Quy mô lớn", "Standard Model Templates: gom model quanh ít template; thời gian kỹ sư mỗi model giảm 92% trong khoảng hai năm, hơn 5.000 tổ hợp kỹ thuật–model.", "meta-2026-template-driven-ml"),
  (2026, "3. Quy mô lớn", "Đưa Cuttlefish chạy native trên Mac Apple silicon qua QEMU để bỏ việc nuôi song song hai emulator.", "meta-2026-cuttlefish-on-mac"),
  (2026, "3. Quy mô lớn", "Intelligent Delivery: dự đoán lợi ích biên của compute theo request, dịch traffic giữa region, gán workload cho hardware, cắt việc trên host theo tail-latency SLO.", "meta-2026-intelligent-delivery"),
  (2026, "3. Quy mô lớn", "Your Algorithm: một preference store cho Feed và Reels, retrieval riêng cho mỗi interest, lọc nhiều tầng tới LLM rerank và cache ở client.", "meta-2026-your-algorithm"),
  (2026, "3. Quy mô lớn", "TLX: mở rộng Triton để điều phối warp group, TMA, TMEM; GEM đạt 20–25% E2E MFU, broadcast trong kernel giảm tới 2/3 latency phần compute-intensive.", "meta-2026-tlx-gpu-compiler"),
  (2026, "3. Quy mô lớn", "Plugin accelerator trong lldb-server: CPU và GPU là hai target trong một session; phần lớn framework đã upstream vào LLVM.", "meta-2026-lldb-cpu-gpu"),
  (2026, "3. Quy mô lớn", "F3 Lightning: mỗi feature release riêng, gộp execution plan và buffer lúc khởi động; lên production nhanh hơn khoảng 3,6 lần, chi phí compute không tăng.", "meta-2026-f3-lightning"),
  (2026, "3. Quy mô lớn", "Catching JiTTests vào production: sinh test trên diff rủi ro, LLM judge cộng rule lọc false positive; 74 SEV privacy bị bắt ở diff trong nửa đầu 2026.", "meta-2026-jittesting"),
  ],
 " Đợt 82 lấy các bài mới đăng cuối 2026: privacy và mật mã với tăng tốc PQC [[meta-2026-accelerating-pqc-migration]], anonymization [[meta-2026-anonymizing-unstructured-data]], AI tìm privacy vulnerability [[meta-2026-ai-privacy-vulnerability-discovery]] và OHTTP [[meta-2026-oblivious-http]]; ML cho ads với [[meta-2026-long-memory-search]], [[meta-2026-template-driven-ml]], [[meta-2026-ai-agents-ads-ranking]], [[meta-2026-f3-lightning]] và [[meta-2026-your-algorithm]]; capacity và compute với [[meta-2026-ads-inference-fleet-agents]], [[meta-2026-intelligent-delivery]] và [[meta-2026-tlx-gpu-compiler]]; migration và công cụ với [[meta-2026-batch-to-streaming-migration]], [[meta-2026-cuttlefish-on-mac]], [[meta-2026-lldb-cpu-gpu]] và [[meta-2026-jittesting]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 76 (2026-12-12): luồng chủ đề "AI trong vòng đời phát triển phần mềm" theo yêu cầu của Vị: 16 bài 2019–2026 (code search, completion, review, test, CI, migration, debug, incident, quy trình, sandbox); 2 công ty mới: linear, mistral
C.update({
"linear": ("Linear", """Công ty làm công cụ quản lý issue cho đội phần mềm; codebase TypeScript, monorepo pnpm. Nguồn đầu tiên trong wiki (2026) kể lại việc CI thành bottleneck khi agent làm số PR và số test tăng nhanh: test suite gần gấp bốn trong năm, nên Linear tối ưu CI như một hệ thống (runner nhanh hơn, cắt critical path, bớt setup lặp lại, chia shard sau khi setup rẻ) [[linear-2026-ci-thanh-bottleneck-vi-ai]].""", [
 (2026, "2. Tăng trưởng", "CI thành bottleneck vì AI: test suite gần gấp bốn, Linear cắt gate trên critical path, setup mỗi shard từ 110–140 s xuống khoảng 40 s rồi tăng lên tám shard, thêm Vitest isolate:false opt-in; PR chờ CI từ hơn 6 xuống hơn 5 phút (bài 9/2026).", "linear-2026-ci-thanh-bottleneck-vi-ai"),
]),
"mistral": ("Mistral AI", """Công ty làm model ngôn ngữ ở châu Âu và là tác giả của Vibe, coding assistant open source; nhận định và số đo trong nguồn là "theo Mistral", trên repo thử nghiệm. Nguồn đầu tiên trong wiki (2026) dựng agent viết test RSpec cho monolith Rails chạy trong CI: một AGENTS.md ép kế hoạch tám bước, skill riêng cho từng loại file, tool chạy RuboCop và SimpleCov để agent tự sửa, LLM-as-a-judge để chấm chất lượng [[mistral-2026-agent-viet-test-rails]].""", [
 (2026, "2. Tăng trưởng", "Agent viết test Rails trong CI: AGENTS.md ép kế hoạch, skill theo loại file, tool chạy test và coverage là bước cuối (lần đầu chỉ khoảng 1/3 test chạy qua); 275 file, điểm judge 0,49 lên 0,74 (bài 3/2026).", "mistral-2026-agent-viet-test-rails"),
]),
})
for k, add, story in [
 ("google", [
  (2022, "3. Quy mô lớn", "Code completion lai: Transformer khoảng 0,5 tỷ tham số cho tám ngôn ngữ chạy song song với semantic engine, SE kiểm ngữ nghĩa và re-rank trong budget dưới 100 ms; coding iteration time giảm 6% trên hơn 10.000 developer (bài 7/2022).", "google-2022-ml-code-completion"),
  (2024, "3. Quy mô lớn", "LLM viết nháp tóm tắt incident security/privacy: input gắn tag theo template, không log, người luôn duyệt, input dưới 200 token thì không gọi LLM; thời gian viết nháp giảm 51% (bài 4/2024).", "google-2024-genai-incident-response")],
  " Về AI trong vòng đời phát triển phần mềm: năm 2022 Google ghép code completion bằng Transformer với semantic engine để chặn gợi ý không compile và đo năng suất bằng thí nghiệm có đối chứng [[google-2022-ml-code-completion]]; năm 2024 đội Detection & Response dùng LLM viết nháp tóm tắt incident với người duyệt [[google-2024-genai-incident-response]]."),
 ("github", [
  (2021, "3. Quy mô lớn", "Copilot từ GPT-3 tới Codex: prompt là pseudo-document dựng từ context IDE (file path thay cho dòng ghi ngôn ngữ, đoạn giống từ các tab đang mở), thêm fine-tuning (bài phỏng vấn 5/2023).", "github-2023-llm-sau-copilot")],
  " Bài 2023 kể giai đoạn đầu của Copilot: chọn context cho prompt theo cách developer tự tra (file path, tab đang mở) là thay đổi đem lại nhiều nhất [[github-2023-llm-sau-copilot]]."),
 ("uber", [
  (2025, "3. Quy mô lớn", "uReview: AI code review bốn bước (sinh, chấm confidence, lọc theo category, gộp trùng) trên Phabricator; phủ hơn 90% trong khoảng 65.000 diff mỗi tuần, hơn 75% comment được đánh giá hữu ích (bài 8/2025).", "uber-2025-ureview-ai-code-review")],
  " Năm 2025 Uber tự xây AI code review uReview vì Phabricator không hợp công cụ ngoài, tối ưu precision bằng pipeline nhiều bước [[uber-2025-ureview-ai-code-review]]."),
 ("doordash", [
  (2026, "3. Quy mô lớn", "DashBench: benchmark replay PR (có PR lành và PR từng bị revert), nhãn đối chiếu người, finding gốc và LLM judge; scout + reviewer tăng weighted recall từ 30,7% lên 53,6% với giá 3,91 USD mỗi PR.", "doordash-2026-tin-ai-code-reviewer")],
  " Cùng năm DoorDash dựng DashBench để đo AI code reviewer bằng replay PR thay vì acceptance rate [[doordash-2026-tin-ai-code-reviewer]]."),
 ("slack", [
  (2024, "3. Quy mô lớn", "Migrate 242 pipeline Jenkins sang GitHub Actions: Importer chuyển khoảng 50%, 8 bước gây hơn 90% thất bại; corrections tool chủ yếu thay chuỗi, LLM chỉ thay action này bằng action khác; ước tính tiết kiệm hơn 1.300 giờ (bài 12/2024).", "slack-2024-ai-migrate-jenkins-sang-gha")],
  " Năm 2024 Slack chuyển CI từ Jenkins sang GitHub Actions bằng công cụ có sẵn cộng sửa tự động, chỉ dùng LLM cho phần thay chuỗi không làm được [[slack-2024-ai-migrate-jenkins-sang-gha]]."),
 ("zalando", [
  (2024, "3. Quy mô lớn", "Migrate 15 app B2B sang một thư viện UI bằng GPT-4o: interface + bảng ánh xạ người kiểm + ví dụ trước/sau, nhóm component giữ 40–50K token, ví dụ làm regression test cho prompt; độ chính xác hơn 90%, dưới 40 USD mỗi repo (công cụ 9/2024, bài 2/2025).", "zalando-2025-llm-migrate-thu-vien-ui")],
  " Cuối 2024 Partner Tech migrate thư viện UI component bằng LLM, cần bảng ánh xạ do người kiểm vì code không chứa ý đồ thiết kế [[zalando-2025-llm-migrate-thu-vien-ui]]."),
 ("grab", [
  (2025, "3. Quy mô lớn", "Bật R8 optimization cho app Android hơn 9 triệu dòng sau sáu năm thử: MCP tool decompile và deobfuscate, AI mở nhiều MR song song cho các hướng sửa, sửa theo pattern, validate từ E2E tới GEA; ANR giảm khoảng 25% (bài 3/2026).", "grab-2026-r8-debug-bang-ai"),
  (2026, "3. Quy mô lớn", "Đội data warehouse giao câu hỏi lặp lại cho multi-agent trên LangGraph (classifier, data, code search, on-call, summarizer) với guardrail SQL; câu trả lời đăng ngay kèm nhãn chưa review (bài 3/2026).", "grab-2026-agent-giam-firefighting")],
  " Năm 2025–2026 Grab dùng AI cho debug build (R8) [[grab-2026-r8-debug-bang-ai]] và cho việc support của đội data warehouse bằng multi-agent [[grab-2026-agent-giam-firefighting]]."),
 ("spotify", [
  (2026, "3. Quy mô lớn", "Đo tác động của AI lên chất lượng: retrospective incident hỏi về code do AI viết, rework rate theo tuổi code; PR merge tăng từ khoảng 8.100 lên 17.000 mỗi tháng mà rework rate không tăng; bottleneck là khả năng kiểm chứng (bài 9/2026).", "spotify-2026-chat-luong-khi-ai-tang-toc")],
  " Tháng 9/2026 Spotify kết luận code do AI viết chưa là nguyên nhân trực tiếp của incident, nhưng lượng thay đổi tăng nhanh hơn cơ chế kiểm chứng [[spotify-2026-chat-luong-khi-ai-tang-toc]]."),
 ("anthropic", [
  (2025, "3. Quy mô lớn", "Sandbox cho Claude Code: filesystem và network isolation ở tầng OS thay cho duyệt từng lệnh, proxy ngoài sandbox giữ credential; lời hỏi quyền giảm 84% (bài 10/2025).", "anthropic-2025-sandbox-cho-claude-code"),
  (2026, "3. Quy mô lớn", "Postmortem chất lượng Claude Code: ba thay đổi riêng (effort mặc định, bug xoá thinking mọi lượt, một dòng system prompt giảm 3% eval) trông như suy giảm rộng; thêm eval theo model, ablation, rollout dần (bài 4/2026).", "anthropic-2026-postmortem-chat-luong-claude-code")],
  " Về chính coding agent của mình: năm 2025 Anthropic thay duyệt từng lệnh bằng sandbox [[anthropic-2025-sandbox-cho-claude-code]]; tháng 4/2026 một postmortem cho thấy thay đổi prompt và tham số mặc định cần được kiểm như code [[anthropic-2026-postmortem-chat-luong-claude-code]]."),
 ("monzo", [
  (2025, "3. Quy mô lớn", "Agent Chip: coding agent tự xây (quyết định cuối 2025), chạy trong sandbox với một proxy ra ngoài, lớp workflow cho các đội tự gắn; khoảng 10% PR merge, hơn 1.800 task mỗi ngày (bài 8/2026).", "monzo-2026-agent-chip")],
  " Từ cuối 2025 Monzo tự xây coding agent Agent Chip để kiểm soát agent thấy gì và làm gì [[monzo-2026-agent-chip]]."),
 ("meta", [
  (2019, "3. Quy mô lớn", "Neural Code Search của Facebook: embed method bằng fastText + TF-IDF, tìm bằng FAISS; trả lời đúng hơn 60% của 287 câu hỏi Stack Overflow trong top 10; UNIF học có giám sát cho khoảng cách từ vựng.", "meta-2019-neural-code-search")],
  " Năm 2019 Facebook thử search code bằng ngôn ngữ tự nhiên với embedding không giám sát [[meta-2019-neural-code-search]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 83 (2026-12-28): đợt đầu theo topic-queue (data modelling, ledger, event sourcing), 15 bài của 12 công ty; công ty mới: brainly
C.update({
"brainly": ("Brainly", """Nền tảng hỏi đáp cho học sinh, kiến trúc microservice giao tiếp bằng event. Nguồn đầu tiên trong wiki (2018) kể service Feed: queue at-least-once và không giữ thứ tự nên Feed lưu event vào PostgreSQL, dựng lại state theo timestamp, rồi ghi read model có version [[brainly-2018-content-feed-event-sourcing]].""", [
 (2018, "2. Tăng trưởng", "Feed câu hỏi dùng event sourcing và CQRS trên PostgreSQL: UUID chống trùng, timestamp sắp thứ tự, optimistic locking theo version cho read model.", "brainly-2018-content-feed-event-sourcing"),
]),
})
LABEL[("airbnb", 2021, "airbnb-2026-identity-graph")] = "2021→2026"
for k, add, story in [
 ("notion", [
  (2021, "2. Tăng trưởng", "Data model block: thuộc tính tách khỏi loại, con trỏ xuống để render và con trỏ lên để tính quyền; transaction từ client qua saveTransactions, MessageStore báo version mới.", "notion-2021-data-model-block"),
  ],
 " Data model bên dưới các lần shard đó là block: một record cho mọi loại nội dung, hai con trỏ ngược chiều cho render và cho quyền [[notion-2021-data-model-block]]."),
 ("shopify", [
  (2017, "2. Tăng trưởng", "App kênh Amazon bỏ constraint không lưu order: cần giữ fulfillment tới khi Amazon xử lý xong acknowledgement và cần order gốc để chia refund theo item.", "shopify-2017-hai-domain-model-amazon"),
  (2020, "3. Quy mô lớn", "Type 2 dimensional model cho ngôn ngữ của user, dựng từ event Kafka sau commit bằng PySpark; hướng tiếp theo là binlog.", "shopify-2020-type-2-dimensional"),
  (2022, "3. Quy mô lớn", "Double entry transition table: mỗi lần đổi state thành hai dòng -1/+1 để đếm merchant dùng Shopify Balance bằng phép cộng.", "shopify-2022-double-entry-transition-tables"),
  ],
 " Ở mảng data modelling, năm 2017 app Amazon phải lưu order vì hai domain model khác độ chi tiết [[shopify-2017-hai-domain-model-amazon]]; trong warehouse, lịch sử được giữ bằng Type 2 dimensional model [[shopify-2020-type-2-dimensional]] rồi bằng transition table cộng được [[shopify-2022-double-entry-transition-tables]]."),
 ("allegro", [
  (2021, "3. Quy mô lớn", "Thí nghiệm data model trên MongoDB 4.4: ID số giảm khoảng nửa dung lượng so với string, tên field ngắn và bỏ null cũng giảm vì schema nằm trong từng document.", "allegro-2021-data-model-mongodb-size"),
  ],
 " Năm 2021 một kỹ sư đo ảnh hưởng của data model tới dung lượng MongoDB bằng dữ liệu synthetic [[allegro-2021-data-model-mongodb-size]]."),
 ("monzo", [
  (2024, "3. Quy mô lớn", "Incremental modelling với dbt cho hơn 3 tỉ event mỗi ngày: ít hơn 80% thời gian, 60% chi phí so với full refresh; full refresh định kỳ để sửa drift.", "monzo-2024-incremental-modelling"),
  (2026, "4. Điều chỉnh", "Chuẩn hoá warehouse 12.000 model dbt của hơn 100 team: bốn lớp, interface khai báo, Modelgen sinh SQL, CI kiểm chuẩn; migrate khoảng 30%.", "monzo-2026-data-mesh-data-model"),
  ],
 " Ở data warehouse, Monzo đưa model incremental vào công cụ sinh code [[monzo-2024-incremental-modelling]], rồi năm 2026 chuẩn hoá cấu trúc model và interface giữa hơn 100 team mà không gom quyền sở hữu [[monzo-2026-data-mesh-data-model]]."),
 ("expedia", [
  (2018, "3. Quy mô lớn", "Hướng dẫn data modeling trên DynamoDB: liệt kê query trước khi chọn partition key, write sharding cho hot key, giá của global tables và on-demand (2018).", "expedia-2018-dynamodb-data-modeling"),
  ],
 " Cùng năm, một bài hướng dẫn nội bộ đưa ra cách chọn partition key trên DynamoDB từ access pattern [[expedia-2018-dynamodb-data-modeling]]."),
 ("airbnb", [
  (2021, "4. Điều chỉnh", "Identity graph rời key-value store sang graph database SaaS (2021), rồi sang platform nội bộ JanusGraph trên DynamoDB (từ 2024); 7 tỉ node, 11 tỉ edge (2026).", "airbnb-2026-identity-graph"),
  ],
 " Identity graph cho Trust & Safety đi qua ba thế hệ lưu trữ và về một graph platform nội bộ dùng JanusGraph trên DynamoDB [[airbnb-2026-identity-graph]]."),
 ("linkedin", [
  (2016, "3. Quy mô lớn", "Knowledge graph: chuẩn hoá chức danh, kỹ năng, công ty do 450 triệu thành viên gõ thành entity có ID; edge explicit và inferred kèm điểm tin cậy.", "linkedin-2016-knowledge-graph"),
  ],
 " Song song, một knowledge graph chuẩn hoá dữ liệu thành viên tự gõ thành entity và quan hệ có điểm tin cậy [[linkedin-2016-knowledge-graph]]."),
 ("yelp", [
  (2018, "3. Quy mô lớn", "Order search: document denormalize trên Elasticsearch dựng từ binlog MySQL qua Kafka và Flink, trễ 10–20 giây, auditor binary search hằng đêm.", "yelp-2018-fast-order-search"),
  ],
 " Năm 2018 Yelp tách đọc order khỏi MySQL sang document trên Elasticsearch, có topic ghép sẵn để dựng lại và auditor kiểm thiếu hụt [[yelp-2018-fast-order-search]]."),
 ("stripe", [
  (2024, "3. Quy mô lớn", "Ledger: log bất biến 5 tỉ event mỗi ngày, bút toán kép để kiểm các hệ nguồn (account trung gian phải về 0), đo clearing, timeliness, completeness.", "stripe-2024-ledger"),
  ],
 " Để chứng minh dòng tiền qua nhiều hệ là đúng, Stripe ghi mọi event vào Ledger bất biến và tìm account trung gian chưa về 0 [[stripe-2024-ledger]]."),
 ("uber", [
  (2024, "3. Quy mô lớn", "Kiểm thử hệ kế toán (khoảng 1,5 tỉ journal entry mỗi ngày): replay test, UAT, shadow so chênh lệch tiền, canary tối đa 2%, completeness check; 2023 không có accounting incident.", "uber-2024-accounting-data-testing"),
  ],
 " Hệ kế toán có chuỗi cổng riêng cho mỗi thay đổi, từ capture–replay tới shadow so bằng tiền và completeness check [[uber-2024-accounting-data-testing]]."),
 ("grab", [
  (2020, "3. Quy mô lớn", "Fare Storage: tách fare khỏi booking thành chuỗi event trên DynamoDB, optimistic locking theo version, transactionID chống trùng, metadata serialize ở SDK.", "grab-2020-fare-storage-event-sourcing"),
  ],
 " Năm 2020 fare được tách khỏi bảng booking thành service event sourcing để có audit trail và để team tự thêm loại phí [[grab-2020-fare-storage-event-sourcing]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 84 (2026-12-28): topic order/inventory, webhook, notification, connection pooling; 15 bài của 11 công ty; công ty mới: jet, gusto
C.update({
"jet": ("Jet", """Sàn bán lẻ online của Mỹ, chạy trên Azure và viết phần lớn bằng F#. Nguồn duy nhất trong wiki (2018) kể hệ quản lý order: khi luồng nghiệp vụ rải trên hàng chục microservice thành khó debug, từ 2017 Jet gom phần điều phối vào một workflow engine tự xây [[jet-2018-order-management-workflow]].""", [
 (2017, "4. Điều chỉnh", "OMS 2.0: workflow engine tự xây, journal là source of truth, side effect tách khỏi phần chạy step.", "jet-2018-order-management-workflow"),
]),
"gusto": ("Gusto", """Phần mềm trả lương và nhân sự, có API cho đối tác nhúng. Nguồn duy nhất trong wiki (2025) kể service webhook: endpoint thử nghiệm bị bỏ hoang làm hơn 90% lượt gửi ở môi trường Demo thất bại, nên Gusto tự ngừng gửi tới subscription đã chết [[gusto-2025-retry-storm-webhook]].""", [
 (2025, "2. Tăng trưởng", "Chặn retry storm trong webhook: đếm lỗi theo subscription bằng sliding window trên Redis, ngừng gửi, retry sang queue ưu tiên thấp.", "gusto-2025-retry-storm-webhook"),
]),
})
LABEL[("jet", 2017, "jet-2018-order-management-workflow")] = "2017→2018"
LABEL[("alibaba", 2003, "alibaba-2020-taobao-nghin-ty-order")] = "2003→2018"
LABEL[("uber", 2015, "uber-2020-ramen-push-platform")] = "2015→2020"
for k, add, story in [
 ("alibaba", [
  (2018, "3. Quy mô lớn", "Benchmark flash sale trên PostgreSQL: advisory lock từ chối ngay request thua, 391.000 request/giây so với 86.000 của NOWAIT.", "alibaba-2018-flash-sale-advisory-lock"),
  (2003, "4. Điều chỉnh", "Order lịch sử của Taobao: Oracle, Oracle tách riêng, HBase, rồi X-Engine từ 2018 vì cần secondary index nhất quán.", "alibaba-2020-taobao-nghin-ty-order"),
  ],
 " Order lịch sử của Taobao đi qua bốn thế hệ database, từ một Oracle tới X-Engine, và vẫn giữ kiến trúc tách đôi vì code cũ dựa vào nó [[alibaba-2020-taobao-nghin-ty-order]]."),
 ("salesforce", [
  (2021, "3. Quy mô lớn", "Inventory multi-tenant cho Commerce Cloud bằng event sourcing: unique constraint trên sequence number thay cho row lock, hiển thị được cũ 60 giây.", "salesforce-2021-inventory-event-sourcing"),
  ],
 " Năm 2021 Commerce Cloud có hệ tồn kho dựng bằng event sourcing để không bán quá số lượng mà không cần lock dòng [[salesforce-2021-inventory-event-sourcing]]."),
 ("uber", [
  (2015, "3. Quy mô lớn", "RAMEN thay polling bằng push qua SSE: Node.js và gossip, rồi từ 2017 Netty, ZooKeeper, Helix; hơn 1,5 triệu kết nối, 250.000 message/giây.", "uber-2020-ramen-push-platform"),
  (2022, "4. Điều chỉnh", "RAMEN chuyển từ SSE sang gRPC hai chiều để có ack ngay; latency kết nối p95 giảm ít nhất 45%.", "uber-2022-push-platform-grpc"),
  ],
 " Ở phía mobile, RAMEN thay polling bằng push có priority và TTL [[uber-2020-ramen-push-platform]], rồi đổi giao thức sang gRPC vì ack chậm hơn hạn của offer [[uber-2022-push-platform-grpc]]."),
 ("netflix", [
  (2022, "3. Quy mô lớn", "RENO báo thay đổi tới thiết bị: push kết hợp pull, queue và cluster theo priority, khoảng 150.000 event/giây lúc đỉnh.", "netflix-2022-rapid-event-notification"),
  ],
 " RENO kết hợp push và pull để cập nhật mọi thiết bị của member, vì TV tắt phần lớn thời gian [[netflix-2022-rapid-event-notification]]."),
 ("linkedin", [
  (2018, "3. Quy mô lớn", "Air Traffic Controller trên Samza quyết định mọi thông báo: kênh, giờ gửi, gộp, lọc; hơn một tỉ request mỗi ngày.", "linkedin-2018-air-traffic-controller"),
  (2016, "3. Quy mô lớn", "Quyết định gửi hay bỏ từng email bằng linear programming giải offline và model đoán click, phàn nàn.", "linkedin-2016-toi-uu-luong-email"),
  ],
 " Với thông báo, LinkedIn tối ưu số email gửi đi [[linkedin-2016-toi-uu-luong-email]], rồi đặt mọi thông báo sau một cổng quyết định chung, partition theo người nhận [[linkedin-2018-air-traffic-controller]]."),
 ("zalando", [
  (2016, "2. Tăng trưởng", "Email chọn sản phẩm lúc mở: lock Redis cho một request tính, các request khác chờ; thay sticky session khi lên AWS.", "zalando-2016-newsletter-redis-lock"),
  (2020, "3. Quy mô lớn", "Postgres Operator thêm PgBouncer thành component riêng; đo được hai instance chung core vật lý làm latency gần gấp đôi.", "zalando-2020-pgbouncer-kubernetes"),
  ],
 " Năm 2020 Postgres Operator có connection pooler riêng, sau khi đo ảnh hưởng của việc đặt pod chung core [[zalando-2020-pgbouncer-kubernetes]]."),
 ("shopify", [
  (2021, "3. Quy mô lớn", "Query rule động trên hàng nghìn ProxySQL: key-value store toàn cục, sidecar, dry run và TTL.", "shopify-2021-proxysql-query-rules"),
  ],
 " Năm 2021 ProxySQL trở thành chỗ can thiệp query lúc có incident, với dry run trước khi bật rule [[shopify-2021-proxysql-query-rules]]."),
 ("planetscale", [
  (2023, "3. Quy mô lớn", "Connection pool của Vitess: từ bỏ qua SET, reserved connection, tới settings pool (v15.0, sau flag).", "planetscale-2023-vitess-settings-pool"),
  ],
 " Trên Vitess, settings pool thay reserved connection để câu SET của ORM không làm cạn connection [[planetscale-2023-vitess-settings-pool]]."),
 ("neon", [
  (2023, "2. Tăng trưởng", "Driver serverless: bước kết nối Postgres từ chín xuống bốn round-trip.", "neon-2023-giam-round-trip-ket-noi"),
  ],
 " Cho client serverless không pool được, năm 2023 Neon giảm bước kết nối từ chín xuống bốn round-trip [[neon-2023-giam-round-trip-ket-noi]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 85 (2026-12-28): topic data retention, time series, API gateway/BFF; 11 bài của 7 công ty, không có công ty mới
LABEL[("netflix", 2012, "netflix-2014-atlas")] = "2012→2014"
LABEL[("zalando", 2018, "zalando-2021-graphql-ubff")] = "2018→2021"
for k, add, story in [
 ("shopify", [
  (2021, "3. Quy mô lớn", "PII đổi thành token trước khi vào warehouse; xoá một người là xoá mapping trong vault, hơn 500 tỉ mapping.", "shopify-2021-tokenization-xoa-pii"),
  ],
 " Cùng năm họ kể cách xoá PII: bỏ mapping trong vault thay vì sửa warehouse [[shopify-2021-tokenization-xoa-pii]]."),
 ("planetscale", [
  (2026, "2. Tăng trưởng", "Hướng dẫn xoá lượng lớn trên Postgres: partition để `DROP`, chép phần giữ lại rồi `TRUNCATE`, hoặc `DELETE` theo lô.", "planetscale-2026-drop-table-thay-delete"),
  ],
 " Với Postgres, họ khuyên thiết kế schema để xoá bằng `DROP TABLE` thay cho `DELETE` [[planetscale-2026-drop-table-thay-delete]]."),
 ("allegro", [
  (2024, "3. Quy mô lớn", "Couchbase active-active: document hết hạn bị dọn dồn mỗi giờ và replicate từng lần xoá, gây lag tới một phút.", "allegro-2024-couchbase-ttl-replication-lag"),
  (2021, "1. Khởi đầu", "Đo time series collection của MongoDB 5.0 trên laptop: nhỏ hơn 70% kể cả index, gộp nhanh gần gấp đôi, không sửa được document.", "allegro-2021-mongodb-time-series"),
  ],
 " Cùng năm có thêm phép đo time series collection của MongoDB 5.0 [[allegro-2021-mongodb-time-series]]. Năm 2024, việc dọn document hết hạn trong Couchbase làm nghẽn replication giữa hai data center [[allegro-2024-couchbase-ttl-replication-lag]]."),
 ("uber", [
  (2024, "3. Quy mô lớn", "Nâng M3DB sau ba năm bằng benchmark và shadow traffic; production vẫn lộ latency ghi tăng và mất dữ liệu do cấu hình bootstrap.", "uber-2024-nang-cap-m3db"),
  (2024, "3. Quy mô lớn", "Xoá thật trong bảng upsert của Pinot: bỏ key khỏi RAM sau TTL, compaction khỏi đĩa; hơn 20 bảng giữ dữ liệu vô hạn.", "uber-2024-pinot-xoa-upsert"),
  (2021, "4. Điều chỉnh", "API gateway hơn 1.500 endpoint nghẽn ở sinh code và merge conflict: chỉ land config, sinh code tăng dần, tách pipeline.", "uber-2021-scale-api-gateway"),
  ],
 " API gateway chung cho mọi app từng nghẽn ở build và merge conflict, nên từ 2021 chỉ config được land [[uber-2021-scale-api-gateway]]. Năm 2024, lần nâng M3DB đầu tiên sau ba năm vẫn mất dữ liệu dù đã test bằng shadow traffic [[uber-2024-nang-cap-m3db]], còn Pinot có cách xoá thật key trong bảng upsert để giữ dữ liệu vô hạn [[uber-2024-pinot-xoa-upsert]]."),
 ("pinterest", [
  (2018, "3. Quy mô lớn", "Goku, TSDB in-memory bằng C++, thay OpenTSDB trên HBase: nén Gorilla, inverted index, gộp tại node.", "pinterest-2018-goku"),
  ],
 " Năm 2018, metric rời OpenTSDB sang TSDB in-memory tự viết Goku [[pinterest-2018-goku]]."),
 ("netflix", [
  (2012, "3. Quy mô lớn", "Atlas: metric nhiều chiều trong RAM, cluster chia theo tuổi, hơn 1,2 tỉ time series.", "netflix-2014-atlas"),
  (2024, "3. Quy mô lớn", "TimeSeries Abstraction: một bảng Cassandra mỗi khoảng thời gian, xoá bằng drop bảng; gần 15 triệu event/giây lúc đỉnh.", "netflix-2024-timeseries-abstraction"),
  ],
 " Metric của Netflix nằm trong Atlas từ 2012, hệ in-memory đặt khôi phục dịch vụ trên giữ đủ dữ liệu [[netflix-2014-atlas]]. Tới 2024, cách chia event theo thời gian trên Cassandra thành một service chung cho mọi team [[netflix-2024-timeseries-abstraction]]."),
 ("zalando", [
  (2018, "4. Điều chỉnh", "Gom nhiều BFF về một GraphQL chung, không có logic nghiệp vụ, tách deploy web và app; hơn 80% ca dùng web.", "zalando-2021-graphql-ubff"),
  ],
 " Từ 2018 các BFF riêng được gom về một GraphQL chung vì web và app hiện dữ liệu khác nhau [[zalando-2021-graphql-ubff]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 86 (2026-12-28): topic blast radius, feature flag/dynamic config, cron; 15 bài của 12 công ty, công ty mới: grafana
C.update({
"grafana": ("Grafana Labs", "Nhà cung cấp nền tảng observability, chạy Grafana Cloud. Nguồn duy nhất trong wiki (2021) kể Cortex, hệ lưu metric multi-tenant: cluster lên hàng trăm node thì hai node hỏng cùng lúc ảnh hưởng mọi tenant, nên mỗi tenant được giao một nhóm node riêng [[grafana-2021-shuffle-sharding-cortex]].", [
 (2021, "3. Quy mô lớn", "Shuffle sharding trong Cortex: số node mỗi tenant tỉ lệ số series, chọn bằng mô phỏng.", "grafana-2021-shuffle-sharding-cortex"),
]),
})
for k, add, story in [
 ("amazon", [
  (2020, "3. Quy mô lớn", "Route 53 cho mỗi domain bốn trong 2.048 name server ảo; DDoS vào một domain không lan sang domain khác.", "amazon-2020-shuffle-sharding-route-53"),
  (2020, "3. Quy mô lớn", "Static stability: cấp sẵn công suất cho lúc mất một AZ, data plane chạy tiếp khi control plane hỏng.", "amazon-2020-static-stability-az"),
  ],
 " Về fault isolation, bài khoảng năm 2020 kể Route 53 dùng shuffle sharding để mỗi khách có một tổ hợp server riêng [[amazon-2020-shuffle-sharding-route-53]], và EC2 được thiết kế để mất một AZ hay control plane mà không phải tạo gì mới [[amazon-2020-static-stability-az]]."),
 ("doordash", [
  (2024, "4. Điều chỉnh", "Zone-aware routing trong service mesh; đo byte thì thấy phần lớn traffic trong mesh đi tới Iguazu, dời nó vào cùng cell.", "doordash-2024-zone-aware-routing"),
  ],
 " Năm 2024 DoorDash giữ traffic trong cùng AZ để giảm phí truyền dữ liệu, và phải dời chính Iguazu vào cell của client mới thấy kết quả [[doordash-2024-zone-aware-routing]]."),
 ("cloudflare", [
  (2025, "3. Quy mô lớn", "Outage 18/11: file feature sinh tự động to gấp đôi, lan toàn network, proxy panic; khôi phục hết sau gần sáu giờ.", "cloudflare-2025-outage-18-11-feature-file"),
  (2025, "3. Quy mô lớn", "Outage 5/12: killswitch qua config toàn cục chạm lỗi nil trong proxy cũ; khoảng 28% traffic HTTP, 25 phút.", "cloudflare-2025-outage-5-12-killswitch"),
  ],
 " Cuối 2025 có hai outage do config lan toàn network: ngày 18/11 một file sinh tự động to gấp đôi làm proxy panic [[cloudflare-2025-outage-18-11-feature-file]], ngày 5/12 một killswitch chạm vào nhánh code chưa từng chạy [[cloudflare-2025-outage-5-12-killswitch]]."),
 ("dropbox", [
  (2017, "3. Quy mô lớn", "Stormcrow: feature gate cho mọi hệ, đẩy file JSON tới mọi server, thay đổi ra production trong 10 phút.", "dropbox-2017-stormcrow-feature-gate"),
  ],
 " Về config, bài năm 2017 kể Stormcrow, hệ feature gate đẩy config thành file tới mọi server để không phải hỏi database [[dropbox-2017-stormcrow-feature-gate]]."),
 ("github", [
  (2021, "3. Quy mô lớn", "Merge code sau feature flag, CI chạy cả build tắt và bật hết flag; bật theo repository khi đổi cách lưu dữ liệu.", "github-2021-feature-flag"),
  ],
 " Năm 2021 GitHub kể cách ship sau feature flag và cách chọn đối tượng để bật [[github-2021-feature-flag]]."),
 ("grab", [
  (2018, "2. Tăng trưởng", "SDK toggle và A/B test: kéo config từ S3, quyết định trong process, thay library đọc Redis dùng chung.", "grab-2018-feature-toggle-sdk"),
  (2024, "4. Điều chỉnh", "SDK config chia theo service, có changelog để chỉ tải phần đổi; benchmark giảm RAM tới 70%.", "grab-2024-giam-ram-sdk-config"),
  ],
 " Về config, năm 2018 Grab thay kho toggle trên Redis bằng SDK quyết định tại chỗ [[grab-2018-feature-toggle-sdk]], tới 2024 lại phải chia nhỏ config vì mỗi service giữ cả bản hơn 100 MB [[grab-2024-giam-ram-sdk-config]]."),
 ("uber", [
  (2021, "3. Quy mô lớn", "Flipr: hơn 350.000 property cho hơn 700 service, giao qua gateway và host agent ghi xuống đĩa.", "uber-2021-flipr-dynamic-config"),
  ],
 " Config động nằm trong Flipr (bài khoảng năm 2021), được giao qua host agent ghi xuống đĩa để service chạy tiếp khi Flipr sập [[uber-2021-flipr-dynamic-config]]."),
 ("gitlab", [
  (2021, "2. Tăng trưởng", "Đổi port HAProxy ở staging mà traffic vẫn đi port cũ: file state ghi đè config; tìm ra bằng opensnoop.", "gitlab-2021-haproxy-state-file"),
  ],
 " Năm 2021 một thay đổi port trong HAProxy không có tác dụng vì file state ghi đè config [[gitlab-2021-haproxy-state-file]]."),
 ("google", [
  (2016, "3. Quy mô lớn", "Cron phân tán: ba replica với Paxos, chỉ leader khởi chạy, thà bỏ một lần còn hơn chạy hai lần.", "google-2016-distributed-cron"),
  ],
 " Về vận hành, sách SRE năm 2016 kể cron phân tán dùng Paxos để không chạy lặp một job [[google-2016-distributed-cron]]."),
 ("monzo", [
  (2024, "3. Quy mô lớn", "Cron service thay Kubernetes CronJob: khai báo bằng Go trong service, đăng ký lúc deploy, poll mỗi 60 giây.", "monzo-2024-cron-service"),
  ],
 " Cho lập trình viên, năm 2024 Monzo thay Kubernetes CronJob bằng một cron service gọi thẳng endpoint [[monzo-2024-cron-service]]."),
 ("inngest", [
  (2026, "3. Quy mô lớn", "Bỏ polling database cho cron: mỗi cron giữ một job chờ trong queue bền và tự đặt lần kế tiếp.", "inngest-2026-cron-bang-queue"),
  ],
 " Cùng năm 2026, cron scheduler được chuyển từ polling database sang chính queue của họ [[inngest-2026-cron-bang-queue]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 87 (2026-12-28): topic geospatial, collaborative editing, embedded database/local-first; 13 bài của 7 công ty, không có công ty mới
LABEL[("notion", 2025, "notion-2026-crdt-soan-thao")] = "2025→2026"
LABEL[("canva", 2020, "canva-2024-con-tro-chuot-realtime")] = "2020→2024"
LABEL[("dropbox", 2016, "dropbox-2020-viet-lai-sync-engine")] = "2016→2020"
for k, add, story in [
 ("uber", [
  (2016, "2. Tăng trưởng", "Geofence: lọc theo thành phố rồi quét tuần tự, dữ liệu nằm trọn trong RAM mỗi máy; 170.000 QPS trên 40 máy.", "uber-2016-geofence-go"),
  (2018, "3. Quy mô lớn", "H3: lưới lục giác nhiều cỡ cho tính giá và phân tích, open source.", "uber-2018-h3"),
  ],
 " Về vị trí, năm 2016 Uber tra geofence bằng cách lọc theo thành phố rồi quét tuần tự [[uber-2016-geofence-go]], năm 2018 open source H3, lưới lục giác dùng để tính giá theo khu [[uber-2018-h3]]."),
 ("grab", [
  (2020, "4. Điều chỉnh", "Pharos: tìm tài xế gần nhất theo đồ thị đường trong RAM; p99 10 ms ghi, 50 ms tìm.", "grab-2020-pharos"),
  ],
 " Cuối 2020, Pharos tìm tài xế theo đồ thị đường thay vì đường chim bay [[grab-2020-pharos]]."),
 ("doordash", [
  (2020, "4. Điều chỉnh", "Dispatch đổi từ thuật toán Hungarian sang solver tối ưu; chạy song song so kết quả, khớp hơn 99% rồi đổi.", "doordash-2020-dasher-dispatch"),
  ],
 " Từ năm 2020, dispatch dùng solver thương mại để ghép nhiều đơn vào một chuyến [[doordash-2020-dasher-dispatch]]."),
 ("figma", [
  (2019, "2. Tăng trưởng", "Multiplayer: server định thứ tự, giá trị tới sau thắng ở mức property; mượn ý CRDT, bỏ OT.", "figma-2019-multiplayer"),
  (2022, "3. Quy mô lớn", "Journal trên DynamoDB cho multiplayer: 95% thay đổi được lưu trong khoảng 600 ms, thay cho mất tới 60 giây khi sập.", "figma-2022-multiplayer-journal"),
  ],
 " Hệ multiplayer (bài 2019) để server định thứ tự thay cho OT [[figma-2019-multiplayer]], năm 2022 được thêm journal để server sập không mất tới một phút làm việc [[figma-2022-multiplayer-journal]]."),
 ("notion", [
  (2025, "4. Điều chỉnh", "CRDT cho văn bản, lên production tháng 7/2025; xử lý được khi block đang sửa bị tách.", "notion-2026-crdt-soan-thao"),
  (2025, "3. Quy mô lớn", "Chế độ offline: SQLite từ cache thành kho bền, ghi từng lý do giữ một trang.", "notion-2025-offline-mode"),
  (2024, "3. Quy mô lớn", "SQLite WASM trong trình duyệt: nhiều tab cùng ghi làm hỏng file nên chỉ một tab được mở; chuyển trang nhanh hơn 20%.", "notion-2024-wasm-sqlite"),
  ],
 " Ở client, năm 2024 Notion đưa cache SQLite lên trình duyệt với một tab duy nhất được mở file [[notion-2024-wasm-sqlite]]. Từ tháng 7/2025, văn bản dùng CRDT thay cho luật người sau thắng [[notion-2026-crdt-soan-thao]], cùng năm đó cache SQLite trên máy trở thành kho offline [[notion-2025-offline-mode]]."),
 ("canva", [
  (2021, "3. Quy mô lớn", "WebSocket gateway với RSocket: một connection cho mọi tính năng realtime, backpressure theo channel.", "canva-2021-rsocket-gateway"),
  (2020, "3. Quy mô lớn", "Con trỏ chuột realtime: Redis PubSub 100.000 cập nhật/giây, rồi WebRTC nối thẳng client.", "canva-2024-con-tro-chuot-realtime"),
  ],
 " Về realtime, năm 2021 Canva dồn mọi luồng vào một WebSocket gateway [[canva-2021-rsocket-gateway]], rồi chuyển con trỏ chuột từ Redis PubSub sang WebRTC (bài 2024) [[canva-2024-con-tro-chuot-realtime]]."),
 ("dropbox", [
  (2016, "4. Điều chỉnh", "Viết lại sync engine bằng Rust trong bốn năm vì data model cũ không có ID cho file.", "dropbox-2020-viet-lai-sync-engine"),
  (2020, "4. Điều chỉnh", "Test sync engine bằng mô phỏng ngẫu nhiên tái hiện được từ seed, hàng chục triệu lượt mỗi đêm.", "dropbox-2020-test-sync-engine"),
  ],
 " Sync engine trên desktop được viết lại từ 2016 tới 2020 vì data model cũ không có ID cho file [[dropbox-2020-viet-lai-sync-engine]], kèm hệ test ngẫu nhiên tái hiện được từ một seed [[dropbox-2020-test-sync-engine]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 88 (2026-12-28): topic data placement, counter/aggregation gần đúng, compression; 15 bài của 10 công ty, không có công ty mới
LABEL[("netflix", 2016, "netflix-2017-content-popularity")] = "2016→2017"
for k, add, story in [
 ("linkedin", [
  (2026, "3. Quy mô lớn", "HDFS đặt ba replica theo upgrade domain; dời hơn 3 exabyte cùng nhịp vá OS, bảo trì không còn phải copy dữ liệu.", "linkedin-2026-hdfs-block-placement"),
  (2021, "4. Điều chỉnh", "Theta sketch trong Pinot để ước lượng số người ở giao nhiều tập; từ gần 1 TB còn 120 GB.", "linkedin-2021-theta-sketch"),
  (2015, "3. Quy mô lớn", "Nén HTTP bằng từ điển chung (SDCH): nhỏ hơn gzip thêm 24%, sinh từ điển mất 7 giờ.", "linkedin-2015-sdch"),
  ],
 " Năm 2015, đội traffic thử nén HTTP bằng từ điển chung [[linkedin-2015-sdch]]. Năm 2021, việc ước lượng số người của chiến dịch quảng cáo chuyển sang theta sketch trong Pinot [[linkedin-2021-theta-sketch]]. Năm 2026, HDFS đặt replica theo nhóm bảo trì để vá máy mà không phải copy dữ liệu [[linkedin-2026-hdfs-block-placement]]."),
 ("netflix", [
  (2016, "3. Quy mô lớn", "Open Connect đặt và nhân bản nội dung theo độ phổ biến của từng file, cùng hiệu quả với 50% dung lượng.", "netflix-2017-content-popularity"),
  (2024, "4. Điều chỉnh", "Counter dùng chung: loại rẻ trên cache, loại bền ghi từng event rồi cộng ở nền; 75.000 request/giây.", "netflix-2024-distributed-counter"),
  ],
 " CDN của Netflix từ 2016 xếp hạng nội dung theo từng file thay vì từng phim [[netflix-2017-content-popularity]], còn service counter năm 2024 dựng trên kho event theo thời gian và cộng dồn ở nền [[netflix-2024-distributed-counter]]."),
 ("atlassian", [
  (2021, "3. Quy mô lớn", "Data residency: mỗi tenant có realm, dời giữa region bằng thêm trước, xoá sau.", "atlassian-2021-data-residency"),
  ],
 " Về multi-region, năm 2021 Atlassian cho khách chọn nơi đặt dữ liệu và dời tenant theo cách copy hết rồi mới xoá [[atlassian-2021-data-residency]]."),
 ("reddit", [
  (2017, "3. Quy mô lớn", "Đếm lượt xem gần realtime bằng HyperLogLog trong Redis, lưu xuống Cassandra.", "reddit-2017-view-counting"),
  ],
 " Năm 2017, Reddit đếm lượt xem từng bài bằng HyperLogLog, chấp nhận lệch vài phần trăm [[reddit-2017-view-counting]]."),
 ("pinterest", [
  (2018, "3. Quy mô lớn", "Aperture: giữ event theo bucket thời gian trên RocksDB, dedup và đếm lúc đọc cho quảng cáo.", "pinterest-2018-dem-hanh-dong-quang-cao"),
  ],
 " Cùng năm đó hệ quảng cáo có service đếm hành động riêng, giữ event gốc và đếm lúc đọc [[pinterest-2018-dem-hanh-dong-quang-cao]]."),
 ("cloudflare", [
  (2020, "1. Khởi đầu", "Bloom filter không vừa L3 cache bị thay bằng hash table; từ hơn hai phút xuống 2,1 giây.", "cloudflare-2020-bloom-filter-cham"),
  ],
 " Ở cỡ một máy, năm 2020 một kỹ sư kể vì sao bloom filter thua hash table khi không vừa CPU cache [[cloudflare-2020-bloom-filter-cham]]."),
 ("uber", [
  (2024, "3. Quy mô lớn", "Đếm số chuyến theo thời điểm trên Pinot, 50 tỉ dòng; bloom filter theo segment, p99 khoảng 1 giây.", "uber-2024-dem-chuyen-bang-pinot"),
  (2016, "2. Tăng trưởng", "Chọn MessagePack với zlib cho Schemaless sau khi thử mọi cặp; mỗi chuyến nhỏ đi 86%.", "uber-2016-nen-json-schemaless"),
  ],
 " Đầu 2016, dữ liệu chuyến đi trong Schemaless được nén bằng MessagePack và zlib [[uber-2016-nen-json-schemaless]]. Năm 2024, một team dùng Pinot để đếm số chuyến của từng người và phải thêm bloom filter mới chịu được tải [[uber-2024-dem-chuyen-bang-pinot]]."),
 ("grab", [
  (2025, "2. Tăng trưởng", "Đếm lượt dùng chiến dịch trong RAM rồi ghi gộp; CPU database chính từ 35% còn 18%.", "grab-2025-counter-trong-ram"),
  (2026, "3. Quy mô lớn", "Counter Service chuyển sang Aerospike với schema một record mỗi counter; p99 đọc giảm khoảng 50%.", "grab-2026-counter-storage"),
  ],
 " Về đếm, năm 2025 Grab cộng lượt dùng chiến dịch trong RAM thay vì đổi database [[grab-2025-counter-trong-ram]], năm 2026 Counter Service chống gian lận chuyển sang Aerospike với schema mới [[grab-2026-counter-storage]]."),
 ("gocardless", [
  (2020, "2. Tăng trưởng", "Nén log JSON qua Pub/Sub còn 12%; nén WAL để replica khỏi đứng.", "gocardless-2020-nen-pubsub"),
  ],
 " Cuối 2020, một đội kể cách nén tin Pub/Sub để giảm chi phí khi migrate log [[gocardless-2020-nen-pubsub]]."),
 ("dropbox", [
  (2020, "4. Điều chỉnh", "Broccoli: Brotli nén song song trước khi sync; upload p50 nhanh hơn khoảng 35%.", "dropbox-2020-broccoli"),
  ],
 " Cùng đợt đó, file được nén bằng một biến thể Brotli trước khi sync [[dropbox-2020-broccoli]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 89 (2026-12-28): topic đồng hồ, hardware failure/data corruption, deprecation/technical debt; 15 bài của 12 công ty, công ty mới: rubrik
C.update({
"rubrik": ("Rubrik", "Nhà cung cấp backup và bảo mật dữ liệu. Nguồn duy nhất trong wiki (2026) kể hơn một năm truy tìm dữ liệu không giải mã được, cuối cùng ra một lệnh CPU tính sai trên một máy cloud [[rubrik-2026-cpu-tinh-sai]].", [
 (2024, "3. Quy mô lớn", "Assertion trong production và cordon node dẫn tới lệnh PCLMULQDQ tính sai một bit; dữ liệu cứu được nhờ hash lưu riêng.", "rubrik-2026-cpu-tinh-sai"),
]),
})
LABEL[("dropbox", 2020, "dropbox-2022-clock-skew-passwords")] = "2020→2022"
LABEL[("cloudflare", 2017, "cloudflare-2018-loi-cpu-broadwell")] = "2017→2018"
for k, add, story in [
 ("cloudflare", [
  (2017, "3. Quy mô lớn", "Giây nhuận làm DNS server panic; 0,2% query lỗi lúc đỉnh.", "cloudflare-2017-leap-second-dns"),
  (2017, "3. Quy mô lớn", "Core dump vô lý mỗi ngày được truy ra lỗi của CPU Broadwell, sửa bằng microcode.", "cloudflare-2018-loi-cpu-broadwell"),
  ],
 " Đầu 2017, một giây nhuận làm DNS server panic vì code tin rằng thời gian không lùi [[cloudflare-2017-leap-second-dns]]. Cùng năm đó, việc điều tra mọi crash dẫn tới một lỗi nằm trong CPU [[cloudflare-2018-loi-cpu-broadwell]]."),
 ("cockroach-labs", [
  (2016, "3. Quy mô lớn", "(Nhà cung cấp) Serializable không cần atomic clock: khoảng không chắc chắn và chạy lại khi đọc.", "cockroach-2016-khong-can-atomic-clock"),
  ],
 " Từ 2016, CockroachDB xử lý lệch giờ bằng cách cho giao dịch đọc lại, thay vì chờ khi ghi như Spanner [[cockroach-2016-khong-can-atomic-clock]]."),
 ("dropbox", [
  (2020, "2. Tăng trưởng", "Dropbox Passwords chuyển từ so timestamp sang three-way merge vì giờ của thiết bị lệch.", "dropbox-2022-clock-skew-passwords"),
  (2016, "3. Quy mô lớn", "Magic Pocket chạy sáu verifier liên tục, chiếm hơn 50% tải đĩa và database.", "dropbox-2016-pocket-watch"),
  ],
 " Để giữ dữ liệu trong Magic Pocket, năm 2016 hơn nửa tải đĩa dành cho việc tự kiểm tra [[dropbox-2016-pocket-watch]]. Ở Dropbox Passwords, bản gộp theo timestamp bị thay bằng three-way merge vì giờ của thiết bị lệch [[dropbox-2022-clock-skew-passwords]]."),
 ("stripe", [
  (2024, "3. Quy mô lớn", "Test clock: tua thời gian của subscription theo event để thử tích hợp Billing.", "stripe-2024-test-clock"),
  (2017, "3. Quy mô lớn", "Phiên bản API theo ngày; mỗi breaking change là một module chuyển đổi, giữ mọi bản từ 2011.", "stripe-2017-api-versioning"),
  ],
 " Về API, năm 2017 Stripe vẫn giữ mọi phiên bản từ 2011 nhờ các module chuyển đổi [[stripe-2017-api-versioning]]. Năm 2024, Stripe kể cách làm test clock, cho khách tua thời gian để thử hoá đơn [[stripe-2024-test-clock]]."),
 ("yelp", [
  (2018, "3. Quy mô lớn", "Kiểm dữ liệu MySQL và Redshift bằng MinHash theo partition, báo cáo hằng ngày.", "yelp-2018-black-box-auditing"),
  ],
 " Năm 2018, pipeline từ MySQL sang Redshift được kiểm bằng cách đo độ giống của hai đầu [[yelp-2018-black-box-auditing]]."),
 ("redpanda", [
  (2026, "4. Điều chỉnh", "(Nhà cung cấp) Compaction của Kafka xoá tombstone theo giờ gây lệch replica; Redpanda phối hợp giữa các replica.", "redpanda-2026-kafka-compaction-lech-replica"),
  ],
 " Giữa năm 2026, Redpanda công bố cách tái hiện lỗi lệch replica do compaction của Kafka và cách họ tránh nó [[redpanda-2026-kafka-compaction-lech-replica]]."),
 ("github", [
  (2015, "3. Quy mô lớn", "Thay code merge bằng libgit2; Scientist so hai bản trên hàng chục triệu merge.", "github-2015-scientist-merge"),
  ],
 " Cuối 2015, GitHub thay phần merge bằng cách chạy song song hai bản với Scientist [[github-2015-scientist-merge]]."),
 ("linkedin", [
  (2017, "3. Quy mô lớn", "Tắt service frontend inbox-war từ 2009, từng endpoint, gần bốn tháng.", "linkedin-2017-khai-tu-inbox-war"),
  ],
 " Đầu 2017, một kỹ sư kể việc tắt service tin nhắn cũ theo từng endpoint [[linkedin-2017-khai-tu-inbox-war]]."),
 ("shopify", [
  (2020, "3. Quy mô lớn", "Rút dần cài đặt khỏi class Shop hơn 3.000 dòng bằng strangler fig.", "shopify-2020-strangler-fig"),
  ],
 " Năm 2020, class Shop hơn 3.000 dòng trong monolith được rút dần bằng strangler fig [[shopify-2020-strangler-fig]]."),
 ("uber", [
  (2020, "3. Quy mô lớn", "Piranha tự sinh diff xoá feature flag hết hạn; khoảng 2.000 flag đã xoá trên Android và iOS.", "uber-2020-piranha-xoa-flag"),
  ],
 " Năm 2020, Uber open source Piranha, công cụ tự sinh diff xoá feature flag hết hạn [[uber-2020-piranha-xoa-flag]]."),
 ("zalando", [
  (2021, "3. Quy mô lớn", "Phiên trực nợ kỹ thuật hằng tuần của team Merchant Orders; backlog hơn 70 ticket bắt đầu giảm.", "zalando-2021-technical-debt"),
  ],
 " Năm 2021, một team đưa việc dọn nợ kỹ thuật thành phiên trực hằng tuần [[zalando-2021-technical-debt]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 90 (2026-12-28): topic audit log, supply chain, cloud migration; 16 bài của 16 công ty, công ty mới: harness, epilot, posthog, tanstack
C.update({
"harness": ("Harness", "Nền tảng CI/CD và feature flag. Nguồn duy nhất trong wiki viết ở Split năm 2020, nay nằm trên blog Harness: bài học thiết kế audit log cho khách enterprise, khi log đã ghi ra thì không đổi được nữa [[harness-2020-audit-log-la-mai-mai]].", [
 (2020, "2. Tăng trưởng", "Split thống nhất cấu trúc audit log, thêm log quản trị và webhook.", "harness-2020-audit-log-la-mai-mai"),
]),
"epilot": ("epilot", "SaaS chạy serverless trên AWS. Nguồn duy nhất trong wiki (2024) kể cách dựng audit log từ event của API Gateway, sau khi không trả lời được khách ai đã xoá cấu hình [[epilot-2024-audit-log-clickhouse]].", [
 (2024, "2. Tăng trưởng", "Audit log qua middleware chung, SQS, Lambda và ClickHouse.", "epilot-2024-audit-log-clickhouse"),
]),
"posthog": ("PostHog", "Nền tảng analytics open source. Nguồn duy nhất trong wiki là postmortem cuối 2025: một pull request từ bên ngoài lấy được token của bot, và package npm của PostHog thành một điểm xuất phát của worm Shai-Hulud 2.0 [[posthog-2025-shai-hulud]].", [
 (2025, "2. Tăng trưởng", "Package npm bị đăng bản độc hại do workflow chạy code của pull request có kèm secret.", "posthog-2025-shai-hulud"),
]),
"tanstack": ("TanStack", "Bộ thư viện JavaScript open source. Nguồn duy nhất trong wiki là postmortem tháng 5/2026: cache của CI bị đầu độc làm workflow phát hành đăng 84 version độc hại, dù không token npm nào bị đánh cắp [[tanstack-2026-npm-compromise]].", [
 (2026, "2. Tăng trưởng", "84 version độc hại của 42 package lên npm qua cache của GitHub Actions và token OIDC.", "tanstack-2026-npm-compromise"),
]),
})
LABEL[("spotify", 2015, "spotify-2019-roi-data-center-gcp")] = "2015→2018"
for k, add, story in [
 ("slack", [
  (2016, "3. Quy mô lớn", "go-audit thu syscall của khoảng 5.500 instance về một nơi để phát hiện xâm nhập.", "slack-2016-syscall-audit"),
  ],
 " Từ 2016, team bảo mật đã thu syscall của mọi server về một nơi bằng go-audit [[slack-2016-syscall-audit]]."),
 ("netflix", [
  (2018, "3. Quy mô lớn", "Phát hiện credential EC2 bị dùng ngoài máy gốc, chỉ bằng CloudTrail.", "netflix-2018-phat-hien-lo-credential-aws"),
  ],
 " Năm 2018, team bảo mật công bố cách dùng CloudTrail để phát hiện credential bị lấy cắp [[netflix-2018-phat-hien-lo-credential-aws]]."),
 ("cloudflare", [
  (2025, "3. Quy mô lớn", "Audit log ghi tự động tại API Gateway; độ phủ từ 75% lên 95%.", "cloudflare-2025-audit-log-tu-dong"),
  ],
 " Đầu 2025, việc ghi audit log chuyển từ từng team sang API Gateway [[cloudflare-2025-audit-log-tu-dong]]."),
 ("go", [
  (2022, "3. Quy mô lớn", "Thiết kế module và Checksum Database để dependency độc hại khó lan.", "go-2022-chong-supply-chain"),
  ],
 " Năm 2022, nhóm Go giải thích vì sao toolchain không tự nâng version và không chạy code lúc cài [[go-2022-chong-supply-chain]]."),
 ("shopify", [
  (2022, "3. Quy mô lớn", "Vá dependency confusion cho khoảng 600 ứng dụng Ruby bằng plugin Bundler và CLI trên CI.", "shopify-2022-dependency-confusion"),
  ],
 " Đầu 2022, khoảng 600 ứng dụng Ruby được vá dependency confusion bằng công cụ tự mở pull request [[shopify-2022-dependency-confusion]]."),
 ("lyft", [
  (2022, "3. Quy mô lớn", "Graph các container image cho biết lỗ hổng đến từ image cha nào; chỉ quét thứ đang chạy.", "lyft-2022-vulnerability-cascade"),
  ],
 " Năm 2022, team bảo mật dùng graph để lần lỗ hổng tới đúng image cha đã mang nó vào [[lyft-2022-vulnerability-cascade]]."),
 ("zalando", [
  (2023, "3. Quy mô lớn", "SBOM của mọi ứng dụng được deploy nằm trong data lake.", "zalando-2023-sbom"),
  ],
 " Năm 2023, SBOM của mọi ứng dụng vào data lake để biết ngay ai dính một lỗ hổng [[zalando-2023-sbom]]."),
 ("capitalone", [
  (2017, "3. Quy mô lớn", "Backend mobile lên AWS theo từng nấc traffic, từ 1% tới 50% rồi thêm region.", "capitalone-2017-mobile-len-aws"),
  ],
 " Trước đó, năm 2017 họ kể việc đưa backend mobile lên AWS theo từng phần trăm traffic [[capitalone-2017-mobile-len-aws]]."),
 ("spotify", [
  (2015, "3. Quy mô lớn", "Dời 2.000 service sang GCP bằng lift and shift và sprint hai tuần; đóng bốn data center.", "spotify-2019-roi-data-center-gcp"),
  ],
 " Trước tất cả những việc đó, từ 2015 tới 2018 Spotify dời khỏi bốn data center sang GCP [[spotify-2019-roi-data-center-gcp]]."),
 ("atlassian", [
  (2020, "3. Quy mô lớn", "Identity Platform rời data center: business logic đi trước, dữ liệu là pha riêng.", "atlassian-2020-identity-len-aws"),
  ],
 " Năm 2020, họ kể cách dời Identity Platform lên AWS, code trước và dữ liệu sau [[atlassian-2020-identity-len-aws]]."),
 ("airbnb", [
  (2021, "4. Điều chỉnh", "Gắn chi phí AWS với từng chủ và mua Savings Plan tập trung; chi phí hosting giảm 63,5 triệu USD trong chín tháng.", "airbnb-2021-hieu-qua-chi-phi-cloud"),
  ],
 " Năm 2021, Airbnb kể cách kéo chi phí AWS xuống sau khi nó tăng nhanh hơn doanh thu [[airbnb-2021-hieu-qua-chi-phi-cloud]]."),
 ("basecamp", [
  (2023, "4. Điều chỉnh", "Ba ứng dụng cũ rời Kubernetes trên cloud về máy riêng, deploy bằng mrsk.", "basecamp-2023-roi-cloud"),
  ],
 " Đầu 2023, 37signals đưa ba ứng dụng cũ từ EKS về data center của mình, và viết mrsk để deploy [[basecamp-2023-roi-cloud]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 91 (2026-12-28): topic giao dịch phân tán, failover và replica; 15 bài của 11 công ty
for k, add, story in [
 ("vitess", [
  (2016, "3. Quy mô lớn", "Đề xuất dựng Prepare của 2PC trên MySQL bằng redo log ở proxy.", "vitess-2016-2pc-tren-mysql"),
  (2024, "3. Quy mô lớn", "Global index nhất quán không cần 2PC, nhờ commit theo thứ tự.", "vitess-2024-consistent-lookup-vindex"),
  ],
 " Năm 2016, Vitess chỉ ra có thể làm 2PC trên MySQL bằng cách để proxy giữ redo log [[vitess-2016-2pc-tren-mysql]]. Tới 2024, global index được giữ đúng bằng thứ tự commit thay cho 2PC [[vitess-2024-consistent-lookup-vindex]]."),
 ("shopify", [
  (2019, "3. Quy mô lớn", "Payment Service mới dùng idempotency key và các bước phục hồi có tên.", "shopify-2019-idempotency-graphql"),
  ],
 " Năm 2019, Payment Service chia mỗi request thành bước để retry không trừ tiền hai lần [[shopify-2019-idempotency-graphql]]."),
 ("uber", [
  (2021, "3. Quy mô lớn", "Đếm event quảng cáo exactly-once bằng Flink, Kafka và Pinot.", "uber-2021-exactly-once-quang-cao"),
  (2024, "3. Quy mô lớn", "LedgerStore phục vụ hơn 2 nghìn tỉ index, chuyển từ DynamoDB sang Docstore.", "uber-2024-ledgerstore-index"),
  (2024, "4. Điều chỉnh", "Hơn một nghìn tỉ bản ghi sổ cái rời DynamoDB sau hai năm, không downtime.", "uber-2024-dynamodb-sang-ledgerstore"),
  ],
 " Năm 2021, hệ quảng cáo của Uber Eats đếm click exactly-once bằng Flink, Kafka và Pinot [[uber-2021-exactly-once-quang-cao]]. Năm 2024, LedgerStore có hơn 2 nghìn tỉ index, chia theo mức nhất quán từng use case cần [[uber-2024-ledgerstore-index]]. Cũng trong 2024, Uber kể lại việc chuyển hơn một nghìn tỉ bản ghi sổ cái khỏi DynamoDB [[uber-2024-dynamodb-sang-ledgerstore]]."),
 ("zalando", [
  (2017, "2. Tăng trưởng", "Một team backup Kafka và ZooKeeper sang S3, tìm ra thứ tự restore đúng.", "zalando-2017-backup-kafka-zookeeper"),
  ],
 " Cuối 2017, một team thử restore ZooKeeper và phát hiện backup có sẵn không dùng lại được [[zalando-2017-backup-kafka-zookeeper]]."),
 ("github", [
  (2017, "3. Quy mô lớn", "freno: dịch vụ throttle chung cho mọi job ghi lớn vào MySQL.", "github-2017-freno-throttle"),
  (2018, "3. Quy mô lớn", "Failover MySQL qua orchestrator/raft, Consul và GLB thay cho VIP và DNS; thường 10–13 giây.", "github-2018-mysql-ha"),
  ],
 " Năm 2017, freno gom việc đo replication lag về một dịch vụ chung [[github-2017-freno-throttle]]. Năm 2018, failover MySQL chuyển từ VIP và DNS sang orchestrator, Consul và proxy [[github-2018-mysql-ha]]."),
 ("planetscale", [
  (2020, "3. Quy mô lớn", "Phân tích semi-sync: giữ được dữ liệu nhưng không ngăn split-brain.", "planetscale-2020-semi-sync-split-brain"),
  ],
 " Từ 2020, một bài phân tích của họ chỉ ra semi-sync không ngăn được split-brain [[planetscale-2020-semi-sync-split-brain]]."),
 ("yelp", [
  (2020, "3. Quy mô lớn", "Đổi primary MySQL trong vài giây bằng Orchestrator và ProxySQL.", "yelp-2020-mysql-failover"),
  ],
 " Năm 2020, việc đổi primary MySQL được tự động hoá bằng Orchestrator và ProxySQL [[yelp-2020-mysql-failover]]."),
 ("linkedin", [
  (2022, "3. Quy mô lớn", "Đưa Orchestrator vào MySQL dùng chung và sửa bốn kiểu quyết định sai.", "linkedin-2022-mysql-orchestrator"),
  ],
 " Năm 2022, team MySQL kể cách chặn Orchestrator failover nhầm khi database chỉ đang bận [[linkedin-2022-mysql-orchestrator]]."),
 ("redpanda", [
  (2023, "3. Quy mô lớn", "Chứng minh và tái hiện việc một node mất dữ liệu chưa fsync làm cả cluster mất dữ liệu.", "redpanda-2023-vi-sao-can-fsync"),
  ],
 " Năm 2023, Redpanda giải thích vì sao họ vẫn `fsync` dù đã có Raft [[redpanda-2023-vi-sao-can-fsync]]."),
 ("airbnb", [
  (2025, "3. Quy mô lớn", "Database SQL phân tán trên ba cluster Kubernetes; cluster lớn nhất 3 triệu QPS.", "airbnb-2025-distributed-db-tren-kubernetes"),
  ],
 " Năm 2025, Airbnb chạy một database SQL phân tán trải trên ba cluster Kubernetes [[airbnb-2025-distributed-db-tren-kubernetes]]."),
 ("monzo", [
  (2025, "3. Quy mô lớn", "Stand-in, nền tảng dự phòng, xử lý được thẻ và chuyển khoản.", "monzo-2025-stand-in-thanh-toan"),
  ],
 " Năm 2025, Monzo mô tả Stand-in, nền tảng dự phòng viết riêng để vẫn xử lý được thanh toán [[monzo-2025-stand-in-thanh-toan]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# đợt 92: load shedding, backpressure, message queue
for k, add, story in [
 ("uber", [
  (2023, "3. Quy mô lớn", "Cinnamon: load shedder không cấu hình, ưu tiên truyền từ edge, PID controller và priority queue.", "uber-2023-cinnamon-load-shedder"),
  (2023, "3. Quy mô lớn", "Auto-tuner của Cinnamon: inflight limit theo TCP Vegas, P90, covariance và chặn trên dưới.", "uber-2023-cinnamon-auto-tuner"),
  ],
 " Năm 2023 load shedder Cinnamon thay QALM để khỏi cấu hình tay [[uber-2023-cinnamon-load-shedder]], tự ước lượng concurrency limit [[uber-2023-cinnamon-auto-tuner]]."),
 ("linkedin", [
  (2022, "3. Quy mô lớn", "Hodor: phát hiện quá tải CPU trong JVM, cắt theo concurrency, client retry trong budget.", "linkedin-2022-hodor-overload"),
  (2022, "4. Điều chỉnh", "TopicGC xoá topic Kafka bỏ hoang bằng state machine, chặn ghi trước khi xoá.", "linkedin-2022-topicgc"),
  (2023, "4. Điều chỉnh", "Hodor thêm detector GC và thread pool, lọc bằng latency, traffic tier.", "linkedin-2023-hodor-evolution"),
  ],
 " Cho quá tải, Hodor tự phát hiện và cắt tải [[linkedin-2022-hodor-overload]], rồi thêm detector và traffic tier [[linkedin-2023-hodor-evolution]]; với Kafka, TopicGC dọn topic bỏ hoang để giảm áp lực metadata [[linkedin-2022-topicgc]]."),
 ("zalando", [
  (2024, "3. Quy mô lớn", "Hệ thông báo điều tiết tốc độ đọc từ Nakadi bằng AIMD theo mức ưu tiên.", "zalando-2024-load-shedding-aimd"),
  (2026, "3. Quy mô lớn", "Circuit breaker mở hàng giờ: HPA thu nhỏ service rồi thundering herd khi breaker đóng.", "zalando-2026-thundering-herd-circuit-breaker"),
  ],
 " Về quá tải, hệ thông báo tự điều tiết lúc đọc event [[zalando-2024-load-shedding-aimd]], và một điều tra 2026 cho thấy circuit breaker cộng autoscaling có thể tự khoá nhau [[zalando-2026-thundering-herd-circuit-breaker]]."),
 ("monzo", [
  (2024, "3. Quy mô lớn", "Rate limit phân tán co-operative: service chia lease capacity, client tự thực thi.", "monzo-2024-distributed-rate-limiting"),
  (2024, "3. Quy mô lớn", "Ordering theo partition key trong khi vẫn song song trong partition Kafka.", "monzo-2024-kafka-ordered-consumption"),
  ],
 " Năm 2024 rate limit chuyển từ per-replica sang chia quota tập trung để service autoscale được [[monzo-2024-distributed-rate-limiting]], và thư viện queue có ordering theo key [[monzo-2024-kafka-ordered-consumption]]."),
 ("github", [
  (2021, "3. Quy mô lớn", "Rate limiter của API từ Memcached sang Redis shard và replica, viết bằng Lua.", "github-2021-rate-limiter-redis"),
  ],
 " Rate limiter của API chuyển sang Redis, lộ ra hai lỗi về expiry và đồng hồ [[github-2021-rate-limiter-redis]]."),
 ("slack", [
  (2022, "3. Quy mô lớn", "Circuit breaker ở orchestration layer của CI/CD để hoãn hoặc bỏ việc khi dependency quá tải.", "slack-2022-circuit-breaker-ci"),
  ],
 " Trong CI/CD, circuit breaker ở hệ điều phối chặn incident dây chuyền [[slack-2022-circuit-breaker-ci]]."),
 ("cloudflare", [
  (2017, "3. Quy mô lớn", "Rate limiting ở edge: đếm theo PoP, sliding window xấp xỉ, đếm bất đồng bộ.", "cloudflare-2017-rate-limiting"),
  (2023, "3. Quy mô lớn", "Liveness check của Kafka consumer đo tiến độ offset, xử lý rebalance.", "cloudflare-2023-kafka-consumer-restarts"),
  ],
 " Năm 2017 rate limiting chạy ngay tại PoP bằng bộ đếm xấp xỉ [[cloudflare-2017-rate-limiting]]; năm 2023 health check của consumer Kafka chuyển sang đo tiến độ [[cloudflare-2023-kafka-consumer-restarts]]."),
 ("allegro", [
  (2024, "3. Quy mô lớn", "Truy tail latency của Kafka tới journal ext4 bằng eBPF, chuyển broker sang XFS.", "allegro-2024-kafka-tail-latency-ebpf"),
  ],
 " Năm 2024 tail latency của Kafka được truy tới journal ext4 và giải bằng XFS [[allegro-2024-kafka-tail-latency-ebpf]]."),
 ("grab", [
  (2023, "4. Điều chỉnh", "Kafka trên Kubernetes tự hồi: drain êm, tự cập nhật load balancer, đổi NVMe sang EBS.", "grab-2023-kafka-on-kubernetes"),
  ],
 " Kafka trên EKS đổi đĩa local sang EBS để thay node không cần người [[grab-2023-kafka-on-kubernetes]]."),
 ("yelp", [
  (2019, "4. Điều chỉnh", "Dời Kafka sang ZooKeeper riêng bằng cách ghép node đích vào rồi tách ensemble.", "yelp-2019-zookeeper-migration"),
  ],
 " Năm 2019 Kafka được tách sang ZooKeeper riêng mà không ngừng cluster [[yelp-2019-zookeeper-migration]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 93 (2026-12-29): topic message queue và stream processing; 12 bài của 10 công ty, công ty mới: roblox, kuaishou
C.update({
"roblox": ("Roblox", "Nền tảng game trực tuyến. Nguồn duy nhất trong wiki (2026) kể cách scale Kafka lên hơn 18 nghìn tỉ message mỗi ngày: chia cluster theo nhu cầu, gỡ bottleneck ổ đĩa và giữ một cluster trống để failover [[roblox-2026-kafka-18-nghin-ty]].", [
 (2026, "3. Quy mô lớn", "Kafka hơn 18 nghìn tỉ message mỗi ngày; RAID10 HDD → SSD và RAID0; cluster dự phòng.", "roblox-2026-kafka-18-nghin-ty"),
]),
"kuaishou": ("Kuaishou", "App video ngắn của Trung Quốc. Nguồn duy nhất trong wiki (2020) kể các chỗ Flink hỏng ở quy mô lớn: RocksDB nghẽn CPU và đĩa, và job không hồi phục được vì các nguồn đọc lệch nhau [[kuaishou-2020-flink]].", [
 (2020, "3. Quy mô lớn", "Interval join trên RocksDB cho quảng cáo; điều tốc nguồn theo watermark khi đọc lại dữ liệu cũ.", "kuaishou-2020-flink"),
]),
})
for k, add, story in [
 ("cloudflare", [
  (2022, "3. Quy mô lớn", "Messagebus: thư viện, connector và topic tạo bằng pull request để mọi team dùng Kafka.", "cloudflare-2022-messagebus-kafka"),
  ],
 " Năm 2022, Cloudflare kể cách họ bọc Kafka cho cả công ty, và lần bọc quá kín gây partition skew [[cloudflare-2022-messagebus-kafka]]."),
 ("inngest", [
  (2024, "2. Tăng trưởng", "Trạng thái function run sang Redis Cluster nhiều node trong một tuần, không downtime.", "inngest-2024-shard-redis"),
  (2024, "2. Tăng trưởng", "Queue hai tầng: mỗi function một queue, worker chọn việc bằng xáo trộn có trọng số.", "inngest-2024-queue-cong-bang"),
  ],
 " Đầu 2024, Inngest mô tả queue công bằng cho nhiều tenant mà họ tự xây [[inngest-2024-queue-cong-bang]]. Giữa 2024, họ shard Redis bằng cách chỉ cho run mới sang cluster mới [[inngest-2024-shard-redis]]."),
 ("zalando", [
  (2026, "4. Điều chỉnh", "Pipeline làm giàu dữ liệu sản phẩm: chuỗi join Flink SQL → một operator, state 235 → 56 GB.", "zalando-2026-bo-flink-sql-join"),
  ],
 " Cũng trong 2026, một pipeline khác bỏ chuỗi join của Flink SQL và hết vòng khởi động lại mỗi giờ [[zalando-2026-bo-flink-sql-join]]."),
 ("uber", [
  (2020, "3. Quy mô lớn", "Backfill pipeline session bằng chính job streaming, đọc từ Hive.", "uber-2020-kappa-backfill-hive"),
  (2020, "3. Quy mô lớn", "Kafka đa region: consumer active/active và active/passive, dịch offset qua uReplicator.", "uber-2020-kafka-da-region"),
  ],
 " Đầu 2020, pipeline gom session chạy kappa bằng cách cho Spark Streaming đọc thẳng từ Hive [[uber-2020-kappa-backfill-hive]]. Cùng năm 2020, Uber mô tả cách consumer Kafka đổi region mà không mất message [[uber-2020-kafka-da-region]]."),
 ("netflix", [
  (2018, "3. Quy mô lớn", "Keystone: khai báo trạng thái mong muốn cho hàng nghìn job streaming, mỗi job một cluster Flink.", "netflix-2018-keystone"),
  ],
 " Năm 2018, Keystone đã chạy hàng nghìn job streaming theo kiểu khai báo rồi tự đối chiếu [[netflix-2018-keystone]]."),
 ("shopify", [
  (2021, "3. Quy mô lớn", "Live map BFCM: Flink lọc trước để Cricket chỉ xử lý 1% event.", "shopify-2021-live-map-flink"),
  ],
 " Năm 2021, live map ngày BFCM được cứu bằng cách đặt Flink trước hệ streaming cũ [[shopify-2021-live-map-flink]]."),
 ("grab", [
  (2025, "4. Điều chỉnh", "Autoscale Flink bằng dự báo thay HPA; chi phí cloud giảm hơn 35%.", "grab-2025-flink-autoscale-du-doan"),
  ],
 " Năm 2025, Grab thay HPA của Flink bằng dự báo, vì chính việc scale làm tải tăng [[grab-2025-flink-autoscale-du-doan]]."),
 ("linkedin", [
  (2026, "4. Điều chỉnh", "Shuffle của Spark và Flink: Magnet → Celeborn chạy trên worker riêng.", "linkedin-2026-celeborn-shuffle"),
  ],
 " Năm 2026, shuffle của Spark và Flink rời máy tính toán sang Celeborn [[linkedin-2026-celeborn-shuffle]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 94 (2026-12-29): topic query planner và tracing; 12 bài của 11 công ty, công ty mới: clerk, honeycomb, invision, mattermost, tailor
C.update({
"clerk": ("Clerk", "Dịch vụ đăng nhập và quản lý user cho ứng dụng của khách. Nguồn duy nhất trong wiki (2026) là postmortem một lần auto analyze của Postgres lật plan và làm sập dịch vụ khoảng 90 phút [[clerk-2026-analyze-lat-plan]].", [
 (2026, "2. Tăng trưởng", "Plan flip do auto analyze; sau đó tăng statistics target, viết lại query, thêm alert.", "clerk-2026-analyze-lat-plan"),
]),
"honeycomb": ("Honeycomb", "Nhà cung cấp observability. Nguồn duy nhất trong wiki (2026) giải thích processor tail sampling thích ứng mà họ đóng góp cho OpenTelemetry Collector, kèm giới hạn khi vận hành [[honeycomb-2026-adaptive-tail-sampling]].", [
 (2026, "3. Quy mô lớn", "Adaptive tail sampling trong OpenTelemetry Collector, ghi xác suất vào TraceState.", "honeycomb-2026-adaptive-tail-sampling"),
]),
"invision": ("InVision", "Phần mềm cộng tác thiết kế. Nguồn duy nhất trong wiki (2017), từ blog cá nhân của một kỹ sư ở đây, kể một tối ưu của MySQL làm nghẽn read replica [[invision-2017-mysql-mrr]].", [
 (2017, "2. Tăng trưởng", "Multi-Range Read chọn sai index, CPU replica tăng vọt; sửa bằng derived table.", "invision-2017-mysql-mrr"),
]),
"mattermost": ("Mattermost", "Phần mềm chat khách có thể tự chạy. Nguồn duy nhất trong wiki (2020) kể hai lần sửa một query MySQL chọn sai index ở database của khách [[mattermost-2020-mysql-index-merge]].", [
 (2020, "2. Tăng trưởng", "Đổi `ORDER BY` để dẫn optimizer → index merge chậm hơn → `USE INDEX`.", "mattermost-2020-mysql-index-merge"),
]),
"tailor": ("Tailor Brands", "Nền tảng tạo thương hiệu cho doanh nghiệp nhỏ. Nguồn duy nhất trong wiki (2023) kể bảng Postgres 3 tỉ dòng chậm theo đợt vì thống kê [[tailor-2023-analyze-3-ty-dong]].", [
 (2023, "2. Tăng trưởng", "Bảng 3 tỉ dòng: 5 tháng không analyze, rồi analyze hằng tuần cũng ra plan chậm.", "tailor-2023-analyze-3-ty-dong"),
]),
})
for k, add, story in [
 ("zalando", [
  (2015, "2. Tăng trưởng", "Vá thống kê cho cột JSON để ước tính bloat đúng; sửa gốc ở Postgres 9.5.", "zalando-2015-thong-ke-cot-json"),
  ],
 " Từ 2015, team database đã phải tự thêm toán tử cho kiểu JSON để Postgres thu được thống kê [[zalando-2015-thong-ke-cot-json]]."),
 ("uber", [
  (2017, "3. Quy mô lớn", "Tracing: Merckx → TChannel → Jaeger với client bốn ngôn ngữ và agent trên mỗi host.", "uber-2017-jaeger"),
  ],
 " Đầu 2017, Uber kể đường từ Merckx tới Jaeger khi số microservice vượt 2.000 [[uber-2017-jaeger]]."),
 ("netflix", [
  (2020, "3. Quy mô lớn", "Edgar: 100% trace đường streaming, Elasticsearch → Cassandra trên EBS, tail sampling.", "netflix-2020-edgar-tracing"),
  ],
 " Năm 2020, hệ tracing của Edgar đổi kho và lọc trace để giữ đủ đường streaming với chi phí thấp hơn [[netflix-2020-edgar-tracing]]."),
 ("slack", [
  (2020, "3. Quy mô lớn", "Tracing bằng SpanEvent phẳng, query bằng SQL; 8,5 tỉ span mỗi ngày.", "slack-2020-causal-graph-tracing"),
  (2023, "3. Quy mô lớn", "Mỗi thông báo một trace, giữ 100%; phân loại ticket nhanh hơn 30%.", "slack-2023-trace-thong-bao"),
  ],
 " Năm 2020, Slack dựng tracing với format span phẳng để ai biết SQL cũng hỏi được [[slack-2020-causal-graph-tracing]]. Tới 2023, format đó được dùng để theo dấu từng thông báo [[slack-2023-trace-thong-bao]]."),
 ("grab", [
  (2021, "2. Tăng trưởng", "Archivist: service chung lưu từng quyết định của rule engine và model ML.", "grab-2021-archivist"),
  ],
 " Năm 2021, Archivist lưu vết các quyết định chống gian lận để giải thích lại được [[grab-2021-archivist]]."),
 ("linkedin", [
  (2026, "3. Quy mô lớn", "Tracing OpenTelemetry nối client với backend, gom theo lượt xem trang.", "linkedin-2026-tracing-member-journey"),
  ],
 " Cũng năm 2026, tracing được nối từ cú chạm trên app tới database bằng OpenTelemetry [[linkedin-2026-tracing-member-journey]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 95 (2026-12-29): topic LLM inference và vector search; 13 bài của 10 công ty, không có công ty mới
LABEL[("notion", 2023, "notion-2026-hai-nam-vector-search")] = "2023→2025"
LABEL[("uber", 2024, "uber-2025-opensearch-vector-ty-item")] = "2024"
for k, add, story in [
 ("mistral", [
  (2026, "3. Quy mô lớn", "Truy memory leak ở phía decode khi thử tách prefill/decode: UCX chặn mọi `mmap`; tắt hook là hết.", "mistral-2026-ro-ri-bo-nho-vllm"),
  ],
 " Cùng năm, khi thử tách prefill và decode, team truy một memory leak từ Python xuống tận thư viện truyền dữ liệu UCX [[mistral-2026-ro-ri-bo-nho-vllm]]."),
 ("pinterest", [
  (2022, "3. Quy mô lớn", "Model server từ CPU sang GPU: gộp op và copy, CUDA Graph, batch lớn; model gấp 77 lần, chi phí không đổi.", "pinterest-2022-ml-inference-gpu"),
  ],
 " Năm 2022, model gợi ý chuyển từ CPU sang GPU để chạy được kiến trúc transformer lớn hơn nhiều [[pinterest-2022-ml-inference-gpu]]."),
 ("flyio", [
  (2025, "4. Điều chỉnh", "Thu hẹp GPU Machine: developer cần LLM qua API, còn server GPU tách riêng thì dùng ít.", "flyio-2025-sai-ve-gpu"),
  ],
 " Cũng năm 2025, Fly.io thừa nhận cược GPU từ 2022 không thành và thu hẹp nó [[flyio-2025-sai-ve-gpu]]."),
 ("grab", [
  (2024, "4. Điều chỉnh", "Catwalk: admin deploy hộ → tự phục vụ → CRD → orchestrator viết bằng code; khoảng 1.400 model.", "grab-2024-catwalk-tien-hoa"),
  (2025, "4. Điều chỉnh", "Thay inference engine bằng Triton sau proxy giữ API cũ; hơn 50% deployment trong 10 ngày.", "grab-2025-catwalk-triton"),
  ],
 " Tới 2024, platform phục vụ model Catwalk đã qua năm giai đoạn, từ 8 model lên khoảng 1.400 [[grab-2024-catwalk-tien-hoa]]. Năm 2025, Catwalk đổi sang Triton mà phần lớn người dùng không phải làm gì [[grab-2025-catwalk-triton]]."),
 ("linkedin", [
  (2025, "3. Quy mô lớn", "vLLM cho hơn 50 use case: offline → async → engine v1 → server gRPC tách khỏi engine.", "linkedin-2025-vllm-serving"),
  (2025, "3. Quy mô lớn", "Speculative decoding bằng n-gram cho Hiring Assistant: throughput gần gấp 4.", "linkedin-2025-speculative-decoding"),
  (2026, "3. Quy mô lớn", "MUSE: embedding Matryoshka cho cả retrieval và ranking trên hơn 1 tỉ hồ sơ.", "linkedin-2026-muse-semantic-search"),
  ],
 " Từ cuối 2023 tới 2025, LinkedIn dựng serving layer cho LLM trên vLLM cho hơn 50 use case [[linkedin-2025-vllm-serving]]. Trên đó, Hiring Assistant dùng speculative decoding để sinh token nhanh hơn [[linkedin-2025-speculative-decoding]]. Năm 2026, search ứng viên có thêm MUSE, một embedding dùng cho cả retrieval lẫn ranking [[linkedin-2026-muse-semantic-search]]."),
 ("notion", [
  (2023, "4. Điều chỉnh", "Vector search: generation → serverless → turbopuffer; hash từng đoạn để bớt embed lại; đang chuyển embedding sang Ray.", "notion-2026-hai-nam-vector-search"),
  ],
 " Từ 11/2023, vector search cho Notion AI đổi kiến trúc nhiều lần, quy mô gấp 10 mà chi phí còn một phần mười [[notion-2026-hai-nam-vector-search]]."),
 ("uber", [
  (2024, "3. Quy mô lớn", "Prototype vector search 1,5 tỉ item trên OpenSearch: dựng index 12,5 → 2,5 giờ, P99 250 → dưới 120 ms.", "uber-2025-opensearch-vector-ty-item"),
  ],
 " Năm 2024, Uber thử vector search trên OpenSearch với 1,5 tỉ item [[uber-2025-opensearch-vector-ty-item]]."),
 ("cloudflare", [
  (2024, "3. Quy mô lớn", "Vectorize: index IVF + PQ trên R2, WAL trong Durable Object, đổi phiên bản bằng root manifest.", "cloudflare-2024-vectorize"),
  ],
 " Năm 2024, Vectorize đặt vector database trên object storage và chạy ở mọi data center [[cloudflare-2024-vectorize]]."),
 ("airbnb", [
  (2025, "3. Quy mô lớn", "Retrieval bằng embedding hai tháp cho search chỗ ở; chọn IVF thay HNSW.", "airbnb-2025-embedding-based-retrieval"),
  ],
 " Cũng năm 2025, search chỗ ở có thêm bước retrieval bằng embedding [[airbnb-2025-embedding-based-retrieval]]."),
 ("dropbox", [
  (2024, "3. Quy mô lớn", "Semantic search trong Nautilus: chọn embedding model trong 11 ứng viên, hai vector 8 bit mỗi tài liệu.", "dropbox-2024-chon-model-semantic-search"),
  ],
 " Năm 2024, Nautilus có thêm semantic search [[dropbox-2024-chon-model-semantic-search]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 96 (2026-12-29): topic incident và postmortem cùng các bài còn lại; 15 bài của 13 công ty, không có công ty mới
LABEL[("shopify", 2021, "shopify-2022-chung-chi-goc-het-han")] = "2021"
LABEL[("trivago", 2020, "trivago-2022-failover-region")] = "2020→2022"
for k, add, story in [
 ("cloudflare", [
  (2023, "3. Quy mô lớn", "Control plane và analytics gián đoạn gần hai ngày vì một data center mất điện và dependency ẩn vào Kafka, ClickHouse ở đó.", "cloudflare-2023-su-co-control-plane"),
  (2023, "3. Quy mô lớn", "Truy packet hỏng trong AF_XDP tới một race ở driver `veth` của kernel, bằng ftrace.", "cloudflare-2023-af-xdp-race"),
  ],
 " Tháng 11/2023, một data center mất điện làm lộ ra những dependency chưa ai diễn tập trong control plane [[cloudflare-2023-su-co-control-plane]]. Cùng năm, một lỗi packet hỏng dẫn team tới một race trong kernel Linux [[cloudflare-2023-af-xdp-race]]."),
 ("neon", [
  (2024, "3. Quy mô lớn", "Một pageserver chết, 17.037 project phải chuyển bằng script; storage controller tự chuyển trong vài giây.", "neon-2024-su-co-pageserver"),
  ],
 " Năm 2024, một pageserver chết cho thấy control plane kiểu queue không hợp với máy có thể hỏng, và Neon đẩy nhanh việc chuyển sang storage controller [[neon-2024-su-co-pageserver]]."),
 ("allegro", [
  (2018, "3. Quy mô lớn", "Khuyến mãi 1 złoty làm sập 20 phút: tài nguyên bị đặt trước hết dù CPU và RAM còn thừa.", "allegro-2018-su-co-khuyen-mai-1-zloty"),
  (2023, "3. Quy mô lớn", "Proxy nginx + ModSecurity treo vì mở transaction ghi khi đọc LMDB; tìm ra bằng eBPF.", "allegro-2023-lmdb-khoa-ghi-khi-doc"),
  ],
 " Năm 2018, một khuyến mãi làm site sập 20 phút vì cluster đặt trước tài nguyên quá tay [[allegro-2018-su-co-khuyen-mai-1-zloty]]. Năm 2023, Allegro kể việc truy một lock ẩn trong proxy mà metric đổ cho network [[allegro-2023-lmdb-khoa-ghi-khi-doc]]."),
 ("grab", [
  (2017, "2. Tăng trưởng", "Dữ liệu cũ tới 60 phút vì replica Redis 2.x vẫn trả key đã hết hạn.", "grab-2017-redis-key-het-han-tren-replica"),
  ],
 " Năm 2017, Grab phát hiện replica Redis trả cả key đã hết hạn [[grab-2017-redis-key-het-han-tren-replica]]."),
 ("shopify", [
  (2021, "3. Quy mô lớn", "Chứng chỉ gốc của Let's Encrypt hết hạn làm hỏng kết nối nội bộ; lock deploy giữ monolith sống.", "shopify-2022-chung-chi-goc-het-han"),
  ],
 " Tháng 9/2021, một chứng chỉ gốc hết hạn suýt làm sập toàn bộ, và việc lock deploy sớm đã chặn lại [[shopify-2022-chung-chi-goc-het-han]]."),
 ("render", [
  (2024, "3. Quy mô lớn", "Một thay đổi restart mọi workload; service có đĩa mất tới gần bốn giờ vì rate limit tháo gắn đĩa.", "render-2024-su-co-restart-toan-bo"),
  ],
 " Năm 2024, một thay đổi ở control plane restart mọi workload và kéo theo việc siết quyền, tháo gắn đĩa theo batch [[render-2024-su-co-restart-toan-bo]]."),
 ("railway", [
  (2026, "3. Quy mô lớn", "GCP khoá tài khoản; cache định tuyến hết hạn làm mọi region mất traffic, khoảng 8 giờ.", "railway-2026-gcp-khoa-tai-khoan"),
  ],
 " Tháng 5/2026, Google Cloud khoá tài khoản và Railway bắt đầu bỏ phụ thuộc của data plane vào một nhà cung cấp [[railway-2026-gcp-khoa-tai-khoan]]."),
 ("github", [
  (2020, "4. Điều chỉnh", "Bốn incident quanh cluster `mysql1`; tách bảng `abilities` bằng Vitess, tải master giảm 20%.", "github-2020-su-co-mysql1"),
  ],
 " Tháng 2/2020, bốn incident quanh cluster MySQL gốc thúc đẩy việc tách database [[github-2020-su-co-mysql1]]."),
 ("netflix", [
  (2012, "2. Tăng trưởng", "EBS suy giảm ở một zone của AWS; rút traffic khỏi zone trong 20 phút.", "netflix-2012-su-co-aws-thang-10"),
  ],
 " Tháng 10/2012, Netflix rút được một zone hỏng trong 20 phút nhờ đã diễn tập [[netflix-2012-su-co-aws-thang-10]]."),
 ("mozilla", [
  (2019, "3. Quy mô lớn", "Chi tiết kỹ thuật: thay chứng chỉ trung gian cùng public key, phát qua system add-on.", "mozilla-2019-chung-chi-add-on-chi-tiet"),
  ],
 " Bài kỹ thuật cùng năm kể cách cứu hơn 15.000 add-on mà không phải ký lại [[mozilla-2019-chung-chi-add-on-chi-tiet]]."),
 ("trivago", [
  (2020, "3. Quy mô lớn", "Định tuyến toàn cầu thay cho shard theo locale; diễn tập mất region từ hè 2021.", "trivago-2022-failover-region"),
  ],
 " Từ cuối 2020 tới 2021, trivago bỏ shard theo locale để region nào cũng thay nhau được, rồi diễn tập mất region [[trivago-2022-failover-region]]."),
 ("uber", [
  (2021, "3. Quy mô lớn", "Edge Gateway: cấu hình trên UI, sinh thành code Go; bốn tầng xử lý mỗi request.", "uber-2021-kien-truc-api-gateway"),
  ],
 " Năm 2021, Uber mô tả bên trong Edge Gateway, nơi cấu hình được sinh thành code Go [[uber-2021-kien-truc-api-gateway]]."),
 ("linkedin", [
  (2025, "4. Điều chỉnh", "FishDB (Rust) thay FollowFeed (Java): gấp đôi QPS mỗi host, phần cứng cho feed giảm 50%.", "linkedin-2025-fishdb"),
  ],
 " Năm 2025, FishDB viết bằng Rust thay FollowFeed sau gần mười năm [[linkedin-2025-fishdb]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 97 (2026-12-29): topic storage engine, backup, key-value store; 16 bài của 13 công ty, công ty mới: indeed
C.update({
"indeed": ("Indeed", "Nền tảng tìm việc. Nguồn duy nhất trong wiki (2018) kể cách bỏ qua database chung khi dữ liệu chỉ đổi theo batch: phát nguyên một bảng bất biến, dựng trên minimal perfect hash, tới từng máy cần đọc [[indeed-2018-mph-key-value-bat-bien]].", [
 (2018, "3. Quy mô lớn", "Phát bảng key-value bất biến tới từng máy, dựng trên minimal perfect hash.", "indeed-2018-mph-key-value-bat-bien"),
]),
})
for k, add, story in [
 ("linkedin", [
  (2019, "3. Quy mô lớn", "Ambry chia log thành segment để dọn object đã xoá mà không ngừng ghi.", "linkedin-2019-ambry-compaction"),
  ],
 " Năm 2019, Ambry có compaction tự động sau khi log được chia thành segment [[linkedin-2019-ambry-compaction]]."),
 ("qdrant", [
  (2025, "3. Quy mô lớn", "Gridstore thay RocksDB cho payload và sparse vector; nạp dữ liệu nhanh gấp đôi theo benchmark của họ.", "qdrant-2025-gridstore"),
  ],
 " Năm 2025, Qdrant thay RocksDB bằng engine tự viết Gridstore [[qdrant-2025-gridstore]]."),
 ("scylladb", [
  (2026, "3. Quy mô lớn", "Index của SSTable chuyển sang trie, thành mặc định từ bản 2026.2.", "scylladb-2026-trie-index"),
  ],
 " Cùng năm, index của SSTable chuyển sang trie để khỏi giữ cứng bản tóm tắt trong RAM [[scylladb-2026-trie-index]]."),
 ("shopify", [
  (2019, "3. Quy mô lớn", "Backup MySQL bằng snapshot đĩa mỗi 15 phút; RTO từ hơn 6 giờ xuống dưới 30 phút.", "shopify-2019-mysql-backup-snapshot"),
  ],
 " Năm 2019, Shopify đổi backup MySQL sang snapshot đĩa và mỗi ngày restore thử hơn một petabyte [[shopify-2019-mysql-backup-snapshot]]."),
 ("uber", [
  (2025, "3. Quy mô lớn", "Backup và restore thử liên tục cho mọi loại database; RPO còn 4–24 giờ.", "uber-2025-continuous-backup-restore"),
  (2024, "3. Quy mô lớn", "Differential backup cho MyRocks bằng pool SSTable dùng chung; giảm 45% dung lượng.", "uber-2024-myrocks-differential-backup"),
  (2023, "3. Quy mô lớn", "Thay node Cassandra tự động đạt 99,99%; repair đưa vào trong database.", "uber-2023-van-hanh-cassandra"),
  ],
 " Năm 2023, Uber kể cách sửa ba lỗi chặn automation trên hàng chục nghìn node Cassandra [[uber-2023-van-hanh-cassandra]]. Năm 2024, Uber tự làm differential backup cho MyRocks vì công cụ sẵn có không hỗ trợ [[uber-2024-myrocks-differential-backup]]. Năm 2025, Uber kể hệ điều phối backup và restore thử chung cho mọi loại database [[uber-2025-continuous-backup-restore]]."),
 ("planetscale", [
  (2024, "3. Quy mô lớn", "Mỗi shard MySQL tự backup trên máy tạm; 20 TB trong 1 giờ 39 phút.", "planetscale-2024-backup-theo-shard"),
  (2026, "3. Quy mô lớn", "Backup Postgres chia shard: WAL lấy từ archive, chỉ xin primary vài phút cuối.", "planetscale-2026-backup-song-song-postgres"),
  ],
 " Năm 2024, PlanetScale kể cách backup MySQL song song theo shard [[planetscale-2024-backup-theo-shard]]. Năm 2026, cách đó được đưa sang Postgres chia shard, và dùng luôn để thay node [[planetscale-2026-backup-song-song-postgres]]."),
 ("airbnb", [
  (2026, "4. Điều chỉnh", "Mussel v2 trên backend NewSQL thay v1; chuyển hơn một petabyte không downtime.", "airbnb-2026-mussel-v2"),
  ],
 " Mussel, key-value store cho dữ liệu dẫn xuất, được thay cả storage bên dưới mà không ngừng phục vụ [[airbnb-2026-mussel-v2]]."),
 ("dropbox", [
  (2022, "4. Điều chỉnh", "Panda: key-value store có transaction giữa Edgestore và MySQL, dời được từng range.", "dropbox-2022-panda"),
  ],
 " Năm 2022, Dropbox kể về Panda, lớp key-value có transaction chấm dứt việc tách đôi mọi máy khi hết chỗ [[dropbox-2022-panda]]."),
 ("yelp", [
  (2016, "2. Tăng trưởng", "Số liệu quảng cáo rời MySQL dùng chung sang Cassandra.", "yelp-2016-quang-cao-cassandra"),
  ],
 " Năm 2016, team quảng cáo dời số liệu từ MySQL sang Cassandra và phải học lại cách viết query [[yelp-2016-quang-cao-cassandra]]."),
 ("yahoo", [
  (2015, "3. Quy mô lớn", "Sherpa thêm tier low latency trên flash và RocksDB.", "yahoo-2015-sherpa-rocksdb"),
  ],
 " Khoảng năm 2015, key-value store Sherpa tách thành hai tier và chuyển storage sang RocksDB [[yahoo-2015-sherpa-rocksdb]]."),
 ("monzo", [
  (2019, "3. Quy mô lớn", "Vault cấp credential Cassandra ngắn hạn cho hơn 2.300 client.", "monzo-2019-cassandra-zero-trust"),
  ],
 " Năm 2019, Monzo bỏ giả định network đáng tin và cấp credential Cassandra riêng cho từng pod [[monzo-2019-cassandra-zero-trust]]."),
 ("allegro", [
  (2024, "3. Quy mô lớn", "Truy timeout Couchbase tới việc parse JSON trên một worker thread.", "allegro-2024-couchbase-sub-document"),
  ],
 " Năm 2024, Allegro lần ra vì sao autoscale lại làm Couchbase nghẽn [[allegro-2024-couchbase-sub-document]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 98 (2026-12-29): topic object storage và file system, cùng hai bài còn lại của key-value store; 12 bài của 7 công ty, công ty mới: quantcast
C.update({
"quantcast": ("Quantcast", "Công ty đo lường và quảng cáo, tác giả file system phân tán QFS. Nguồn duy nhất trong wiki (2016) kể cách đặt QFS lên S3: giữ metaserver của mình để có rename nguyên tử và thao tác thư mục nhanh, còn byte và độ bền để S3 lo [[quantcast-2016-qfs-tren-s3]].", [
 (2016, "3. Quy mô lớn", "QFS 1.2 dùng S3 làm nơi chứa block, chunkserver thành access proxy.", "quantcast-2016-qfs-tren-s3"),
]),
})
for k, add, story in [
 ("dropbox", [
  (2016, "3. Quy mô lớn", "Bên trong Magic Pocket: block bất biến, index trên MySQL chia shard, Master điều phối sửa chữa.", "dropbox-2016-ben-trong-magic-pocket"),
  (2018, "3. Quy mô lớn", "Magic Pocket chuyển sang đĩa SMR, bỏ filesystem, dùng SSD đón ghi.", "dropbox-2018-smr-magic-pocket"),
  (2026, "3. Quy mô lớn", "Thêm hai kiểu compaction sau khi một service tạo volume gần rỗng.", "dropbox-2026-compaction-magic-pocket"),
  ],
 " Cũng năm 2016, Dropbox kể cách Magic Pocket đặt block, bucket và volume, và tránh consensus phân tán tới mức có thể [[dropbox-2016-ben-trong-magic-pocket]]. Năm 2018, Magic Pocket nhận đĩa SMR chỉ ghi tuần tự, nhờ block vốn bất biến [[dropbox-2018-smr-magic-pocket]]. Năm 2026, một service mới lấp volume chưa tới 5% buộc Dropbox chia compaction thành ba kiểu [[dropbox-2026-compaction-magic-pocket]]."),
 ("yahoo", [
  (2015, "3. Quy mô lớn", "Cloud Object Store trên Ceph: nhiều cluster cỡ 3 petabyte, erasure coding 8/3.", "yahoo-2015-cloud-object-store"),
  ],
 " Cùng năm 2015, Yahoo dựng Cloud Object Store từ nhiều cluster Ceph nhỏ để chặn ảnh hưởng của việc phục hồi [[yahoo-2015-cloud-object-store]]."),
 ("netflix", [
  (2019, "3. Quy mô lớn", "MezzFS mount object S3 thành file, tự chọn cỡ buffer theo kiểu đọc.", "netflix-2019-mezzfs"),
  (2011, "2. Tăng trưởng", "Benchmark Cassandra 288 instance trên AWS, 1,1 triệu lượt ghi mỗi giây.", "netflix-2011-benchmark-cassandra"),
  ],
 " Năm 2011, Netflix dựng một cluster Cassandra 288 instance chỉ để thử cả database lẫn automation của mình [[netflix-2011-benchmark-cassandra]]. Năm 2019, MezzFS cho các worker encode đọc file hàng trăm GB trên S3 mà chỉ tải phần cần [[netflix-2019-mezzfs]]."),
 ("warpstream", [
  (2025, "3. Quy mô lớn", "Dọn file đã xoá bằng queue trong RAM kèm vòng đối chiếu cả bucket.", "warpstream-2025-don-rac-object-storage"),
  ],
 " Năm 2025, WarpStream kể cách xoá file trên object storage mà không để lại orphan file [[warpstream-2025-don-rac-object-storage]]."),
 ("line", [
  (2026, "4. Điều chỉnh", "Nối HDFS của LINE và Yahoo Japan bằng DistCP, chưa gộp thành một.", "line-2026-noi-hai-hdfs"),
  ],
 " Phía dữ liệu, hai HDFS tổng hơn một exabyte được nối bằng DistCP trước khi nghĩ tới việc gộp [[line-2026-noi-hai-hdfs]]."),
 ("uber", [
  (2023, "3. Quy mô lớn", "SSD cache trong DataNode để dùng đĩa từ 16 TB.", "uber-2023-hdfs-datanode-cache"),
  (2024, "3. Quy mô lớn", "HDFS Balancer chia nhóm theo percentile, nhanh hơn 5 lần.", "uber-2024-can-bang-hdfs-datanode"),
  (2021, "4. Điều chỉnh", "LedgerStore đổi nền từ DynamoDB sang Docstore: 250 tỉ bản ghi, khoảng 300 TB.", "uber-2021-dynamodb-sang-docstore"),
  ],
 " Năm 2021, LedgerStore rời DynamoDB sang Docstore và chứng minh bằng checksum của từng cửa sổ thời gian [[uber-2021-dynamodb-sang-docstore]]. Năm 2023, một SSD cache trong DataNode giúp HDFS chuyển sang đĩa dung lượng lớn [[uber-2023-hdfs-datanode-cache]]. Năm 2024, HDFS Balancer được sửa thuật toán để theo kịp việc tháo node liên tục [[uber-2024-can-bang-hdfs-datanode]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 99 (2026-12-29): topic consensus và consistency, cùng phần đầu của idempotency và dedup; 10 bài của 10 công ty, công ty mới: chartio, materialize, mixpanel
C.update({
"chartio": ("Chartio", "Công ty làm công cụ dashboard chạy query trên database của khách. Nguồn duy nhất trong wiki (2018) kể cách dùng lock trên Redis để nhiều server không cùng chạy một query [[chartio-2018-lock-chong-query-trung]].", [
 (2018, "2. Tăng trưởng", "Lock trên Redis theo khoá cache để gộp các query trùng.", "chartio-2018-lock-chong-query-trung"),
]),
"materialize": ("Materialize", "Nhà cung cấp database streaming. Nguồn duy nhất trong wiki (2026) kể một metastable failure do isolation SERIALIZABLE của PostgreSQL, và cách thay nó bằng một bất biến có chứng minh [[materialize-2026-log-linearizable-read-committed]].", [
 (2026, "4. Điều chỉnh", "Kho metadata trên PostgreSQL chuyển từ SERIALIZABLE sang READ COMMITTED mà vẫn linearizable.", "materialize-2026-log-linearizable-read-committed"),
]),
"mixpanel": ("Mixpanel", "Công ty phân tích sản phẩm, tự viết database cột. Nguồn duy nhất trong wiki (2019) kể cách dời việc dedup từ lúc nhận sang lúc compaction và lúc đọc [[mixpanel-2019-dedup-luc-doc]].", [
 (2019, "3. Quy mô lớn", "Dedup lúc compaction và lúc đọc, không giới hạn cửa sổ thời gian.", "mixpanel-2019-dedup-luc-doc"),
]),
})
for k, add, story in [
 ("monzo", [
  (2017, "2. Tăng trưởng", "etcd chín node trên ba zone, thay máy mà không đổi danh sách thành viên.", "monzo-2017-etcd-tu-phuc-hoi"),
  ],
 " Trước đó, năm 2017, Monzo cho mỗi node etcd một tên và một ổ đĩa cố định để Kubernetes tự hồi phục [[monzo-2017-etcd-tu-phuc-hoi]]."),
 ("zalando", [
  (2016, "2. Tăng trưởng", "Solr trên AWS không dùng ZooKeeper: ba load balancer và health check đếm document.", "zalando-2016-solr-khong-zookeeper"),
  ],
 " Năm 2016, team Recommendations đưa Solr lên AWS mà bỏ ZooKeeper, để health check quyết định máy nào phục vụ [[zalando-2016-solr-khong-zookeeper]]."),
 ("appian", [
  (2019, "3. Quy mô lớn", "Jepsen lộ ba vấn đề: leader mất chức oan, lệnh ghi lỗi mà vẫn có hiệu lực, message trùng làm hệ kẹt.", "appian-2019-jepsen-chaos-testing-phan-3"),
  ],
 " Kết quả là ba vấn đề được lộ ra, và hai trong số đó được sửa [[appian-2019-jepsen-chaos-testing-phan-3]]."),
 ("flyio", [
  (2022, "4. Điều chỉnh", "Một Consul toàn cầu sinh hơn 10 Gbps traffic; thêm `attache`, chuyển tải và sức khoẻ sang gossip.", "flyio-2022-consul-toan-cau"),
  ],
 " Năm 2022, Fly.io kể vì sao một Consul toàn cầu không hợp với platform của họ [[flyio-2022-consul-toan-cau]]."),
 ("neon", [
  (2022, "2. Tăng trưởng", "Replicate WAL sang safekeeper theo Paxos, bầu cử theo Raft.", "neon-2022-paxos-thay-raft"),
  ],
 " Năm 2022, Neon giải thích vì sao compute không có đĩa thì hợp với Paxos hơn Raft [[neon-2022-paxos-thay-raft]]."),
 ("redpanda", [
  (2022, "3. Quy mô lớn", "Đổi thành viên Raft theo thứ tự thêm trước, bớt sau.", "redpanda-2022-raft-reconfiguration"),
  ],
 " Năm 2022, Redpanda sửa cách đổi thành viên Raft để partition không mất khả năng chịu lỗi giữa chừng [[redpanda-2022-raft-reconfiguration]]."),
 ("segment", [
  (2017, "3. Quy mô lớn", "Dedup event bằng Kafka và RocksDB, cửa sổ bốn tuần, thay Memcached.", "segment-2017-dedup-kafka-rocksdb"),
  ],
 " Năm 2017, việc bỏ event trùng rời Memcached sang RocksDB trên từng worker Kafka [[segment-2017-dedup-kafka-rocksdb]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 100 (2026-12-29): topic RPC và schema evolution, cùng hai bài cuối của idempotency và dedup; 9 bài của 7 công ty, công ty mới: deliveroo
C.update({
"deliveroo": ("Deliveroo", "Công ty giao đồ ăn. Nguồn duy nhất trong wiki (2019) kể nền tảng event trên Kafka dùng schema Protobuf, với CI giữ tương thích và một API chặn message sai topic [[deliveroo-2019-protobuf-schema-kafka]].", [
 (2019, "2. Tăng trưởng", "Mọi topic Kafka dùng schema Protobuf; ghi qua Producer API có kiểm schema.", "deliveroo-2019-protobuf-schema-kafka"),
]),
})
for k, add, story in [
 ("warpstream", [
  (2024, "3. Quy mô lớn", "Compacted topic trên object storage: hai lượt đọc bằng hai stream, mỗi file hai GET.", "warpstream-2024-compacted-topic-hai-luot-doc"),
  (2023, "2. Tăng trưởng", "Idempotent producer không cần leader: metadata store bỏ batch trùng lúc commit.", "warpstream-2023-idempotent-producer"),
  ],
 " Năm 2024, WarpStream kể cách làm compacted topic mà không trả thêm GET cho mỗi partition [[warpstream-2024-compacted-topic-hai-luot-doc]]. Trước đó, năm 2023, idempotent producer được làm bằng cách cứ ghi batch trùng rồi bỏ lúc commit metadata [[warpstream-2023-idempotent-producer]]."),
 ("bytedance", [
  (2021, "3. Quy mô lớn", "Kitex: nhường goroutine trước `epoll_wait`, tính trước kích thước message Thrift.", "bytedance-2021-kitex-netpoll-serialization"),
  ],
 " Bài 2021 về Kitex cho thấy TP99 xấu là do scheduler của Go, và serialize chậm là do cấp phát bộ nhớ [[bytedance-2021-kitex-netpoll-serialization]]."),
 ("linkedin", [
  (2023, "4. Điều chỉnh", "Protobuf thay JSON trong Rest.li, số của field do máy sinh.", "linkedin-2023-protobuf-trong-restli"),
  (2022, "4. Điều chỉnh", "Marketing API có phiên bản, mid-tier tách API ngoài khỏi model nội bộ.", "linkedin-2022-versioning-marketing-api"),
  ],
 " Năm 2023, Rest.li đổi từ JSON sang Protobuf mà không ai phải sửa schema [[linkedin-2023-protobuf-trong-restli]]. Năm 2022, Marketing API được đánh phiên bản sau thời kỳ breaking change gần như hằng tháng [[linkedin-2022-versioning-marketing-api]]."),
 ("doordash", [
  (2020, "3. Quy mô lớn", "Feature store ở lại Redis; gộp theo entity và nén theo kiểu dữ liệu.", "doordash-2020-feature-store-redis"),
  ],
 " Năm 2020, team ML so năm database rồi ở lại Redis, và giảm RAM mỗi tỉ feature từ 298 GB xuống 112 GB [[doordash-2020-feature-store-redis]]."),
 ("cloudflare", [
  (2021, "3. Quy mô lớn", "Service DNS trên Kubernetes chuyển từ REST sang gRPC.", "cloudflare-2021-rest-sang-grpc-kubernetes"),
  ],
 " Năm 2021, team DNS đổi REST sang gRPC và thấy ứng dụng gần như không nhanh hơn, chỉ bớt các đợt latency tăng vọt [[cloudflare-2021-rest-sang-grpc-kubernetes]]."),
 ("meta", [
  (2014, "3. Quy mô lớn", "fbthrift: response lệch thứ tự, header theo từng request.", "meta-2014-fbthrift"),
  ],
 " Cũng năm 2014, Facebook open source fbthrift, bản Thrift nội bộ có response lệch thứ tự và header theo request [[meta-2014-fbthrift]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 101 (2026-12-29): topic API design và GraphQL; 9 bài của 9 công ty, không có công ty mới
for k, add, story in [
 ("slack", [
  (2017, "3. Quy mô lớn", "API chuyển từ phân trang offset sang cursor opaque.", "slack-2017-api-pagination"),
  ],
 " Năm 2017, API công khai đổi cách phân trang sang cursor opaque để lấy hết được các danh sách hàng trăm nghìn bản ghi [[slack-2017-api-pagination]]."),
 ("stripe", [
  (2020, "4. Điều chỉnh", "PaymentIntents và PaymentMethods thay Charges, Tokens, Sources; đưa ra ngoài mất gần hai năm.", "stripe-2020-payment-api-10-nam"),
  ],
 " Bài 2020 nhìn lại mười năm API thanh toán: khái niệm thiết kế cho thẻ không gánh nổi các cách trả khác, nên phải làm lại quanh một state machine [[stripe-2020-payment-api-10-nam]]."),
 ("linkedin", [
  (2023, "4. Điều chỉnh", "GraphQL thay Deco cho phần đọc của frontend, không dựng gateway.", "linkedin-2023-graphql-khong-gateway"),
  ],
 " Cũng năm 2023, GraphQL thay ngôn ngữ query tự làm Deco, với endpoint nằm trong từng service frontend [[linkedin-2023-graphql-khong-gateway]]."),
 ("paypal", [
  (2019, "3. Quy mô lớn", "GraphQL lan ra 50 sản phẩm, thay các BFF tự viết.", "paypal-2019-scaling-graphql"),
  ],
 " Năm 2019, GraphQL lan ra 50 sản phẩm, và phần khó nhất là ghép thành một graph [[paypal-2019-scaling-graphql]]."),
 ("allegro", [
  (2022, "2. Tăng trưởng", "GraphQL làm API gateway nội bộ: slow query log, data loader, bỏ gần hết cache.", "allegro-2022-graphql-performance"),
  ],
 " Năm 2022, một team kể những gì GraphQL làm hỏng trong cách đo và cách cache quen thuộc [[allegro-2022-graphql-performance]]."),
 ("shopify", [
  (2026, "4. Điều chỉnh", "Engine GraphQL Cardinal chạy theo chiều rộng.", "shopify-2026-graphql-breadth-first"),
  ],
 " Năm 2026, Shopify thay engine GraphQL bằng Cardinal, chạy mỗi field một lần cho cả danh sách [[shopify-2026-graphql-breadth-first]]."),
 ("zalando", [
  (2022, "3. Quy mô lớn", "Production chỉ nhận query GraphQL đã đăng ký; field có mức ổn định.", "zalando-2022-graphql-persisted-queries"),
  ],
 " Năm 2022, server GraphQL chung chỉ còn nhận query đã đăng ký, để biết field nào sửa được [[zalando-2022-graphql-persisted-queries]]."),
 ("trivago", [
  (2026, "4. Điều chỉnh", "Gateway GraphQL nội bộ sau sáu năm, hơn 15 nguồn.", "trivago-2026-graphql-gateway-noi-bo"),
  ],
 " Từ 2020 tới 2026, một gateway GraphQL gom hơn 15 nguồn nội bộ cho công cụ quản trị [[trivago-2026-graphql-gateway-noi-bo]]."),
 ("airbnb", [
  (2025, "4. Điều chỉnh", "Viaduct sau năm năm: tách engine khỏi API cho developer, open source.", "airbnb-2025-viaduct-nam-nam"),
  ],
 " Năm 2025, Airbnb kể lại năm năm của Viaduct, server GraphQL chứa code của hơn 130 team, và lần làm lại engine [[airbnb-2025-viaduct-nam-nam]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 102 (2026-12-29): topic service mesh và load balancing; 12 bài của 11 công ty, công ty mới: snap, vimeo
C.update({
"snap": ("Snap", "Công ty làm Snapchat. Nguồn duy nhất trong wiki (2020) kể việc rời monolith trên Google App Engine sang microservice chạy trên cả AWS lẫn Google Cloud, nối với nhau bằng service mesh Envoy và cấu hình từ một chỗ là Switchboard [[snap-2020-service-mesh-multicloud]].", [
 (2020, "3. Quy mô lớn", "Service mesh Envoy trên hai cloud, 7 region, hơn 300 service.", "snap-2020-service-mesh-multicloud"),
]),
"vimeo": ("Vimeo", "Nền tảng video. Nguồn duy nhất trong wiki (2016) kể cách đưa consistent hashing có trần tải vào HAProxy, để server cắt video vừa giữ được cache vừa không bị video hot làm quá tải [[vimeo-2016-bounded-load-consistent-hashing]].", [
 (2015, "2. Tăng trưởng", "Bỏ consistent hashing, chia theo ít kết nối nhất, thêm memcached dùng chung.", "vimeo-2016-bounded-load-consistent-hashing"),
 (2016, "2. Tăng trưởng", "Consistent hashing có trần tải, vào HAProxy 1.7.", "vimeo-2016-bounded-load-consistent-hashing"),
]),
})
for k, add, story in [
 ("alibaba", [
  (2018, "3. Quy mô lớn", "L4 load balancer SLB chạy trên DPDK, sync session qua multicast.", "alibaba-2018-slb-dpdk"),
  ],
 " Double 11 năm 2017 chạy sau SLB thế hệ mới trên DPDK, đổi máy mà không đứt kết nối dài [[alibaba-2018-slb-dpdk]]."),
 ("github", [
  (2018, "3. Quy mô lớn", "GLB Director: L4 load balancer không giữ state, open source.", "github-2018-glb-director"),
  ],
 " Năm 2018, GitHub công bố GLB Director, load balancer cho phép nhiều server chung một IP mà không giữ state kết nối [[github-2018-glb-director]]."),
 ("shopify", [
  (2017, "3. Quy mô lớn", "Throttle checkout bằng leaky bucket trong Nginx và Lua.", "shopify-2017-checkout-throttle-phan-1"),
  ],
 " Sau vụ sập shard tháng 2/2016, Shopify chặn bớt checkout ngay ở Nginx, và học được rằng hỏi lại ngẫu nhiên không phải là xếp hàng [[shopify-2017-checkout-throttle-phan-1]]."),
 ("monzo", [
  (2019, "2. Tăng trưởng", "Service mesh đổi từ Linkerd 1.0 sang Envoy, bắt đầu chuyển sang sidecar.", "monzo-2019-linkerd-sang-envoy"),
  ],
 " Năm 2019, mesh đổi từ Linkerd sang Envoy vì Linkerd là phần đóng góp lớn nhất vào p99 [[monzo-2019-linkerd-sang-envoy]]."),
 ("allegro", [
  (2020, "3. Quy mô lớn", "Service mesh Envoy trên Mesos và VM, control plane tự viết.", "allegro-2020-service-mesh-envoy-control"),
  ],
 " Từ cuối 2018 tới 2020, Allegro dựng service mesh trên Mesos với control plane envoy-control tự viết [[allegro-2020-service-mesh-envoy-control]]."),
 ("uber", [
  (2022, "3. Quy mô lớn", "Cỡ subset của proxy tự tính theo traffic.", "uber-2022-dynamic-subsetting"),
  (2024, "4. Điều chỉnh", "Load balancing theo tải backend tự báo và theo loại máy; CPU p99 giảm trung bình 12%.", "uber-2024-can-tai-hardware-khac-nhau"),
  ],
 " Bài 2022 kể cách mỗi proxy trong service mesh tự tính nên nối tới bao nhiêu backend [[uber-2022-dynamic-subsetting]]. Bài 2024 kể phần tiếp: request vốn đã chia đều, CPU lệch vì máy khác đời, nên phải cân theo tải thật [[uber-2024-can-tai-hardware-khac-nhau]]."),
 ("airbnb", [
  (2025, "4. Điều chỉnh", "Istio đã được nâng 14 lần, platform tự chèn phiên bản.", "airbnb-2025-nang-cap-istio"),
  ],
 " Tới 2025, Airbnb đã nâng Istio 14 lần mà không cần team ứng dụng làm gì [[airbnb-2025-nang-cap-istio]]."),
 ("linkedin", [
  (2025, "4. Điều chỉnh", "Service discovery rời ZooKeeper sang Kafka và Observer theo xDS.", "linkedin-2025-service-discovery-kafka-xds"),
  ],
 " Năm 2025, service discovery rời ZooKeeper sau mười năm, chọn sẵn sàng thay vì consistency [[linkedin-2025-service-discovery-kafka-xds]]."),
 ("zalando", [
  (2026, "4. Điều chỉnh", "Product Read API đưa load balancing vào trong process; zone-aware routing đang tắt.", "zalando-2026-client-side-load-balancing"),
  ],
 " Năm 2026, Product Read API tự cân tải cho phần fan-out nội bộ, đo tải bằng thời gian bận [[zalando-2026-client-side-load-balancing]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 103 (2026-12-29): topic job queue và workflow, cùng phần 2 của Shopify checkout throttle; 6 bài của 5 công ty, không có công ty mới
for k, add, story in [
 ("shopify", [
  (2017, "3. Quy mô lớn", "Queue checkout công bằng, không giữ state, bằng một ngưỡng tự chỉnh.", "shopify-2017-checkout-throttle-phan-2"),
  (2021, "4. Điều chỉnh", "Job dài tự checkpoint để dừng và chạy tiếp; extension open source.", "shopify-2021-background-jobs"),
  ],
 " Phần 2 kể cách làm queue đó công bằng mà không cần datastore: giờ tới nằm trong cookie, load balancer tự dời một ngưỡng [[shopify-2017-checkout-throttle-phan-2]]. Năm 2021, Shopify kể vì sao job dài phải tự checkpoint khi mỗi ngày deploy khoảng 40 lần [[shopify-2021-background-jobs]]."),
 ("gusto", [
  (2019, "2. Tăng trưởng", "Incident job độc trong Sidekiq; đổi Reliable Fetch sang Super Fetch.", "gusto-2019-sidekiq-poison-pill"),
  ],
 " Năm 2019, một job ngốn bộ nhớ làm đứng mọi job nền, vì cơ chế chống mất job luôn chạy lại nó trước tiên [[gusto-2019-sidekiq-poison-pill]]."),
 ("uber", [
  (2021, "3. Quy mô lớn", "Cadence xử lý task theo ưu tiên và queue ảo để cô lập từng khách.", "uber-2021-cadence-multi-tenant"),
  ],
 " Năm 2021, workflow engine Cadence được làm lại phần xử lý task để một team không làm chậm các team khác [[uber-2021-cadence-multi-tenant]]."),
 ("grab", [
  (2024, "3. Quy mô lớn", "Gói hội viên GrabUnlimited chuyển từ SQS và cron sang Temporal.", "grab-2024-membership-temporal"),
  ],
 " Năm 2024, hệ hội viên GrabUnlimited rời SQS, cron và Redis lock sang Temporal, incident đang mở giảm 80% [[grab-2024-membership-temporal]]."),
 ("airbnb", [
  (2026, "4. Điều chỉnh", "Skipper, workflow engine nhúng trong service, hơn 15 use case.", "airbnb-2026-skipper-workflow-engine"),
  ],
 " Năm 2026, Airbnb kể về Skipper, workflow engine chạy như một thư viện trong service thay vì một cluster riêng [[airbnb-2026-skipper-workflow-engine]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 104 (2026-12-31): topic CDC và lakehouse; 11 bài của 8 công ty, không có công ty mới
for k, add, story in [
 ("linkedin", [
  (2017, "3. Quy mô lớn", "Lấy thay đổi từ Oracle bằng redo log (GoldenGate, Kafka) thay cho SQL theo giờ sửa.", "linkedin-2017-cdc-oracle-goldengate"),
  (2022, "3. Quy mô lớn", "Opal: bảng sửa được từng dòng trong lake, bằng bitmap.", "linkedin-2022-opal-mutable-dataset"),
  (2024, "4. Điều chỉnh", "LakeChime: trigger pipeline theo partition và snapshot, chung cho Hive và Iceberg.", "linkedin-2024-lakechime-data-trigger"),
  ],
 " Năm 2017, pipeline lấy dữ liệu từ Oracle thôi query theo giờ sửa mà đọc redo log [[linkedin-2017-cdc-oracle-goldengate]]. Năm 2022, Opal cho sửa từng dòng trong lake bằng cách đánh dấu dòng cũ thay vì viết lại file [[linkedin-2022-opal-mutable-dataset]]. Năm 2024, LakeChime báo cho pipeline biết dữ liệu đã đổi, làm cầu nối từ Hive sang Iceberg [[linkedin-2024-lakechime-data-trigger]]."),
 ("airbnb", [
  (2018, "3. Quy mô lớn", "SpinalTap: CDC từ MySQL và DynamoDB sang Kafka, có epoch và bộ kiểm chạy liên tục.", "airbnb-2018-spinaltap-cdc"),
  ],
 " Năm 2018, SpinalTap phát mọi thay đổi trong database cho các service khác, đúng thứ tự và không mất [[airbnb-2018-spinaltap-cdc]]."),
 ("uber", [
  (2023, "3. Quy mô lớn", "ETL tăng dần bằng Hudi; bảng tài xế từ 220 xuống 39 phút mỗi lượt.", "uber-2023-incremental-etl-hudi"),
  (2023, "3. Quy mô lớn", "Copy-on-write trong file Parquet: chỉ viết lại page có dòng bị sửa (benchmark, chưa đưa vào Hudi).", "uber-2023-parquet-copy-on-write"),
  ],
 " Năm 2023, ETL chuyển sang chỉ tính phần đổi, nhờ Hudi [[uber-2023-incremental-etl-hudi]]. Cùng năm, Uber thử index tới từng dòng để không phải viết lại cả file Parquet [[uber-2023-parquet-copy-on-write]]."),
 ("grab", [
  (2024, "3. Quy mô lớn", "Flink ghi vào Hudi; mỗi loại nguồn một cấu hình.", "grab-2024-hudi-near-real-time"),
  ],
 " Năm 2024, Grab đưa dữ liệu vào lake trong vài phút bằng Flink và Hudi, hai năm trước khi lấy Iceberg làm mặc định [[grab-2024-hudi-near-real-time]]."),
 ("notion", [
  (2024, "3. Quy mô lớn", "Data lake trên S3 (Debezium, Kafka, Hudi, Spark), dựng từ 2022.", "notion-2024-data-lake-hudi"),
  ],
 " Năm 2024, Notion kể về data lake dựng từ 2022 cho dữ liệu 90% là sửa [[notion-2024-data-lake-hudi]]."),
 ("zalando", [
  (2025, "4. Điều chỉnh", "Hai tuỳ chọn góp cho Debezium 3.4: ai đẩy replication slot, và lệch thì tin ai.", "zalando-2025-debezium-lsn-offset"),
  ],
 " Năm 2025, Zalando góp cho Debezium cách xử lý khi replication slot và offset lệch nhau [[zalando-2025-debezium-lsn-offset]]."),
 ("yelp", [
  (2026, "4. Điều chỉnh", "Đo ai đọc partition nào; giảm 33% chi phí S3.", "yelp-2026-partition-access-s3"),
  ],
 " Năm 2026, Yelp đo ai đọc partition nào trong lake và giảm được 33% tiền S3 [[yelp-2026-partition-access-s3]]."),
 ("spotify", [
  (2026, "3. Quy mô lớn", "Random Access Parquet: index ngoài để tra key thẳng trong data lake.", "spotify-2026-random-access-parquet"),
  ],
 " Năm 2026, Spotify kể cách tra dữ liệu của một người thẳng từ file Parquet trong lake [[spotify-2026-random-access-parquet]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 105 (2027-01-01): topic OLAP và query engine; 12 bài của 8 công ty, công ty mới trip
C.update({
"trip": ("Trip.com", "Công ty đặt phòng và vé máy bay. Nguồn duy nhất trong wiki (2024) kể platform log của cả công ty: Elasticsearch từ 2012, sang ClickHouse xong năm 2022, rồi tách thành nhiều cluster khi gần 30 PB [[trip-2024-logging-50pb-clickhouse]].", [
 (2012, "2. Tăng trưởng", "Gom log cả công ty về một platform trên Elasticsearch.", "trip-2024-logging-50pb-clickhouse"),
 (2022, "3. Quy mô lớn", "Chuyển xong sang ClickHouse, giữ nguyên Kibana; sau đó chia bảng theo ngày trên nhiều cluster.", "trip-2024-logging-50pb-clickhouse"),
]),
})
for k, add, story in [
 ("cloudflare", [
  (2018, "3. Quy mô lớn", "Thống kê HTTP từ Postgres và Citus sang ClickHouse, 6 triệu request mỗi giây.", "cloudflare-2018-http-analytics-clickhouse"),
  ],
 " Năm 2018, pipeline thống kê HTTP bỏ Postgres và Citus để sang ClickHouse, và để database tự cộng dồn [[cloudflare-2018-http-analytics-clickhouse]]."),
 ("grab", [
  (2019, "2. Tăng trưởng", "TalariaDB: kho riêng cho một giờ gần nhất, query chung với S3 qua Presto.", "grab-2019-presto-talariadb"),
  (2025, "3. Quy mô lớn", "Pinot cho dashboard của đối tác; star-tree đưa query từ 43 giây xuống 0,2 giây.", "grab-2025-pinot-partner-gateway"),
  ],
 " Năm 2019, Grab tự viết TalariaDB để query được dữ liệu của giờ vừa qua [[grab-2019-presto-talariadb]]. Năm 2025, dashboard cho đối tác chạy trên Pinot với star-tree index [[grab-2025-pinot-partner-gateway]]."),
 ("linkedin", [
  (2019, "3. Quy mô lớn", "Star-tree index cho Pinot: cộng sẵn một phần để latency có trần.", "linkedin-2019-pinot-star-tree"),
  (2024, "4. Điều chỉnh", "Pinot tự đặt hàng pipeline nạp qua Hoptimator.", "linkedin-2025-pinot-hoptimator"),
  ],
 " Với Pinot, năm 2019 LinkedIn thêm star-tree index để query nhiều dòng vẫn nhanh [[linkedin-2019-pinot-star-tree]]; từ 2024, mỗi bảng mới tự có pipeline nạp riêng do Hoptimator dựng [[linkedin-2025-pinot-hoptimator]]."),
 ("uber", [
  (2021, "3. Quy mô lớn", "Pinot nạp realtime không còn dừng khi HDFS chết.", "uber-2021-pinot-real-time-ingestion"),
  (2022, "3. Quy mô lớn", "Cache Alluxio trên đĩa của worker Presto.", "uber-2022-presto-alluxio-local-cache"),
  (2024, "3. Quy mô lớn", "Tự phục vụ bảng Pinot dựng từ data lake, hơn 500 bảng.", "uber-2024-pinot-low-latency"),
  ],
 " Ở mảng phân tích, năm 2021 Pinot bỏ được phụ thuộc cứng vào HDFS [[uber-2021-pinot-real-time-ingestion]], năm 2022 Presto có cache trên đĩa của worker [[uber-2022-presto-alluxio-local-cache]], và tới 2024 người dùng tự tạo bảng Pinot từ data lake [[uber-2024-pinot-low-latency]]."),
 ("triggerdev", [
  (2026, "3. Quy mô lớn", "TRQL: khách viết SQL trên ClickHouse dùng chung.", "triggerdev-2026-trql-clickhouse"),
  ],
 " Đầu 2026, họ cho khách viết SQL trên ClickHouse dùng chung qua một ngôn ngữ riêng [[triggerdev-2026-trql-clickhouse]]."),
 ("pinterest", [
  (2019, "3. Quy mô lớn", "Presto trên 450 máy; controller tự tắt worker chậm.", "pinterest-2019-presto"),
  ],
 " Năm 2019, Pinterest kể cách giữ Presto đứng vững, từ schema 282 MB tới worker chậm kéo cả cluster [[pinterest-2019-presto]]."),
 ("lyft", [
  (2019, "3. Quy mô lớn", "Presto Gateway trước nhiều cluster, bảo trì không downtime.", "lyft-2019-presto-infrastructure"),
  ],
 " Năm 2019, Lyft kể việc Presto thay Redshift cho dashboard, với một gateway đứng trước nhiều cluster [[lyft-2019-presto-infrastructure]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 106 (2027-01-01): topic data quality và data catalog; 7 bài của 6 công ty
for k, add, story in [
 ("netflix", [
  (2019, "3. Quy mô lớn", "Data lineage gom từ nhiều engine về một graph.", "netflix-2019-data-lineage"),
  ],
 " Năm 2019, Netflix gom lineage từ nhiều engine về một graph, để biết một thay đổi ảnh hưởng tới ai [[netflix-2019-data-lineage]]."),
 ("slack", [
  (2021, "2. Tăng trưởng", "Data lineage tới mức cột, rút từ SQL của Airflow và dashboard.", "slack-2021-data-lineage"),
  ],
 " Năm 2021, Slack dựng data lineage tới mức cột từ chính câu SQL đã chạy [[slack-2021-data-lineage]]."),
 ("uber", [
  (2020, "3. Quy mô lớn", "Data Quality Monitor: một điểm bất thường cho mỗi bảng.", "uber-2020-data-quality-monitor"),
  (2021, "3. Quy mô lớn", "Nền tảng data quality chung, 18.000 test, incident tự đóng.", "uber-2021-data-quality-platform"),
  ],
 " Về chất lượng dữ liệu, năm 2020 Uber chấm điểm bất thường cho cả bảng [[uber-2020-data-quality-monitor]], năm 2021 có một nền tảng test chung, từ sinh test tới đóng incident [[uber-2021-data-quality-platform]]."),
 ("linkedin", [
  (2021, "3. Quy mô lớn", "Data Health Monitor theo dõi sẵn mọi dataset trên HDFS.", "linkedin-2022-data-health-monitor"),
  ],
 " Từ 2021, mọi dataset trên HDFS được theo dõi sẵn qua metadata [[linkedin-2022-data-health-monitor]]."),
 ("spotify", [
  (2017, "2. Tăng trưởng", "Lexikon: catalog cho bảng BigQuery và nghiên cứu cũ.", "spotify-2020-data-discovery"),
  (2020, "3. Quy mô lớn", "Lexikon xếp theo lượt dùng, 95% data scientist dùng.", "spotify-2020-data-discovery"),
  ],
 " Với dữ liệu, Spotify ra catalog Lexikon năm 2017 rồi làm lại cách tìm theo hành vi dùng thật [[spotify-2020-data-discovery]]."),
 ("shopify", [
  (2020, "2. Tăng trưởng", "Artifact: data catalog tự xây, có lineage.", "shopify-2020-data-discovery"),
  ],
 " Năm 2020, Shopify tự xây data catalog Artifact [[shopify-2020-data-discovery]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 107 (2027-01-01): topic CDN và edge; 7 bài của 6 công ty
for k, add, story in [
 ("dropbox", [
  (2016, "3. Quy mô lớn", "14 PoP tự dựng, edge proxy kết thúc TLS gần user.", "dropbox-2017-edge-network"),
  (2018, "3. Quy mô lớn", "20 PoP; thử chọn PoP bằng số đo từ desktop client.", "dropbox-2018-traffic-infrastructure"),
  ],
 " Về edge, từ 2014 tới 2016 Dropbox đi từ 5 lên 14 PoP [[dropbox-2017-edge-network]], rồi tới 2018 thì bài toán khó chuyển sang chọn PoP nào cho user [[dropbox-2018-traffic-infrastructure]]."),
 ("spotify", [
  (2020, "3. Quy mô lớn", "Gom CDN của các squad về một đường tự phục vụ trên Fastly.", "spotify-2020-cdn-services"),
  ],
 " Năm 2020, Spotify gom CDN của các squad về một đường chung trên Fastly [[spotify-2020-cdn-services]]."),
 ("shopify", [
  (2022, "3. Quy mô lớn", "Möbius: hơn sáu đường vào gộp thành một edge.", "shopify-2022-mobius-unified-edge"),
  ],
 " Năm 2022, hơn sáu đường traffic vào Shopify được gộp thành một edge [[shopify-2022-mobius-unified-edge]]."),
 ("discord", [
  (2025, "4. Điều chỉnh", "Bắt đầu dời voice và video sang edge của Cloudflare.", "discord-2026-voice-edge"),
  ],
 " Từ 2025, voice và video dời dần sang edge của Cloudflare, và Discord học được rằng PoP gần nhất chưa chắc tốt nhất [[discord-2026-voice-edge]]."),
 ("railway", [
  (2026, "3. Quy mô lớn", "Hikari: CDN tự xây, luật ở edge chạy bằng WASM.", "railway-2026-cdn-rust-wasm"),
  ],
 " Giữa năm 2026, Railway thay CDN mua ngoài bằng CDN tự xây [[railway-2026-cdn-rust-wasm]]."),
 ("cloudflare", [
  (2026, "4. Điều chỉnh", "Server thế hệ 13: gấp đôi core, chạy trên proxy viết lại bằng Rust.", "cloudflare-2026-gen13-servers"),
  ],
 " Năm 2026, server thế hệ 13 đổi cache lấy core, và chỉ làm được vì proxy đã viết lại bằng Rust [[cloudflare-2026-gen13-servers]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 108 (2027-01-01): topic DNS và network; 14 bài của 11 công ty, công ty mới hulu và monday
C.update({
"hulu": ("Hulu", "Dịch vụ xem phim và truyền hình trực tuyến. Nguồn duy nhất trong wiki (2021) kể DNS nội bộ: từ IP ghi cứng, qua load balancer, tới anycast có control plane riêng [[hulu-2021-anycast-dns]].", [
 (2021, "3. Quy mô lớn", "DNS nội bộ dùng một địa chỉ anycast, bỏ load balancer.", "hulu-2021-anycast-dns"),
]),
"monday": ("monday.com", "Nền tảng quản lý công việc. Nguồn duy nhất trong wiki (2019) kể một outage 30 phút vì DNS và proxy chung nhà cung cấp, và cách họ chuyển sang hai nhà cung cấp DNS [[monday-2019-multi-dns]].", [
 (2019, "2. Tăng trưởng", "Tách DNS khỏi proxy, chạy hai nhà cung cấp DNS cùng lúc.", "monday-2019-multi-dns"),
]),
})
for k, add, story in [
 ("github", [
  (2017, "3. Quy mô lớn", "DNS nội bộ ba lớp: cache, edge, authority.", "github-2017-dns-infrastructure"),
  (2019, "3. Quy mô lớn", "Network trên Kubernetes kẹt hơn 100 ms, do cAdvisor.", "github-2019-network-stalls-kubernetes"),
  ],
 " Về network, năm 2017 GitHub dựng lại DNS nội bộ để không phụ thuộc gì bên ngoài [[github-2017-dns-infrastructure]], và năm 2019 lần một lỗi latency từ HTTP xuống tận kernel [[github-2019-network-stalls-kubernetes]]."),
 ("linkedin", [
  (2016, "3. Quy mô lớn", "Altair: network data center từ switch nhỏ, không có load balancer.", "linkedin-2016-project-altair"),
  (2025, "3. Quy mô lớn", "DCL: DNS client tự viết trên mọi host, thay NSCD.", "linkedin-2025-dns-caching-layer"),
  ],
 " Về network, LinkedIn chuyển việc chịu hỏng từ thiết bị sang code với Altair (2016) [[linkedin-2016-project-altair]], rồi thay NSCD bằng DNS client tự viết (2025) [[linkedin-2025-dns-caching-layer]]."),
 ("stripe", [
  (2019, "3. Quy mô lớn", "DNS lỗi mỗi giờ vì chạm giới hạn packet của VPC resolver.", "stripe-2019-dns-vpc-resolver"),
  ],
 " Năm 2019, Stripe lần ra một job Hadoop làm DNS chạm giới hạn của AWS [[stripe-2019-dns-vpc-resolver]]."),
 ("shopify", [
  (2019, "3. Quy mô lớn", "Một hệ dời traffic bằng DNS cho hơn 12 team, trên hai nhà cung cấp.", "shopify-2020-dns-traffic-management"),
  ],
 " Từ 2019, các team dời traffic qua một hệ DNS chung trên hai nhà cung cấp [[shopify-2020-dns-traffic-management]]."),
 ("grab", [
  (2017, "2. Tăng trưởng", "Lệch tải ELB vì Go sắp lại danh sách IP; bản sửa vào Go 1.8.1.", "grab-2017-dns-go-cgo"),
  ],
 " Năm 2017, Grab lần lỗi 5xx của ELB tới cách Go chọn IP, và bản sửa được đưa vào Go [[grab-2017-dns-go-cgo]]."),
 ("dropbox", [
  (2019, "3. Quy mô lớn", "Network data center: fabric bốn plane thay bốn router chassis.", "dropbox-2019-data-center-fabric"),
  ],
 " Trong data center, năm 2019 Dropbox thay router chassis bằng fabric bốn plane [[dropbox-2019-data-center-fabric]]."),
 ("netflix", [
  (2020, "3. Quy mô lớn", "Ghép VPC Flow Logs với chủ của từng IP để thấy phụ thuộc giữa app.", "netflix-2020-vpc-flow-logs"),
  ],
 " Năm 2020, Netflix ghép flow log của AWS với chủ của từng IP để nhìn được network [[netflix-2020-vpc-flow-logs]]."),
 ("cloudflare", [
  (2020, "3. Quy mô lớn", "Thử xem conntrack hỏng ra sao khi đầy, trước khi bật.", "cloudflare-2020-conntrack"),
  (2022, "3. Quy mô lớn", "Zone Builder đẩy từng record thay vì cả zone.", "cloudflare-2022-dns-build-improvement"),
  ],
 " Năm 2020, họ thử kỹ conntrack trước khi dùng [[cloudflare-2020-conntrack]]; năm 2022, thay đổi DNS của khách được đẩy theo từng record [[cloudflare-2022-dns-build-improvement]]."),
 ("neon", [
  (2025, "3. Quy mô lớn", "Cache DNS trên từng node, CoreDNS bớt 97% query.", "neon-2025-nodelocaldns"),
  ],
 " Cuối 2025, Neon đưa cache DNS về từng node Kubernetes [[neon-2025-nodelocaldns]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 109 (2027-01-01): topic transport protocol; 11 bài của 7 công ty, không có công ty mới
for k, add, story in [
 ("linkedin", [
  (2015, "3. Quy mô lớn", "Anycast theo châu lục để đưa user tới đúng PoP.", "linkedin-2015-tcp-anycast"),
  (2017, "3. Quy mô lớn", "So bốn congestion control; Hybla hợp Ấn Độ và Trung Quốc.", "linkedin-2017-tcp-hybla"),
  (2021, "3. Quy mô lớn", "Ambry dùng HTTP/2 giữa frontend và storage, 30 kết nối còn 4.", "linkedin-2021-ambry-http2"),
  ],
 " Ở transport layer, LinkedIn chia anycast theo châu lục (2015) [[linkedin-2015-tcp-anycast]], đổi congestion control cho thị trường ở xa (2017) [[linkedin-2017-tcp-hybla]], rồi đưa HTTP/2 vào giữa các tầng của Ambry (2021) [[linkedin-2021-ambry-http2]]."),
 ("dropbox", [
  (2019, "3. Quy mô lớn", "Thử BBRv2 trên một PoP thật, so với BBRv1 và CUBIC.", "dropbox-2019-bbrv2-edge"),
  (2021, "3. Quy mô lớn", "Upload chậm trên Windows vì NIC đảo thứ tự packet.", "dropbox-2021-upload-windows-tcp"),
  (2023, "3. Quy mô lớn", "Đo HTTP/3 cho search: p95 bớt 21%.", "dropbox-2023-http3-search"),
  ],
 " Ở transport layer, Dropbox thử BBRv2 (2019) [[dropbox-2019-bbrv2-edge]], cùng Microsoft lần lỗi upload chậm trên Windows (2021) [[dropbox-2021-upload-windows-tcp]], và đo HTTP/3 trên user thật trước khi đầu tư (2023) [[dropbox-2023-http3-search]]."),
 ("uber", [
  (2019, "3. Quy mô lớn", "QUIC thay TCP trong app, tail latency bớt 10–30%.", "uber-2019-quic"),
  ],
 " Năm 2019, app của Uber chuyển sang QUIC để bớt tail latency trên sóng di động [[uber-2019-quic]]."),
 ("gitlab", [
  (2019, "3. Quy mô lớn", "Log CI mất vì kết nối TLS tới Docker không có keepalive.", "gitlab-2019-tcp-keepalive"),
  ],
 " Cuối 2019, GitLab lần một lỗi mất log CI tới keepalive của TCP [[gitlab-2019-tcp-keepalive]]."),
 ("cloudflare", [
  (2020, "3. Quy mô lớn", "quiche có CUBIC và HyStart++.", "cloudflare-2020-quiche-cubic"),
  ],
 " Ở transport layer, năm 2020 thư viện QUIC của họ có thêm HyStart++ bên cạnh CUBIC [[cloudflare-2020-quiche-cubic]]."),
 ("loveholidays", [
  (2021, "2. Tăng trưởng", "Bật HTTP/3 ở Fastly: TTFB bớt 18%, LCP 1–2%.", "loveholidays-2021-http3"),
  ],
 " Cũng năm 2021, họ bật HTTP/3 ở CDN và đo cả những metric không tốt lên [[loveholidays-2021-http3]]."),
 ("zalando", [
  (2024, "3. Quy mô lớn", "HTTP/3 cho toàn bộ media.", "zalando-2024-http3"),
  ],
 " Năm 2024, media của Zalando được phục vụ bằng HTTP/3 [[zalando-2024-http3]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

# Đợt 110 (2027-01-02): topic timeout và tail latency; 13 bài của 11 công ty, công ty mới globalpayments và hostedgraphite
C.update({
"globalpayments": ("Global Payments", "Công ty xử lý thanh toán. Nguồn duy nhất trong wiki (2025) kể cách hệ duyệt giao dịch thẻ bớt tail latency khi đọc DynamoDB bằng request hedging [[globalpayments-2025-request-hedging]].", [
  (2025, "3. Quy mô lớn", "Request hedging cho lệnh đọc DynamoDB, p99 bớt 29% khi test.", "globalpayments-2025-request-hedging"),
]),
"hostedgraphite": ("Hosted Graphite", "Dịch vụ monitoring dựa trên Graphite. Nguồn duy nhất trong wiki (2020) kể một lỗi gRPC khiến deadline không có tác dụng khi mất network [[hostedgraphite-2020-grpc-deadline]].", [
  (2020, "2. Tăng trưởng", "Keepalive và `TCP_USER_TIMEOUT` để gRPC không treo khi mất network.", "hostedgraphite-2020-grpc-deadline"),
]),
})
for k, add, story in [
 ("netflix", [
  (2012, "3. Quy mô lớn", "Bọc mọi dependency bằng pool riêng, timeout, circuit breaker và fallback.", "netflix-2012-fault-tolerance"),
  ],
 " Từ trước đó, năm 2012, Netflix API đã bọc mọi lời gọi dependency để một service chậm không kéo sập tất cả [[netflix-2012-fault-tolerance]]."),
 ("linkedin", [
  (2013, "3. Quy mô lớn", "GraphDB: tắt tối ưu NUMA của Linux, query chậm còn một phần tư.", "linkedin-2013-numa-zone-reclaim"),
  (2015, "3. Quy mô lớn", "Lần p99 xấu tới các đợt dồn network dài vài trăm mili giây.", "linkedin-2015-p99-microburst"),
  ],
 " Về tail latency, LinkedIn lần ra hai thủ phạm nằm dưới ứng dụng: cách Linux dọn bộ nhớ (2013) [[linkedin-2013-numa-zone-reclaim]] và các đợt dồn network mà metric theo giây không thấy (2015) [[linkedin-2015-p99-microburst]]."),
 ("grab", [
  (2018, "2. Tăng trưởng", "App Rails đứng vì timeout mặc định của MySQL client.", "grab-2018-database-timeout-rails"),
  (2019, "3. Quy mô lớn", "Công thức đặt timeout cho cả chuỗi service, truyền deadline bằng `context`.", "grab-2019-context-deadline"),
  ],
 " Năm 2018, một database phụ failover làm đứng cả app Rails vì timeout mặc định [[grab-2018-database-timeout-rails]]; năm 2019 Grab viết ra cách đặt timeout cho cả chuỗi service [[grab-2019-context-deadline]]."),
 ("amazon", [
  (2019, "3. Quy mô lớn", "Cách chọn timeout, retry ở một tầng, jitter.", "amazon-2019-timeout-retry-jitter"),
  ],
 " Bài năm 2019 ghi lại cách Amazon chọn timeout từ tỉ lệ lỗi chấp nhận được, và vì sao retry phải có giới hạn [[amazon-2019-timeout-retry-jitter]]."),
 ("shopify", [
  (2020, "3. Quy mô lớn", "Công thức tính circuit breaker tốn bao nhiêu công suất khi Redis chết.", "shopify-2020-circuit-breaker-cau-hinh-sai"),
  ],
 " Năm 2020, Shopify chỉ ra rằng circuit breaker cấu hình sai thì gần như vô dụng [[shopify-2020-circuit-breaker-cau-hinh-sai]]."),
 ("zalando", [
  (2023, "3. Quy mô lớn", "Hướng dẫn chọn timeout và khi nào nên retry.", "zalando-2023-chon-timeout"),
  ],
 " Năm 2023, Zalando viết hướng dẫn chọn timeout giữa các microservice [[zalando-2023-chon-timeout]]."),
 ("pinterest", [
  (2025, "3. Quy mô lớn", "Manas lên Kubernetes: cAdvisor làm chậm một phần triệu request.", "pinterest-2025-search-mot-phan-trieu"),
  ],
 " Năm 2025, lúc đưa search lên Kubernetes, Pinterest lần ra công cụ monitoring làm chậm một phần triệu request [[pinterest-2025-search-mot-phan-trieu]]."),
 ("scylladb", [
  (2026, "3. Quy mô lớn", "Chịu được lúc hàng trăm nghìn kết nối mở lại cùng lúc.", "scylladb-2026-connection-storm"),
  ],
 " Cùng năm, phần mở kết nối được làm lại để restart một node không kéo latency của cả cluster [[scylladb-2026-connection-storm]]."),
 ("clickhouse", [
  (2026, "3. Quy mô lớn", "Gom packet cuối query, bớt một round-trip sau lúc kết nối nằm yên.", "clickhouse-2026-tail-latency-32ms"),
  ],
 " Năm 2026, native protocol gom các packet nhỏ ở cuối query để bớt một round-trip [[clickhouse-2026-tail-latency-32ms]]."),
]:
    name, story0, rows = C[k]; C[k] = (name, story0 + story, rows + add)

for slug, (name, story, rows) in C.items():
    p = W / "companies" / f"{slug}.md"
    srcs = sorted({r[3] for r in rows}); assert all(s in src for s in srcs), slug
    old = re.findall(r"\[\[([^\]]+)\]\]", p.read_text()) if p.exists() else []; missing = {s for s in old if s in src} - set(srcs)
    assert not missing, (slug, missing)
    concepts = sorted({c for s in srcs for c in src[s]["concepts"]})
    yrs = [src[s]["year"] for s in srcs]
    rows = sorted(rows, key=lambda r: r[0])
    out = [f'---\ntype: "company"\nname: "{name}"\nyears: "{min(yrs)}–{max(yrs)}"\nsources: {len(srcs)}\n---',
           f"# {name}", "", "## Mạch tiến hoá", story, "", "## Timeline",
           "Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).", "",
           "| Năm | Giai đoạn | Thay đổi | Nguồn |", "|---|---|---|---|"]
    out += [f"| {LABEL.get((slug, y, s), y)} | {g} | {c} | [[{s}]] |" for y, g, c, s in rows]
    out += ["", "## Concept liên quan"] + [f"- [[{c}]]" for c in concepts]
    text = "\n".join(out) + "\n"
    if CHECK:  # --check: không ghi; báo trang lệch so với bản đã commit và thuật ngữ bị dịch trong chuỗi sinh ra
        if not p.exists() or p.read_text() != text: DRIFT.append(slug)
        TERM_HITS.extend((slug, h["text"], h["fix"]) for h in check_terms.scan_text(text, TERM_RULES, False))
        continue
    p.write_text(text); print("ok", slug, len(rows), "rows,", len(concepts), "concepts")
if CHECK:
    for slug in DRIFT: print("LỆCH", f"wiki/companies/{slug}.md", "khác output của build_companies.py (sửa dữ liệu trong tools/build_companies.py rồi chạy lại)")
    for slug, bad, fix in TERM_HITS: print("THUẬT NGỮ", slug, repr(bad), "->", fix)
    print("build_companies --check:", "OK" if not (DRIFT or TERM_HITS) else f"{len(DRIFT)} trang lệch, {len(TERM_HITS)} vi phạm thuật ngữ")
    sys.exit(1 if DRIFT or TERM_HITS else 0)
