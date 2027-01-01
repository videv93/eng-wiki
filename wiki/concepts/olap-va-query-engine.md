---
type: concept
name: OLAP và query engine
sources: [meta-2013-presto, linkedin-2014-pinot, netflix-2014-presto-tren-aws, meta-2014-audience-insights-query-engine, cloudflare-2018-http-analytics-clickhouse, meta-2015-presto-orc, pinterest-2019-presto, lyft-2019-presto-infrastructure, grab-2019-presto-talariadb, linkedin-2019-pinot-star-tree, meta-2019-aria-presto, uber-2021-pinot-real-time-ingestion, uber-2022-presto-alluxio-local-cache, clickhouse-2023-internal-data-warehouse, trip-2024-logging-50pb-clickhouse, uber-2024-pinot-low-latency, uber-2024-dem-chuyen-bang-pinot, uber-2024-pinot-xoa-upsert, clickhouse-2024-tien-hoa-observability-sql, linkedin-2025-pinot-hoptimator, grab-2025-pinot-partner-gateway, stripe-2025-realtime-analytics-billing, triggerdev-2026-trql-clickhouse, triggerdev-2026-su-co-runs-list, snowflake-2026-adaptive-warehouses]
---
# OLAP và query engine

## Bài toán
Query phân tích đọc rất nhiều dòng để trả về vài con số. Database online không dựng cho việc đó. Có hai hướng, và công ty lớn thường dùng cả hai:

- **Query engine** (Presto) đọc thẳng file trong data lake. Hỏi gì cũng được, nhưng mất vài giây trở lên.
- **Kho OLAP** (Pinot, ClickHouse) nạp dữ liệu vào format riêng, có index. Trả lời dưới một giây, với điều kiện đã chuẩn bị đúng cho câu hỏi.

Cái khó chung: một query xấu có thể đọc cả bảng và làm chậm mọi người.

