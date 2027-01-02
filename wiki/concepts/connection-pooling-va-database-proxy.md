---
type: concept
name: Connection pooling và database proxy
sources: [uber-2016-postgres-sang-mysql, airbnb-2016-maxscale-proxy, gocardless-2017-incident-postgres, zalando-2020-pgbouncer-kubernetes, shopify-2021-proxysql-query-rules, planetscale-2023-vitess-settings-pool, neon-2023-giam-round-trip-ket-noi, notion-2023-great-re-shard, figma-2023-db-growing-pains, shopify-2026-redis-sang-mysql, triggerdev-2026-nang-cap-db-56tb, inngest-2026-su-co-thang-9, github-2018-mysql-ha, yelp-2020-mysql-failover, github-2020-su-co-mysql1, grab-2018-database-timeout-rails, scylladb-2026-connection-storm]
---
# Connection pooling và database proxy

## Bài toán
Connection tới database là tài nguyên có trần, thường cạn trước CPU. Mỗi app server giữ vài connection, nhân với hàng trăm server là vượt trần, dù phần lớn đang rảnh. Pool dùng chung giải được việc đó; khi đã có một proxy đứng giữa, người ta dùng nó cho nhiều việc khác: đổi database không downtime, chặn query xấu, đo ai đang giữ tài nguyên. Đổi lại, proxy thành thứ mọi service cùng phụ thuộc.

## Diễn tiến theo thời gian
- **2010→2023 · PlanetScale (Vitess):** pool chung ra đời ở YouTube năm 2010; về sau câu `SET` của ORM buộc tách connection khỏi pool, tới khi có settings pool. [[planetscale-2023-vitess-settings-pool]]
- **2016 · Uber:** theo Uber, Postgres khó khăn khi vượt vài trăm connection hoạt động; bug để connection "idle in transaction" từng gây downtime dài. [[uber-2016-postgres-sang-mysql]]
- **2016 · Airbnb:** fork MaxScale để thêm pool, giữ liên kết tới khi transaction commit. [[airbnb-2016-maxscale-proxy]]
- **2017 · GoCardless:** tạm dừng query ở PgBouncer để đổi primary mà client không thấy lỗi. [[gocardless-2017-incident-postgres]]
- **2018 · GitHub:** HAProxy sau địa chỉ anycast giấu primary khỏi ứng dụng; đổi lại primary không còn biết ứng dụng nào gọi. [[github-2018-mysql-ha]]
- **2018 · Grab:** pool giữ kết nối tới database đã chết; request chờ `read_timeout` cộng `connect_timeout`. [[grab-2018-database-timeout-rails]]
- **2020 · Zalando:** PgBouncer thành component riêng trên Kubernetes; hai instance chung một core vật lý làm latency gần gấp đôi. [[zalando-2020-pgbouncer-kubernetes]]
- **2020 · Yelp:** ProxySQL giữ connection tới cả primary lẫn replica, nên failover không cần mở connection mới. [[yelp-2020-mysql-failover]]
- **2020 · GitHub:** ProxySQL sập nhiều lần khi tải lên cao; giới hạn file descriptor thật là 65.536 dù cấu hình hơn một tỉ. [[github-2020-su-co-mysql1]]
- **2021 · Shopify:** query rule động trên hàng nghìn ProxySQL để chuyển, viết lại hoặc chặn query lúc có incident, có dry run và TTL. [[shopify-2021-proxysql-query-rules]]
- **2022→2023 · Notion:** shard thêm database làm số connection của PgBouncer nhân lên, nên phải shard luôn PgBouncer trước. [[notion-2023-great-re-shard]]
- **2023 · Figma:** PgBouncer là chỗ tạm dừng và đổi hướng khi tách bảng sang database mới. [[figma-2023-db-growing-pains]]
- **2023 · Neon (nhà cung cấp):** client serverless không pool được, nên giảm bước kết nối từ chín xuống bốn round-trip. [[neon-2023-giam-round-trip-ket-noi]]
- **2026 · Shopify:** latency ổn và CPU chưa đầy mà vẫn chạm trần; gắn tag vào query và đo ở ProxySQL cho thấy checkout giữ connection quá lâu. [[shopify-2026-redis-sang-mysql]]
- **2026 · Trigger.dev:** cutover lần đầu thất bại vì connection cũ trong PgBouncer còn giữ username cũ. [[triggerdev-2026-nang-cap-db-56tb]]
- **2026 · Inngest:** query bị lock giữ hết pool dùng chung; mọi service cùng lỗi, và PgBouncer hồi phục chậm hơn database khoảng mười phút. [[inngest-2026-su-co-thang-9]]
- **2026 · ScyllaDB:** client nối thẳng tới từng CPU core, nên phần mở kết nối phải chịu được hàng trăm nghìn kết nối. [[scylladb-2026-connection-storm]]

## Các lựa chọn và đánh đổi
| Pool ở đâu | Được | Mất | Nguồn |
|---|---|---|---|
| Trong ứng dụng | Không thêm chặng network | Tổng connection tăng theo số server | [[planetscale-2023-vitess-settings-pool]] |
| Proxy riêng | Có trần chung, đổi hướng được | Thêm chặng network, thêm điểm hỏng | [[zalando-2020-pgbouncer-kubernetes]], [[airbnb-2016-maxscale-proxy]] |
| Không pool, kết nối rẻ đi | Hợp với serverless | Vẫn tốn vài round-trip mỗi request | [[neon-2023-giam-round-trip-ket-noi]] |

## Quy tắc rút ra
1. **Đo thời gian giữ connection theo từng luồng nghiệp vụ,** vì CPU thấp không có nghĩa là còn chỗ. [[shopify-2026-redis-sang-mysql]]
2. **Chia pool theo workload,** vì một workload bị lock có thể giữ hết connection của mọi service. [[inngest-2026-su-co-thang-9]]
3. **Tính lại số connection trước khi thêm shard hay thêm proxy:** tổng là tích của hai bên. [[notion-2023-great-re-shard]]
4. **Coi connection đang mở là state.** Cài đặt session, username và transaction dở dang đều sống trong đó. [[planetscale-2023-vitess-settings-pool]] [[triggerdev-2026-nang-cap-db-56tb]]
5. **Tận dụng proxy làm công tắc cutover,** nhưng diễn tập với connection đang mở. [[gocardless-2017-incident-postgres]] [[figma-2023-db-growing-pains]] [[triggerdev-2026-nang-cap-db-56tb]]
6. **Can thiệp query ở proxy thì phải có dry run và hạn dùng.** [[shopify-2021-proxysql-query-rules]]

## Câu hỏi mở
- Chưa có nguồn nêu cách chọn **kích thước pool** bằng số đo, ngoài các con số cấu hình cụ thể.
- Cách xả nhanh một pool đã bão hoà vẫn là việc Inngest đang tìm.
- Chưa có nguồn so sánh pool theo transaction với pool theo session ở production, gồm cả tính năng bị mất.
- Liên hệ: [[sharding-va-tach-database]], [[migration-khong-downtime]], [[load-shedding-va-backpressure]] (pool là một dạng giới hạn concurrency), [[batching-va-round-trip]].
