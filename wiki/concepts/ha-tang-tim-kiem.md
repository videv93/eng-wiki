---
type: concept
name: Hạ tầng tìm kiếm
sources: [meta-2013-graph-search, linkedin-2014-galene, linkedin-2018-search-federation, gitlab-2019-elasticsearch-phan-1, gitlab-2019-elasticsearch-phan-2, grab-2022-search-revamp, zalando-2024-autoscale-elasticsearch, zalando-2025-query-tu-dos-search, atlassian-2026-opensearch-aosc, github-2026-search-ha-ghes, instagram-2015-search-unicorn, tinder-2019-elasticsearch-plugins-phan-1, tinder-2019-elasticsearch-plugins-phan-2, mozilla-2021-mdn-autocomplete-search, github-2023-docs-search, zillow-2018-event-logging-race-condition, grab-2019-logging-stack, planetscale-2026-postgres-search-engine, upstash-2026-redis-search, cockroach-2025-cspann-vector-index, elastic-2026-knn-filter-post-filtering, qdrant-2026-filtered-vector-search-acorn, ebay-2023-similarity-engine, uber-2026-delivery-search-platform, uber-2026-grpc-opensearch, uber-2026-uber-eats-search-pipeline, instacart-2022-embeddings-search, dropbox-2021-image-search, doordash-2022-product-search, stackoverflow-2020-tinh-nang-articles]
---
# Hạ tầng tìm kiếm

## Bài toán
Lúc đầu, tìm kiếm là `LIKE` trên database hoặc một thư viện (Lucene) nhúng trong app. Khi dữ liệu và tính năng tăng, search thành một hệ có trạng thái riêng, khác database ở mấy điểm:
- Index là **dữ liệu dẫn xuất** (từ database, từ repo): phải dựng, cập nhật, và **dựng lại** được khi đổi schema hay khi hỏng.
- Index có thể **lớn ngang dữ liệu gốc** (NGram, soft delete, replica) và đắt.
- Mỗi query **fan-out** tới mọi shard; query nặng (aggregation, cardinality cao) đủ để làm nóng cả cụm.
- Nhiều tính năng cần search (typeahead, tìm theo quan hệ, theo vertical), dễ dẫn tới **nhiều backend riêng**, rồi phải gom lại.

Trang này nói về **hạ tầng** (index, cập nhật, phân phối, HA, vận hành cụm search). Relevance và ranking bằng ML nằm ngoài phạm vi wiki.