## Diễn tiến theo thời gian
- **2012→2013 · Facebook:** Presto chạy query trong RAM, chuyển dữ liệu thẳng giữa các stage; khoảng 10 lần nhanh hơn Hive với phần lớn query. [[meta-2013-presto]]
- **2012→2014 · LinkedIn:** Pinot ra đời vì Oracle và Voldemort không hợp với phân tích cho người dùng cuối; hết hạn dữ liệu chỉ là bỏ segment. [[linkedin-2014-pinot]]
- **2014 · Netflix:** Presto đọc S3 bằng cluster riêng, khoảng 2.500 query mỗi ngày; pipeline quan trọng vẫn để Hive. [[netflix-2014-presto-tren-aws]]
- **2014 · Facebook:** Audience Insights cắt node chậm khi đã đủ node trả lời; p99 giảm hơn 90%, kết quả thiếu vài phần trăm. [[meta-2014-audience-insights-query-engine]]
- **2014→2018 · Cloudflare:** ClickHouse thay Postgres và Citus cho 6 triệu request mỗi giây; materialized view thay cron. [[cloudflare-2018-http-analytics-clickhouse]]
- **2015 · Facebook:** reader ORC mới cho Presto: đọc theo cột, bỏ đoạn không khớp, chỉ giải mã cột khi cần. [[meta-2015-presto-orc]]
- **2016→2019 · Pinterest:** cluster riêng cho query gõ tay và query theo lịch; controller tự tắt worker chậm. [[pinterest-2019-presto]]
- **2017→2019 · Lyft:** gateway trước nhiều cluster Presto; trần 30 phút mỗi query nên bảo trì không downtime. [[lyft-2019-presto-infrastructure]]
- **2019 · Grab:** TalariaDB chỉ giữ một giờ gần nhất, Presto ghép với dữ liệu cũ trên S3. [[grab-2019-presto-talariadb]]
- **2019 · LinkedIn:** star-tree index cộng sẵn vừa đủ, để số dòng phải đọc có trần. [[linkedin-2019-pinot-star-tree]]
- **2019 · Facebook:** Aria đẩy filter xuống reader và tự đổi thứ tự filter; mới là prototype. [[meta-2019-aria-presto]]
- **2021 · Uber:** Pinot nạp tiếp được khi HDFS chết, nhờ lấy segment từ server khác. [[uber-2021-pinot-real-time-ingestion]]
- **2022 · Uber:** cache trên đĩa của worker Presto; chọn bảng đáng cache thì hit rate từ 65% lên hơn 90%. [[uber-2022-presto-alluxio-local-cache]]
- **2022→2023 · ClickHouse:** data warehouse nội bộ; insert chờ đủ ba replica, vì bước sau có thể đọc thiếu. [[clickhouse-2023-internal-data-warehouse]]
- **2022→2024 · Trip.com:** log từ Elasticsearch sang ClickHouse, rồi chia một bảng theo ngày trên nhiều cluster. [[trip-2024-logging-50pb-clickhouse]]
- **2024 · Uber:** hơn 500 bảng Pinot dựng từ data lake qua một luồng tự phục vụ. [[uber-2024-pinot-low-latency]]
- **2024 · Uber:** index của Pinot nằm trong từng segment; bloom filter giảm số segment phải xử lý từ 4.829 xuống 48. [[uber-2024-dem-chuyen-bang-pinot]]
- **2024 · Uber:** bảng upsert giữ mọi key trong RAM, nên xoá phải dọn cả RAM lẫn đĩa. [[uber-2024-pinot-xoa-upsert]]
- **2024 · ClickHouse:** theo ClickHouse, ordering key phải theo cách người dùng lọc, không theo schema chuẩn. [[clickhouse-2024-tien-hoa-observability-sql]]
- **2024→2025 · LinkedIn:** Pinot tự đặt hàng pipeline nạp, thay vì nhờ từng team phát dữ liệu. [[linkedin-2025-pinot-hoptimator]]
- **2025 · Grab:** star-tree đưa một query từ 43 giây xuống 0,2 giây; dữ liệu từ 192 lên 373 GB. [[grab-2025-pinot-partner-gateway]]
- **2025 · Stripe:** engine mới của Pinot tính theo cửa sổ thời gian lúc query, nên bỏ được bước cộng sẵn. [[stripe-2025-realtime-analytics-billing]]
- **2026 · Trigger.dev:** khách viết SQL trên ClickHouse dùng chung, qua một ngôn ngữ tự chèn điều kiện tenant. [[triggerdev-2026-trql-clickhouse]]
- **2026 · Trigger.dev:** query đọc tranh RAM với merge thành feedback loop, runs list suy giảm sáu tiếng. [[triggerdev-2026-su-co-runs-list]]
- **2026 · Snowflake:** theo Snowflake, sửa rải rác thì ghi delta nhỏ thay vì viết lại cả partition. [[snowflake-2026-adaptive-warehouses]]

## Các lựa chọn và đánh đổi
**Engine nào cho việc nào?**

| Nhu cầu | Cách | Mất | Nguồn |
|---|---|---|---|
| Khám phá, báo cáo nội bộ, vài chục QPS | Presto trên lake | Vài giây trở lên | [[uber-2024-pinot-low-latency]] [[netflix-2014-presto-tren-aws]] |
| Dashboard cho khách, p99 dưới một giây | Pinot | Phải nạp và chọn index trước | [[linkedin-2014-pinot]] [[uber-2024-pinot-low-latency]] |
| Log và event, ghi rất nhiều | ClickHouse | Ordering key chọn sai thì phải nạp lại | [[cloudflare-2018-http-analytics-clickhouse]] [[trip-2024-logging-50pb-clickhouse]] |
| Chỉ phần vừa xảy ra mới cần nhanh | Kho nhỏ cho phần mới, ghép với lake | Thêm một hệ phải nuôi | [[grab-2019-presto-talariadb]] |

**Làm sao để query đọc ít đi?**

| Cách | Hợp khi | Mất | Nguồn |
|---|---|---|---|
| Sắp dữ liệu theo cột hay lọc | Query lọc cùng một cột | Một bảng chỉ có một thứ tự | [[clickhouse-2024-tien-hoa-observability-sql]] [[uber-2024-dem-chuyen-bang-pinot]] |
| Bloom filter, min/max cho từng mảnh | Tìm vài giá trị trong hàng nghìn mảnh | Min/max vô dụng với ID xáo trộn | [[uber-2024-dem-chuyen-bang-pinot]] [[meta-2015-presto-orc]] |
| Cộng sẵn khi ghi | Vài kiểu tổng hỏi đi hỏi lại | Câu hỏi mới thì không có | [[cloudflare-2018-http-analytics-clickhouse]] |
| Star-tree | Nhiều tổ hợp cột | Thêm 12% tới gần gấp đôi chỗ | [[linkedin-2019-pinot-star-tree]] [[grab-2025-pinot-partner-gateway]] |
| Cache trên đĩa của worker | Dữ liệu ở xa, một số bảng rất hay đọc | Phải chọn bảng | [[uber-2022-presto-alluxio-local-cache]] |

