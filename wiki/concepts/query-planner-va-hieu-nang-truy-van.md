---
type: concept
name: Query planner và hiệu năng truy vấn
sources: [gocardless-2019-postgres-query-planner, zerodha-2021-working-with-postgresql, render-2024-postgres-stats, neon-2026-cai-thien-do-tin-cay, render-2024-postgres-query-don-gian, tigerdata-2026-chi-phi-mot-insert, tigerdata-2026-composite-index-chi-phi-ghi, clickhouse-2026-clickstack-nhanh-5-lan, snowflake-2026-optima-planning, tigerdata-2026-sizing-bang-iiot, elastic-2026-knn-filter-post-filtering, qdrant-2026-filtered-vector-search-acorn, uber-2026-export-workload-tiet-kiem, doordash-2018-enforce-timeout, linkedin-2020-liquid-phan-2, meta-2009-hive, meta-2014-audience-insights-query-engine, meta-2018-hyperloglog-presto, meta-2019-aria-presto, meta-2024-composable-data-management, meta-2010-hive-join-optimization, meta-2015-presto-orc, meta-2016-dragon-graph-query, meta-2022-static-analysis-sql-queries, uber-2024-dem-chuyen-bang-pinot, zalando-2015-thong-ke-cot-json, invision-2017-mysql-mrr, mattermost-2020-mysql-index-merge, tailor-2023-analyze-3-ty-dong, clerk-2026-analyze-lat-plan, linkedin-2019-pinot-star-tree, grab-2025-pinot-partner-gateway]
---
# Query planner và hiệu năng truy vấn

## Bài toán
Database quan hệ không chạy SQL theo đúng cách nó được viết. **Query planner** chọn một plan (dùng index nào, join kiểu gì: nested loop, merge, hash; dừng sớm khi có `LIMIT` hay không) dựa trên **thống kê** về dữ liệu: số dòng, tỉ lệ null, số giá trị khác nhau (`n_distinct`), giá trị phổ biến, histogram. Thống kê được tính bằng cách **lấy mẫu** và chỉ là ước lượng.

Hệ quả cho hệ đang lớn:
- Một query nhanh hôm qua có thể chậm cả nghìn lần hôm nay **mà không đổi code**, chỉ vì dữ liệu lớn lên hoặc thống kê được tính lại.
- Plan sai không chỉ làm chậm một query: nó quét hàng chục GB, đẩy hot data khỏi cache, kéo chậm cả DB.
- Có index chưa đủ: planner phải *tin* rằng index đó rẻ.
- Index không miễn phí: **mọi insert trả tiền cho mọi index** (một lần đi cây, một bản ghi WAL), còn chỉ những query dùng nó mới hưởng lợi.

Trang này nói về **plan, thống kê và chi phí của index** trong một DB, kể cả cách tìm query đang gây hại ở production. Chia dữ liệu ra nhiều DB ở [[sharding-va-tach-database]]; chọn loại DB ở [[chon-database-theo-workload]].