## Diễn tiến theo thời gian
- **2009→2013 · Facebook:** nhiều backend search chồng nhau (PPS theo từ khoá, Typeahead 2010 với index giới hạn, backend riêng cho Nearby và tag). Unicorn (inverted index trong bộ nhớ, từ 2009) được mở rộng thành search engine năm 2011 và **mọi backend cũ chuyển sang** trước khi ra Graph Search. Cạnh đồ thị là "từ khoá" (`friend:<id>`), có toán tử apply cho truy vấn nhiều bước nhảy; posting list sắp theo **static rank**; index dựng bằng MapReduce từ Hive cộng pipeline cập nhật trực tuyến trong vài giây. [[meta-2013-graph-search]]
- **2013→2014 · LinkedIn:** Lucene được đắp thêm Sensei, Search Content Store, Zoie và nhiều thành phần nhỏ, đến mức không dựng lại được index và không ai sở hữu trọn. **Galene** giữ Lucene làm tầng index, bỏ hết phần còn lại: index **dựng offline trên Hadoop hằng tuần, bất biến**, cộng buffer cập nhật trong bộ nhớ và snapshot vài giờ một lần do **indexer riêng** gộp; phân phối index bằng BitTorrent; Federator/Broker/Searcher với plugin rewriter và scorer. Typeahead nhanh gấp đôi với một phần ba phần cứng (theo LinkedIn). [[linkedin-2014-galene]]
- **2015→2018 · LinkedIn:** ba mid-tier federation (search, typeahead...) có logic gần giống nhau được gộp về một, mỗi vertical là một workflow ghép từ operator dùng chung; QPS của mid-tier từ 16K xuống 8K. [[linkedin-2018-search-federation]]
- **2015 · Instagram:** đầu 2015 chuyển toàn bộ search từ Elasticsearch sang **Unicorn** của Facebook. Dữ liệu vào bằng sự kiện Thrift denormalize qua Firehose (**best-effort**, chấp nhận mất ít) cộng **base build** dựng lại từ snapshot Postgres trong Hive rồi gộp với luồng sự kiện. Media search là hạ tầng thuần, không có query của user: Explore, trang hashtag, posting list sắp theo thời gian ngược, WEAK AND để đảm bảo đa dạng. [[instagram-2015-search-unicorn]]
- **2018 · Zillow:** index Elasticsearch lệch DB do job index chạy từ `after_save` (trước commit) và đọc replica trễ; sửa sang `after_commit`, đọc master, thêm job đối chiếu. [[zillow-2018-event-logging-race-condition]]
- **2019 · GitLab:** muốn bật Elasticsearch cho GitLab.com nhưng index tốn khoảng **66% dung lượng repo**; forcemerge để lấy lại chỗ soft delete làm sụt hiệu năng nên bỏ; tách index không bớt chỗ nhưng index nhanh hơn. Chuyển sang **index chọn lọc theo group/project** và dogfood: bật cho `gitlab-org` (2,2 triệu document, 15 GB) ngày 24/6/2019 sau một production readiness review; tự động backfill khi thêm group; đổi schema vẫn phải re-index tất cả. [[gitlab-2019-elasticsearch-phan-1]] [[gitlab-2019-elasticsearch-phan-2]]
- **2019 · Tinder:** hàm relevance bằng Painless chạm giới hạn 16.384 ký tự và chậm; plugin Java thì mỗi lần cập nhật phải restart cụm. Viết script plugin **nạp jar lúc chạy** (ClassLoader riêng, cache theo tên + phiên bản), phát hành qua staging → cụm canary chép dữ liệu production → dark run → tăng dần. Sau đó đẩy danh sách bỏ qua (thay `terms` query lớn) thành **RoaringBitmap** giải nén trên data node: latency giảm khoảng 80%, CPU giảm 35–50%. [[tinder-2019-elasticsearch-plugins-phan-1]] [[tinder-2019-elasticsearch-plugins-phan-2]]
- **2019 · Grab:** ELK cho log ở quy mô PB: tách vai node, hạ giới hạn field data, tính shard theo segment memory (khoảng 8 TB shard cho heap 32 GB), sửa mapping và analyzer (bớt 1 GB index memory, tương đương 8 node). [[grab-2019-logging-stack]]
- **2020 · Stack Overflow:** Articles là một loại Post và "loại article" là tag đặc biệt, nên **không phải thêm field vào index Elasticsearch**: đổi cấu trúc document nghĩa là rebuild index trên mọi site và mọi Team, vì Teams và site công khai chung code. [[stackoverflow-2020-tinh-nang-articles]]
- **2021→2022 · Grab:** search chỉ khớp văn bản, trộn kết quả nhiều vertical ở tầng API phía sau. Làm lại thành boosting → multi-recall → ranking, trộn vertical **trong** search; framework của nền tảng cộng plugin của team service. [[grab-2022-search-revamp]]
- **2021 · Mozilla:** autocomplete của MDN chạy **hoàn toàn ở trình duyệt**: 11.690 tiêu đề nén Brotli còn khoảng 144 KB, chỉ tải khi ô search được focus/hover; thứ tự mảng (sắp sẵn theo pageview lúc build) là xếp hạng. Lý do thêm: phải chạy cả trên bản preview tĩnh không có server. [[mozilla-2021-mdn-autocomplete-search]]
- **2021 · Dropbox:** search ảnh chạy trên chính search engine Nautilus: forward index lưu vector thưa của ảnh, inverted index một posting list mỗi lớp; nhờ latency ngang search văn bản, hai loại search chạy song song rồi gộp. [[dropbox-2021-image-search]]
- **2022 · Instacart:** thêm nguồn ứng viên thứ ba (embedding-based retrieval qua ANN/FAISS) cạnh retrieval theo keyword và danh mục; index rebuild hằng ngày từ job offline, embedding query của các query phổ biến lấy sẵn từ feature store [[instacart-2022-embeddings-search]]
- **2022 · DoorDash:** search đồ ăn mở sang tạp hoá, rượu...: indexing thế hệ mới (materialized view trước khi index, đường tăng dần cho cập nhật ưu tiên cao để không kẹt sau rebuild, control plane chuyển index cũ/mới), **federate-then-blend** theo ngành (SLA riêng, lỗi một ngành không sập toàn bộ), thử rời Elasticsearch bản host sang Lucene tự vận hành vì cần logic sát storage và vì chi phí. [[doordash-2022-product-search]]
- **2023 · GitHub:** search của GitHub Docs rời **index trong bộ nhớ tiến trình Node.js** (index serialize lưu trong repo) sang Elasticsearch khi nhân 8 ngôn ngữ × 5 phiên bản; một query duy nhất với ma trận boost (mỗi trường index hai lần, có và không stemming) cộng độ phổ biến từ pageview; query chạy khoảng 20 ms. [[github-2023-docs-search]]
- **2023 · eBay:** engine tìm theo vector cho gợi ý và listing tương tự: shard là đơn vị scale, số shard tự chọn theo kích thước embedding và chia lại nền với ít dữ liệu di chuyển nhất; mỗi shard nhân bản trên nhiều query node ở nhiều cluster; gateway gửi query tới mọi shard rồi gộp theo khoảng cách. [[ebay-2023-similarity-engine]]
- **2024 · Zalando:** cụm Elasticsearch trên Kubernetes scale theo lịch kẹt ở 7 node vì zone awareness không cho dời shard khỏi node duy nhất ở một AZ, cộng bug operator không bỏ việc dở và để lại node "zombie" trong danh sách loại trừ. [[zalando-2024-autoscale-elasticsearch]]
- **2025 · Zalando:** một ứng dụng nội bộ gửi query facet aggregation trên trường cardinality cao (chỉ 20–100 request/giây) giữ cụm nóng và bỏ đói traffic thường; cô lập theo nhóm thị trường giới hạn được phạm vi. Khắc phục: rate limit theo loại client, `X-Opaque-Id` cho slow log, giới hạn bucket. [[zalando-2025-query-tu-dos-search]]
- **2025 · Cockroach Labs (nhà cung cấp):** vector index trong DB phân tán: cây K-means rộng và nông (10 tỉ vector chỉ 5 tầng), partition là dải hàng trong range nên split/rebalance như dữ liệu thường, tự tách/gộp/dời vector khi dữ liệu đổi, RaBitQ nén 94% + rerank, mỗi tenant một cây. [[cockroach-2025-cspann-vector-index]]
- **2026 · Atlassian:** hơn 300 cụm OpenSearch, 1,7 PB, index **chính là sản phẩm** nên không dựng lại offline được. Plugin AOSC đổi hình index online theo mẫu database: copy ban đầu + phát lại thay đổi theo sequence number (retention lease) + chặn ghi vài giây + đổi alias; chạy chậm, đều, có giới hạn để không làm hại cụm đang phục vụ. [[atlassian-2026-opensearch-aosc]]
- **2026 · GitHub:** trong bản tự host, một cụm Elasticsearch trải cả primary lẫn replica tạo phụ thuộc vòng khi bảo trì; chuyển sang mỗi node một cụm một node và **Cross Cluster Replication** để khớp mô hình leader/follower của hệ chứa nó. [[github-2026-search-ha-ghes]]
- **2026 · PlanetScale (nhà cung cấp):** giải phẫu inverted index (term dictionary, postings nén delta/bitmap, BM25, top-k bỏ khối, segment/merge/tombstone) và cái giá khi nhúng vào Postgres: index có WAL, tự giữ danh sách trang trống, merge ở worker nền, VACUUM đổi ctid, top-k vẫn phải trả đủ k dòng thấy được theo MVCC. [[planetscale-2026-postgres-search-engine]]
- **2026 · Upstash (nhà cung cấp):** Redis Search index theo key prefix ngay trong DB: tài liệu ghi vào queue trên đĩa trước khi trả lời lệnh Redis, Tantivy (fork, writer foreground cho multi-tenant) ghi segment lên kho KV nhân bản toàn cầu (trang 8 KB mỗi key); crash thì phát lại queue từ lần commit cuối. [[upstash-2026-redis-search]]
- **2026 · Elastic, Qdrant (nhà cung cấp):** vector search có filter trong engine search: Elastic tự chọn lọc trước/sau theo độ chọn lọc ước tính, Qdrant vá đồ thị HNSW bằng cạnh thêm lúc dựng và ACORN lúc tìm. Chi tiết ở [[vector-search-va-index-ann]]. [[elastic-2026-knn-filter-post-filtering]] [[qdrant-2026-filtered-vector-search-acorn]]
- **2026 · Uber:** index Lucene Plus riêng cho nhà hàng và grocery, làm mới đồng bộ với model hai tuần một lần bằng snapshot mới không đụng đường đọc; blue/green bằng hai cột embedding trong một index thay vì hai index (rẻ hơn, cần cổng mạnh hơn). [[uber-2026-delivery-search-platform]]
- **2026 · Uber:** gRPC native cho OpenSearch, làm upstream thay vì giữ adaptor Protobuf ↔ JSON trong Search Gateway: Bulk của M3 p99 34,1 → 13,6 ms, vector search grocery p50 83 → 38 ms; Protobuf và REST giữ đồng bộ bằng pipeline sinh từ OpenAPI có kiểm tương thích wire. [[uber-2026-grpc-opensearch]]
- **2026 · Uber:** latency search Uber Eats giảm một nửa: đo ATF (màn hình đầu hiện xong) thay latency API; bỏ chiến lược retrieval ít đóng góp (−120 ms); tách hydration cho ranking khỏi hydration cho hiển thị (hơn −100 ms); bỏ phụ thuộc giả trong DAG; hedging ở bốn tầng hydration (−40 ms); dữ liệu quảng cáo dạng cột trong bộ nhớ (khoảng −130 ms). Tiếp theo: microbatching, search theo sản phẩm, lọc ngay ở index. [[uber-2026-uber-eats-search-pipeline]]