**Chặn query xấu ở đâu?**

| Chỗ chặn | Chặn được gì | Nguồn |
|---|---|---|
| Ngôn ngữ riêng | Lệnh nguy hiểm, quên lọc tenant | [[triggerdev-2026-trql-clickhouse]] |
| Gateway trước các cluster | Quá QPS, quét quá nhiều; đưa query nặng sang chỗ khác | [[trip-2024-logging-50pb-clickhouse]] [[lyft-2019-presto-infrastructure]] |
| Cluster riêng theo loại việc | Query gõ tay làm chậm query theo lịch | [[pinterest-2019-presto]] |
| Trần RAM và thời gian mỗi query | Một query chiếm cả cluster | [[pinterest-2019-presto]] [[lyft-2019-presto-infrastructure]] |

## Quy tắc rút ra
1. **Viết ra các câu sẽ hỏi rồi mới chọn thứ tự sắp và index.** [[clickhouse-2024-tien-hoa-observability-sql]] [[cloudflare-2018-http-analytics-clickhouse]]
2. **Index tìm nhanh không cứu được query khớp quá nhiều dòng.** Lúc đó phải cộng sẵn. [[linkedin-2019-pinot-star-tree]]
3. **Hỏi index thuộc cả bảng hay từng mảnh.** Index từng mảnh vẫn phải mở mọi mảnh. [[uber-2024-dem-chuyen-bang-pinot]]
4. **Đặt trần thời gian cho mọi query.** Nó chặn query xấu, và cho biết phải chờ bao lâu trước khi tắt một cluster. [[lyft-2019-presto-infrastructure]]
5. **Đặt một gateway trước cluster càng sớm càng tốt.** Có nó mới thêm cluster, nâng cấp, dời dữ liệu mà người dùng không biết. [[lyft-2019-presto-infrastructure]] [[trip-2024-logging-50pb-clickhouse]] [[pinterest-2019-presto]]
6. **Nạp và query dùng chung máy thì phải giảm cả hai.** Bỏ phần thừa trước khi tới kho, hoặc đọc ở replica riêng. [[linkedin-2025-pinot-hoptimator]] [[triggerdev-2026-su-co-runs-list]]
7. **Điều kiện tenant do hệ thống chèn, không do người viết query.** [[triggerdev-2026-trql-clickhouse]]
8. **Hỏi người dùng có chịu được kết quả thiếu không.** Nếu được thì bỏ được replica, hoặc cắt node chậm. [[grab-2019-presto-talariadb]] [[meta-2014-audience-insights-query-engine]]

## Câu hỏi mở
- Star-tree tốn bao nhiêu chỗ? LinkedIn đo thêm 12% trên TPC-H, Grab đo thêm 94% trên dữ liệu thật. Grab đặt mỗi lá một dòng, tức cộng sẵn nhiều nhất; chưa có nguồn đo nhiều ngưỡng trên cùng một bảng.
- Cộng sẵn hay tính lúc query? Cloudflare 2018 và Grab 2025 cộng sẵn, Stripe 2025 bỏ được bước đó nhờ engine mạnh hơn. Chưa có nguồn nêu mốc nào thì nên đổi.
- Cache có đáng cho Presto không? Netflix 2014 nói không với cache trong RAM, vì query quá rải rác; Uber 2022 nói có, nếu chỉ cache bảng chọn sẵn.
- Chưa có nguồn nào chạy cùng một workload trên cả Pinot lẫn ClickHouse.
- Liên hệ: [[pipeline-du-lieu-va-analytics]], [[query-planner-va-hieu-nang-truy-van]], [[cdc-va-lakehouse]], [[multi-tenancy-va-co-lap-tenant]], [[observability-va-monitoring]], [[counter-va-aggregation-gan-dung]].