## Diễn tiến theo thời gian
- **2009 · Facebook:** compiler của Hive dịch SQL thành chuỗi job map/reduce với predicate pushdown, column pruning, join phía map; group by trên cột skew tách hai job (partial aggregate ngẫu nhiên rồi hash theo cột). [[meta-2009-hive]]
- **2010 · Facebook:** Hive tự đổi common join sang map join: lúc compile sinh conditional task cho mỗi giả định "bảng nào lớn", lúc chạy chọn theo kích thước thật (ngưỡng 25 MB); bảng nhỏ phát qua distributed cache thay vì hàng nghìn mapper cùng đọc HDFS. [[meta-2010-hive-join-optimization]]
- **2014 · Facebook:** query engine của Audience Insights trên số nguyên trong memory: bitmap cộng dồn biến lọc khoảng thành một XOR (lọc từ khoảng 50 ms xuống dưới 5 ms), layout theo cột, ID 32-bit liên tục để bỏ hash khi group-by. [[meta-2014-audience-insights-query-engine]]
- **2015 · Facebook:** Reader ORC/DWRF mới cho Presto: đọc theo cột, predicate pushdown theo min/max, lazy read (đọc cột filter trước) vì cột ID xáo trộn làm min/max vô dụng; nhanh 2–4x so với reader cũ. [[meta-2015-presto-orc]]
- **2015 · Zalando:** kiểu `JSON` không có toán tử so sánh bằng nên `ANALYZE` không thu thống kê, làm query ước tính bloat báo nhầm tới 75–95%; vá bằng toán tử riêng, sửa gốc ở Postgres 9.5. [[zalando-2015-thong-ke-cot-json]]
- **2016 · Facebook:** Dragon đẩy lọc và sắp xếp edge xuống gần storage (RocksDB) bằng index theo cách hỏi như `<PostID, Language>`, chỉ dựng index cho danh sách đủ lớn vì index làm chậm write; index hệ lớn khoảng 150 lần, 90% query từ cache, query 1–2 ms. [[meta-2016-dragon-graph-query]]
- **2017 · InVision:** thêm giá trị 0 rất phổ biến vào danh sách `IN` khiến MySQL có lúc chọn Multi-Range Read trên sai index và đọc hàng triệu dòng; sửa bằng derived table. [[invision-2017-mysql-mrr]]
- **2018 · DoorDash:** Query nặng nhất trên staging theo Performance Insights cần instance lớn gấp 1.000 lần; trên Aurora, I/O bất ngờ có thể làm replica tự khởi động lại. `statement_timeout` thấp chặn query xấu trước khi bão hoà CPU/I/O. [[doordash-2018-enforce-timeout]]
- **2018 · Facebook:** Presto mở sketch HyperLogLog ra cho người dùng (`APPROX_SET`, `MERGE`, `CARDINALITY`): sketch khoảng 1 KB, hợp không mất mát, nên quét một lần ở mức chi tiết nhất rồi roll up thay vì `GROUPING SETS` quét nhiều lần; nhanh hơn 7–1.000 lần, sai số khoảng 2,3% (1,6% với 4.096 bucket). [[meta-2018-hyperloglog-presto]]
- **2019 · GoCardless:** DB Postgres khoảng 2 TB, bảng `payment_transitions` gần nửa tỉ dòng. Query `WHERE payout_id = … ORDER BY id LIMIT 1` đột ngột chậm vì `n_distinct` của `payout_id` bị ước **25.650 thay vì khoảng 3,5 triệu**; planner tưởng mỗi payout có khoảng 2.600 dòng nên chọn quét primary key "để dừng sớm", thực tế quét khoảng 17,5 triệu dòng. Root cause: `ANALYZE` lấy mẫu theo page, mà các dòng cùng payout nằm cạnh nhau trên đĩa, nên mẫu bị lệch; phải tăng statistics target của cột lên 5.000 mới ổn định. [[gocardless-2019-postgres-query-planner]]
- **2019 · Facebook:** Aria nhắm table scan (gần 60% CPU của Presto): đẩy filter xuống Hive connector, record reader đổi thứ tự cột theo hiệu quả filter, stream reader chỉ đọc các dòng còn sống, optimizer gom subfield để chỉ giải mã key của map cần dùng; prototype giảm khoảng 20% CPU trên mẫu workload production. [[meta-2019-aria-presto]]
- **2019 · LinkedIn:** star-tree index của Pinot cộng sẵn một số tổ hợp cột, để số dòng mỗi query phải đọc có trần. [[linkedin-2019-pinot-star-tree]]
- **2020 · LinkedIn:** LIquid: planner tĩnh theo thống kê cấp bảng thua self-join trên dữ liệu skew; planner động thoả ràng buộc rẻ nhất trước, dựa trên kích thước tập đọc được trong 1 L3 miss; tránh tích Descartes giả bằng trả subgraph. [[linkedin-2020-liquid-phan-2]]
- **2020 · Mattermost:** đổi `ORDER BY` để dẫn dụ MySQL về đúng index; vài tháng sau optimizer chuyển sang index merge và chậm hơn trước, vì nó tính chi phí theo số dòng sau khi giao. Kết thúc bằng `USE INDEX`. [[mattermost-2020-mysql-index-merge]]
- **2021 · Zerodha:** chỉnh `work_mem` (khoảng 600 MB vì sort/JOIN lớn) và `shared_buffers` dựa trên `EXPLAIN ANALYZE`; theo Zerodha, phần lớn vấn đề của RDBMS là do index và vacuum kém, chưa phải lúc chia shard. [[zerodha-2021-working-with-postgresql]]
- **2021 · GitHub:** khi tách bảng MySQL ra cluster riêng phải gỡ JOIN; join ở phía app đôi khi lại **nhanh hơn** vì planner của MySQL có lúc chọn plan tệ. [[github-2021-partitioning-mysql]]
- **2022 · Meta:** UPM làm front end SQL cắm được cho query engine (semantic tree thay vì mỗi engine tự parse dialect riêng), đồng thời dùng cho performance linter. [[meta-2022-static-analysis-sql-queries]]
- **2023 · Tailor Brands:** bảng 3 tỉ dòng không được analyze suốt 5 tháng vì ngưỡng mặc định tính theo phần trăm; đặt ngưỡng cố định để chạy hằng tuần thì ngay lần đầu lại ra plan chậm. [[tailor-2023-analyze-3-ty-dong]]
- **2024 · Render:** query join hai bảng (100 nghìn và 90 triệu dòng) theo `data ->> 'serviceId'` trong cột JSON chạy hàng giờ ở staging. Merge join phải đi qua 87% index trước khi gặp dòng join được; bỏ `LIMIT` thì planner đổi sang hash join + full table scan. Nguyên nhân: thống kê được tính trên cả object JSON, không trên biểu thức. `CREATE STATISTICS` trên biểu thức làm query gốc chạy dưới 1 ms bằng nested loop. [[render-2024-postgres-stats]]
- **2024 · Render (phần 1):** trước khi biết vì sao query chậm, phải tìm ra nó: deploy staging tắc vì migration `CREATE OR REPLACE VIEW` chờ lock sau một query ad-hoc chạy hơn 4 giờ từ `psql`. Công cụ: biểu đồ tuổi transaction mở lâu nhất, `pg_stat_activity` (query `active` quá 5 phút, wait event cho thấy query đang đọc đĩa chứ không bị chặn), `pg_blocking_pids()`, cột `application_name`/`usename` để biết ai chạy. [[render-2024-postgres-query-don-gian]]
- **2024 · Meta:** Velox (dựng cuối 2020) là execution engine dùng chung: vectorized, chạy trên dữ liệu nén, materialize lười, tự học thứ tự filter; Presto trên Velox hiệu quả hơn 3–10 lần trong production. [[meta-2024-composable-data-management]]
- **2024 · Uber:** inverted index của Pinot nằm ở từng segment; bloom filter trong RAM giảm số segment phải xử lý từ 4.829 xuống 48. [[uber-2024-dem-chuyen-bang-pinot]]
- **2025 · Grab:** chia theo metric, thêm cột giờ làm tròn và star-tree; một query từ 43 giây xuống 0,2 giây. [[grab-2025-pinot-partner-gateway]]
- **2026 · Neon:** trong đợt sửa độ tin cậy sau hai incident, DB Postgres của control plane phải sửa các lần **query plan bị thoái hoá**, chặn tái diễn, và tắt parallel query vì gây lỗi plan. [[neon-2026-cai-thien-do-tin-cay]]
- **2026 · Tiger Data:** mặt ghi của index (theo nhà cung cấp, Postgres 16 mặc định): bảng 3 index sinh 4 bản ghi WAL mỗi dòng, khoảng **345 byte WAL cho dòng 40 byte**; bỏ index thì tỉ lệ từ 8,7 xuống 2,4 lần, tức khoảng 70% WAL là bảo trì index. Full page image sau checkpoint làm WAL vọt lên. Cách giảm theo rủi ro: `COPY`/gom batch, bỏ index `idx_scan` gần 0, `wal_compression`, giãn checkpoint. [[tigerdata-2026-chi-phi-mot-insert]]
- **2026 · Tiger Data:** quyết định có giữ một composite index hay không: đo lợi ích bằng số buffer trong `EXPLAIN (ANALYZE, BUFFERS)` (254.781 → 506), đo chi phí theo **cột đầu**: `(tag_id, ts)` với 10.000 tag rải chèn khắp cây, dựng bằng insert chỉ đầy 57,6% (236 MB so với 150 MB nếu dựng một lần), thêm WAL; `pgbench` trên bảng 40 triệu dòng giảm trần ingest 7,8% (bảng nhỏ chỉ thấy 4,7% vì index vừa cache). So với **đỉnh** ingest, không phải trung bình. Index không khớp cột đầu vẫn có thể được planner chọn mà gần như không giúp. [[tigerdata-2026-composite-index-chi-phi-ghi]]
- **2026 · ClickHouse:** (nhà cung cấp) primary key `(ServiceName, Timestamp)` chặn tối ưu `read_in_order` (dừng sớm Top N); bucket 1 phút phân mảnh dữ liệu làm chậm search dài; chọn `toStartOfFiveMinutes(Timestamp)` đứng đầu. Text index cho `direct_read` nhưng làm chậm tra một dòng log, bù bằng `_block_number`/`_block_offset`. Mỗi thay đổi đo ingest trước rồi mới đo query, luôn chạy cả workload để bắt hồi quy. [[clickhouse-2026-clickstack-nhanh-5-lan]]
- **2026 · Snowflake (nhà cung cấp):** Optima Planning băm từng plan fragment/operator trên kết quả của optimizer để truy vấn mới mượn số dòng thật từ truy vấn khác có cùng mảnh plan; có chặn khi ngữ cảnh khác. Truy vấn 19 join có predicate tương quan từ gần hai giờ xuống 30 giây ngay lần chạy đầu (theo Snowflake). [[snowflake-2026-optima-planning]]
- **2026 · Tiger Data (nhà cung cấp):** sizing bảng IIoT trước khi deploy: 20 byte dữ liệu thành 52,2 byte heap và 95,6 byte với một index được lấp bởi ingest (page split, lá đầy khoảng 65%); đo trần ghi bằng pgbench trên bảng đã nạp (8.719/giây so với 10.000 cần). [[tigerdata-2026-sizing-bang-iiot]]
- **2026 · Elastic, Qdrant (nhà cung cấp):** query vector có filter cũng là bài toán planner. Elastic ước tính độ chọn lọc từ `cost()` của filter, chọn lọc sau khi ≥ 0,7, lấy dư theo mô hình nhị thức, lùi về lọc trước nếu thiếu. Qdrant ước tính số điểm qua filter để chọn giữa đồ thị, ACORN và payload index. [[elastic-2026-knn-filter-post-filtering]] [[qdrant-2026-filtered-vector-search-acorn]]
- **2026 · Uber:** cắt file bằng min/max chỉ hiệu quả khi bố cục vật lý gom khoá (sắp xếp theo cột predicate); thống kê trong footer Parquet không đủ vì đọc footer cũng là đụng file; secondary index không giúp vì bản ghi của một người rải trên hầu hết file, và nặng hơn thống kê cột. [[uber-2026-export-workload-tiet-kiem]]
- **2026 · Clerk:** auto analyze lấy mẫu cột 99,9996% NULL, không gặp giá trị nào nên lật plan; hơn 95% request nhận 429 trong khoảng 90 phút, chạy lại `ANALYZE` là hết. [[clerk-2026-analyze-lat-plan]]