## Các lựa chọn và đánh đổi
| Câu hỏi | Lựa chọn | Ví dụ | Đánh đổi |
|---|---|---|---|
| Search chạy ở đâu | Trên client (index tải về trình duyệt) | Mozilla MDN 2021 | Không cần server, chạy cả bản tĩnh; chỉ hợp dữ liệu nhỏ (trăm KB nén) |
| | Index trong bộ nhớ tiến trình web | GitHub Docs trước 2023 | Đơn giản; không scale khi dữ liệu nhân theo ngôn ngữ × phiên bản |
| | Cụm search riêng | GitHub Docs 2023, đa số nguồn | Scale và công cụ xếp hạng; thêm một hệ có trạng thái phải vận hành |
| Bao nhiêu backend search | Mỗi tính năng một backend | Facebook trước 2011, LinkedIn trước 2015 | Nhanh lúc đầu; nhân việc duy trì, khó làm tính năng chéo |
| | Một hạ tầng index chung, plugin theo use case | Unicorn 2013, Galene 2014, Grab 2022 | Một lần đầu tư lớn; tính năng mới chỉ là plugin/cấu hình |
| Cập nhật index | Luồng sự kiện best-effort + base build định kỳ từ snapshot | Instagram 2015 | Không cần exactly-once; cần pipeline offline và bước gộp |
| Dựng index | Tăng dần, sửa tại chỗ | LinkedIn trước Galene | Đơn giản; dựng lại toàn bộ cực khó, phục hồi khi hỏng tốn kém |
| | Dựng offline định kỳ, bất biến + lớp cập nhật trực tuyến | Facebook Unicorn, LinkedIn Galene | Dựng lại là chuyện thường; cần pipeline offline và cơ chế gộp lớp |
| | Index là nguồn dữ liệu sống, đổi hình online | Atlassian 2026 | Không cần pipeline offline; đổi schema phải dùng copy + CDC + cutover |
| Đổi schema index | Re-index toàn bộ | GitLab 2019 | Đơn giản; không scale khi index lớn |
| | Copy + phát lại thay đổi + đổi alias | Atlassian AOSC 2026 | Online, chặn ghi vài giây; phải chạy bên trong cụm, cần giới hạn tốc độ |
| | Ghi kép ở ứng dụng | (Atlassian cân nhắc rồi bỏ) | Không cần plugin; đẩy migration vào code indexer, khó chắc hai bên bằng nhau |
| Phạm vi bật | Tất cả hoặc không | GitLab trước 2019 | Không bật được trên instance lớn nhất |
| | Theo group/project, mở rộng dần | GitLab 2019 | Có dữ liệu thật để tối ưu; quản trị phức tạp hơn |
| Trộn kết quả nhiều nguồn | Ở tầng API sau search | Grab trước 2021 | Đơn giản; mất dữ liệu recall khi xếp hạng chung |
| | Trong search (federator/multi-recall) | LinkedIn Galene, Grab 2022 | Xếp hạng chung được; hệ search phức tạp hơn |
| Code tuỳ biến trong cụm | Script thông dịch (Painless) | Tinder trước 2019 | Đổi nhanh; chậm, giới hạn kích thước, không có state static |
| | Plugin native nạp lúc chạy + pipeline phát hành (canary, dark run) | Tinder 2019 | Nhanh, không restart; tự lo ClassLoader, ký jar, observability |
| Cô lập tải | Chung một cụm | (mặc định) | Rẻ; một query nặng ảnh hưởng tất cả |
| | Cụm theo nhóm thị trường/tenant, rate limit theo loại client | Zalando 2025, Atlassian | Giới hạn phạm vi sự cố; nhiều cụm hơn |
| HA trong hệ chứa nó | Một cụm trải qua primary và replica | GitHub GHES trước 2026 | Replication có sẵn; phụ thuộc vòng khi bảo trì |
| | Cụm riêng mỗi node + replication theo leader/follower | GitHub GHES 2026 | Khớp mô hình HA của hệ chứa; tự viết workflow failover |