## Các lựa chọn và đánh đổi
| Câu hỏi | Lựa chọn | Ví dụ | Đánh đổi |
|---|---|---|---|
| Sửa một query chậm | Viết lại query (thêm điều kiện WHERE, CTE materialized) | Render 2024 (vá tạm) | Nhanh; không bền, mỗi query mới lại phải vá, mã hoá giả định về dữ liệu vào code |
| | Sửa thông tin cho planner (thống kê) | Render 2024, GoCardless 2019 | Sửa gốc cho mọi query; phải hiểu planner và cách lấy mẫu |
| | Đưa join lên app | GitHub 2021 | Né planner, hợp khi đằng nào cũng tách DB; mất khả năng tối ưu của DB |
| | Ép index bằng hint hoặc derived table | Mattermost 2020, InVision 2017 | Ổn định, sửa nhanh; giành quyền của optimizer nên có lúc sai |
| Độ chính xác thống kê | Mặc định (`default_statistics_target = 100`) | Đa số bảng | `ANALYZE` nhanh; có thể ước sai nặng với cột lệch hoặc có tương quan vật lý |
| | Tăng target theo từng cột | GoCardless 2019 (5.000) | Ước chuẩn hơn; `ANALYZE` lâu hơn, khoá chặn `ALTER TABLE`, **upgrade major phải analyze lại lâu hơn** |
| | Thống kê mở rộng trên biểu thức / cột tương quan | Render 2024 | Đúng chỗ planner cần; phải biết tạo, thêm chi phí khi analyze |
| Dữ liệu đa dạng trong một bảng | Giữ một bảng, vặn thống kê | GoCardless 2019 | Ít thay đổi schema; planner vẫn dễ chọn sai |
| | Partition theo loại/thời gian | (GoCardless gợi ý) | Ít plan ứng viên, khó chọn sai; thêm độ phức tạp vận hành |
| Thêm một index | Thêm ngay khi query chậm | Thói quen phổ biến | Query nhanh; thuế ghi vĩnh viễn, cây phình nếu cột đầu rải chèn |
| | Đo cả hai phía rồi so với đỉnh ingest | Tiger Data 2026 | Quyết định có số; tốn công benchmark trên dữ liệu cỡ thật |
| Index đang có | Giữ hết | Mặc định | An toàn cho query hiếm; WAL, replica lag, trần ingest xấu dần |
| | Kiểm tra `idx_scan` rồi xoá `CONCURRENTLY` | Tiger Data 2026 | Lấy lại throughput rẻ nhất; phải chờ đủ một chu kỳ, xem cả replica, không xoá index unique |
| Tính năng planner rủi ro | Bật (parallel query) | Mặc định Postgres | Nhanh cho query lớn; có thể sinh plan lỗi |
| | Tắt cho hệ cần ổn định | Neon 2026 (control plane) | Dễ đoán hơn; mất tốc độ cho query lớn |

## Quy tắc rút ra
1. Query chậm mà cấu trúc đơn giản, có index, có `LIMIT`: **nghi thống kê trước**, không nghi index. [[render-2024-postgres-stats]] [[gocardless-2019-postgres-query-planner]]
2. **`ORDER BY … LIMIT` là chỗ planner dễ đánh cược sai nhất**: plan "dừng sớm" được giảm chi phí theo số dòng ước tính; ước sai một bậc là chọn quét cả bảng. Thử cả phiên bản có và không có `LIMIT`. [[gocardless-2019-postgres-query-planner]] [[render-2024-postgres-stats]]
3. Giả định "phân bố đều" của planner gãy khi dữ liệu **tương quan với thứ tự vật lý hoặc thứ tự index** (ID tăng dần, ghi theo lô, tiền tố theo loại). [[gocardless-2019-postgres-query-planner]] [[render-2024-postgres-stats]]
4. Index trên biểu thức (JSON, hàm) không tự kéo theo thống kê trên biểu thức đó; phải tạo riêng. [[render-2024-postgres-stats]]
5. Biết hình dạng dữ liệu bằng con số (đếm, phân bố) trước khi đọc plan; vẽ tay cách join chạy. [[render-2024-postgres-stats]] [[gocardless-2019-postgres-query-planner]]
6. Vá query cho chạy là bước tạm; tìm vì sao planner sai là bước sửa. [[render-2024-postgres-stats]]
7. Thống kê là **trạng thái vận hành**: nâng major version Postgres xoá thống kê, nên thời gian `ANALYZE` nằm trong thời gian downtime của upgrade. [[gocardless-2019-postgres-query-planner]]
8. Tinh chỉnh dựa trên `EXPLAIN ANALYZE` và vệ sinh index/vacuum đi trước chuyện chia shard. [[zerodha-2021-working-with-postgresql]]
9. Với DB làm nền cho hệ khác (control plane), plan thoái hoá là một loại incident; cần chặn tái diễn, không chỉ sửa lần đó. [[neon-2026-cai-thien-do-tin-cay]]
10. Tìm query đang gây hại trước khi tối ưu: **tuổi transaction mở lâu nhất** trên dashboard, `pg_stat_activity` + wait event (đang làm việc hay đang chờ), `pg_blocking_pids()` (ai chặn ai), `application_name` (ai chạy). Migration treo không có lỗi thường là chờ lock. [[render-2024-postgres-query-don-gian]]
11. Index là **thuế ghi trên mọi dòng**: đo bằng WAL (`pg_stat_wal`, `pg_current_wal_lsn()`), không đoán. Bảng nhiều index có thể có phần lớn WAL là bảo trì index. [[tigerdata-2026-chi-phi-mot-insert]]
12. Câu hỏi về index là "nó có **rải** ghi ra không": cột đầu cardinality cao làm page split nhiều, cây trống một nửa, nhiều full page image. Benchmark ghi trên bảng nhỏ nói dối vì index nằm gọn trong cache. [[tigerdata-2026-composite-index-chi-phi-ghi]]
13. Quyết định index theo **trần ingest so với đỉnh tải**, không theo mili giây tiết kiệm; với index đang có, `idx_scan` gần 0 qua đủ một chu kỳ là ứng viên xoá. [[tigerdata-2026-composite-index-chi-phi-ghi]]
14. **Feedback thực thi khoá theo cấu trúc plan (không theo chữ SQL) dùng lại được giữa các truy vấn khác nhau**, giúp cả lần chạy đầu; cần cửa chặn khi ngữ cảnh khác (theo Snowflake 2026). [[snowflake-2026-optima-planning]]
15. **Sizing trước khi deploy: đo byte mỗi dòng và trần ghi trên bảng đã nạp và có đủ index sẽ ship**; index lấp bởi ingest phân tán lớn hơn index dựng một lượt (theo Tiger Data 2026). [[tigerdata-2026-sizing-bang-iiot]]
16. **Ước tính thô vẫn dùng được nếu kế hoạch dựa trên nó có đường lùi đúng đắn:** ước tính sai chỉ tốn latency, không làm sai kết quả (Elastic 2026 lùi về pre-filter); và ước tính toàn cục có thể sai cục bộ khi điều kiện tương quan với vùng dữ liệu được truy vấn. [[elastic-2026-knn-filter-post-filtering]] [[qdrant-2026-filtered-vector-search-acorn]]
17. **Chạy lại `ANALYZE` vừa là thuốc vừa là nguyên nhân.** Nó chữa thống kê cũ, nhưng với mẫu nhỏ thì mỗi lần chạy có thể lật plan; tăng cỡ mẫu trước rồi mới tăng tần suất. [[tailor-2023-analyze-3-ty-dong]] [[clerk-2026-analyze-lat-plan]]
18. **Nghi giá trị quá phổ biến hoặc gần như toàn NULL.** Số 0, cờ "chưa xoá", cột 99,9996% NULL đều từng đánh lừa planner; thử `EXPLAIN` với chính các giá trị đó. [[invision-2017-mysql-mrr]] [[mattermost-2020-mysql-index-merge]] [[clerk-2026-analyze-lat-plan]]
19. **Phải ép plan thì ép công khai.** Mẹo gián tiếp có thể mở đường cho plan tệ hơn khi dữ liệu đổi. [[mattermost-2020-mysql-index-merge]]