## Quy tắc rút ra
1. Khi nhiều tính năng cần search, **gom về một hạ tầng index chung** có plugin, thay vì mỗi tính năng một backend; làm nền trước rồi chuyển hệ cũ sang trước khi ra tính năng mới. [[meta-2013-graph-search]] [[linkedin-2014-galene]] [[linkedin-2018-search-federation]]
2. Thiết kế để **dựng lại toàn bộ index là chuyện thường** (index offline bất biến + lớp cập nhật nhỏ); nếu index là dữ liệu sống không dựng lại được, cần cơ chế đổi hình online kiểu CDC. [[linkedin-2014-galene]] [[atlassian-2026-opensearch-aosc]]
3. Việc tốn kém của index (gộp segment, snapshot, migration) chạy ở máy hay luồng không phục vụ query, hoặc chạy chậm và có giới hạn. [[linkedin-2014-galene]] [[atlassian-2026-opensearch-aosc]]
4. **Kích thước index là chi phí hạng nhất**: NGram, soft delete, replica có thể đưa nó lên ngang dữ liệu gốc. [[gitlab-2019-elasticsearch-phan-1]]
5. Bật search trên instance lớn bằng **phạm vi chọn lọc, mở rộng dần, tự dogfood**, và tự động backfill theo vòng đời dữ liệu nguồn. [[gitlab-2019-elasticsearch-phan-2]]
6. **Một loại query nặng đủ làm nóng cả cụm** dù lượng nhỏ; cần định danh client trong slow log, rate limit theo loại client, và giới hạn aggregation. [[zalando-2025-query-tu-dos-search]]
7. Mô hình HA và tự động hoá của cụm search phải khớp với hệ chứa nó và với ràng buộc an toàn của chính nó (zone awareness). [[github-2026-search-ha-ghes]] [[zalando-2024-autoscale-elasticsearch]]
8. Static rank sắp posting list theo độ quan trọng để dừng sớm, dành CPU cho scorer. [[meta-2013-graph-search]] [[linkedin-2014-galene]] [[instagram-2015-search-unicorn]]
9. Bắt đầu ở mức nhỏ nhất đủ dùng: dữ liệu vài chục nghìn mục có thể search ngay trên client hay trong bộ nhớ; chuyển sang cụm riêng khi dữ liệu nhân theo nhiều chiều. [[mozilla-2021-mdn-autocomplete-search]] [[github-2023-docs-search]]
10. Index dẫn xuất không cần luồng cập nhật hoàn hảo nếu có **dựng lại định kỳ** từ snapshot nguồn để sửa phần mất. [[instagram-2015-search-unicorn]] [[linkedin-2014-galene]]
11. Code chạy trong cụm search cần đường phát hành không restart cụm và các tầng kiểm như service (canary trên dữ liệu thật, dark run); tìm nút cổ chai bằng cách bỏ từng phần của query rồi đo. [[tinder-2019-elasticsearch-plugins-phan-1]] [[tinder-2019-elasticsearch-plugins-phan-2]]
12. **Index dẫn xuất cập nhật bất đồng bộ cần phát sau commit và job đối chiếu định kỳ:** job phát trước commit hoặc đọc replica trễ sẽ ghi dữ liệu cũ vào index (Zillow 2018). [[zillow-2018-event-logging-race-condition]]
13. **Search nhúng trong DB (Postgres extension, Redis Search) bỏ được việc đồng bộ hai hệ, nhưng gánh mọi đòi hỏi của DB đó** (WAL, MVCC, VACUUM, multi-tenant) cộng chi phí segment/merge chạy ngoài đường ghi (theo PlanetScale, Upstash 2026). [[planetscale-2026-postgres-search-engine]] [[upstash-2026-redis-search]]
14. **Ghi việc index vào log bền trước khi trả lời, index bất đồng bộ, giữ log tới khi segment đã commit**; phục hồi bằng phát lại thay vì phân tích từng trường hợp ghi dở. [[upstash-2026-redis-search]]

## Câu hỏi mở
- Chưa có nguồn kể chi phí vận hành search theo thời gian (tỉ lệ hạ tầng search trên tổng) hay so sánh tự vận hành Elasticsearch/OpenSearch với dịch vụ managed.
- Search vector (embedding) đã có trang riêng từ đợt 33: [[vector-search-va-index-ann]] (Cockroach 2025, Memgraph, Qdrant, Elastic 2026, đều là nhà cung cấp).
- Ranh giới hạ tầng/relevance: GitHub Docs 2023 và Tinder 2019 cho thấy chỉnh xếp hạng (boost, script) chạm thẳng vào hạ tầng (số query, plugin); wiki chỉ giữ phần hạ tầng.
- GitLab 2019 nói muốn quản lý thay đổi index "như migration database" nhưng chưa có bài tiếp kể kết quả.
- Liên hệ: [[vector-search-va-index-ann]] (index ANN, filter), [[migration-khong-downtime]] (đổi hình index online), [[sharding-va-tach-database]] (shard index, tenant lớn), [[load-shedding-va-backpressure]] (cắt tải khi cụm nóng), [[failover-va-replica]] (replication của cụm search), [[chi-phi-ha-tang]] (kích thước index).