## Câu hỏi mở
- Phát hiện sớm: Clerk 2026 định thêm alert cho plan flip ([[clerk-2026-analyze-lat-plan]]), Tailor 2023 alert theo latency của query ([[tailor-2023-analyze-3-ty-dong]]), nhưng cả hai chưa kể kết quả. Chưa có nguồn kể chi tiết cách **phát hiện sớm** plan thoái hoá ở production (theo dõi plan theo thời gian, `auto_explain`, `pg_stat_statements`, so sánh plan sau `ANALYZE`) hay cách ghim plan (plan hint, `pg_hint_plan`).
- Render 2024 cho rằng Ctrl+C trong `psql` chỉ dừng phía client còn backend vẫn chạy; nhận định này cần kiểm chứng (`psql` có cơ chế gửi yêu cầu huỷ, có thể bị chặn bởi proxy hay pooler ở giữa). Chưa có nguồn thứ hai nói về chuyện này.
- Hai bài Tiger Data 2026 là của nhà cung cấp, đo trên một máy 7 GB; chưa có nguồn production kể chi phí ghi của index ở quy mô lớn (replica lag, backup) trước/sau khi dọn index.
- Phần lớn nguồn là Postgres. MySQL có hai incident do giá trị kém chọn lọc ([[invision-2017-mysql-mrr]], [[mattermost-2020-mysql-index-merge]]); chưa có nguồn đối chiếu trực tiếp hai planner, hay planner của DB phân tán (CockroachDB, Vitess) khi phải chọn plan xuyên shard.
- GoCardless 2019 gợi ý partition để planner ít chọn sai nhưng không kể đã làm hay chưa.
- Liên hệ: [[vector-search-va-index-ann]] (planner cho query vector có filter), [[sharding-va-tach-database]] (tách DB như lựa chọn sau cùng), [[migration-khong-downtime]] (upgrade major và thống kê), [[su-co-va-postmortem]] (plan thoái hoá là nguyên nhân incident), [[chon-database-theo-workload]], [[failover-va-replica]] (lượng WAL do index sinh ra quyết định replica lag).
- Liên hệ: [[olap-va-query-engine]] (index và cộng sẵn trong kho OLAP).
