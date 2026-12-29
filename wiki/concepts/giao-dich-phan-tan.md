---
type: concept
name: Distributed transaction và nhất quán xuyên service
sources: [wix-2015-mysql-thay-nosql, eleme-2020-giao-dich-phan-6, ebay-2019-grit-giao-dich-phan-tan, mercari-2019-giao-dich-thanh-toan, notion-2021-shard-postgres, figma-2024-horizontal-sharding, triggerdev-2024-xmin-horizon-vacuum, shopify-2026-redis-sang-mysql, riotgames-2015-chat-phan-3-persistence, wix-2020-6-event-driven-patterns-phan-2, deno-2023-deno-kv-internals, walmart-2019-bcdr-microservices, grammarly-2023-billing-platform, stripe-2026-stripe-credits, clearstreet-2020-transactional-outbox, render-2026-ha-tang-ung-dung-agent, uber-2026-xu-ly-tai-khoan-thanh-toan, uber-2026-payments-platform-10-nam, mercari-2025-order-management-global, dropbox-2018-cross-shard-transactions, jepsen-2020-postgresql-12-3, jepsen-2023-mysql-8-0-34, optiver-2026-postgres-beyond-storage, zalando-2022-transactional-outbox-dynamodb, square-2018-sharding-cash, jepsen-2022-redpanda-21-10-1, jepsen-2025-rds-postgresql-17-4, jepsen-2013-cassandra-2-0, airbnb-2019-tranh-thanh-toan-kep, etsy-2023-payments-vitess-phan-3, netflix-2019-dblog-cdc, meta-2022-ptp-deployment, grab-2020-fare-storage-event-sourcing, stripe-2024-ledger, cockroach-2016-khong-can-atomic-clock, vitess-2016-2pc-tren-mysql, shopify-2019-idempotency-graphql, uber-2021-exactly-once-quang-cao, uber-2024-ledgerstore-index, vitess-2024-consistent-lookup-vindex, dropbox-2022-panda, materialize-2026-log-linearizable-read-committed, shopify-2021-background-jobs, airbnb-2026-skipper-workflow-engine]
---
# Distributed transaction và nhất quán xuyên service

## Bài toán
Với một DB quan hệ, `BEGIN … COMMIT` lo hết. Khi dữ liệu bị chia (shard, tách service, thêm Redis bên cạnh Postgres), một thao tác nghiệp vụ chạm nhiều nơi, và câu hỏi khó nhất trở thành **"timeout rồi, việc đó đã xảy ra chưa?"**. Có ba hướng:
1. **Giữ những thứ phải nhất quán với nhau ở cùng một DB** để vẫn dùng được transaction cục bộ.
2. **Hạ tầng lo giao dịch xuyên DB** (2PC, các protocol như GRIT).
3. **Ứng dụng lo:** saga, TCC, bù trừ, idempotency, đối soát; chấp nhận eventual consistency.

## Diễn tiến theo thời gian
- **2013 · Jepsen:** Row isolation của Cassandra chỉ là xác suất: trùng timestamp (độ phân giải mili giây trong stack) thì ghép cell từ hai ghi, khoảng 1/200 dòng hỏng. [[jepsen-2013-cassandra-2-0]]
- **2015 · Wix:** dùng MySQL như kho key/value, **không dùng transaction**. Họ thay bằng thứ tự ghi có chủ đích: ghi site trước, ghi route sau. Route chưa có thì site chưa ai tìm thấy, nên trạng thái luôn nhất quán, cùng lắm có orphan record. [[wix-2015-mysql-thay-nosql]]
- **2015 · Riot Games:** bỏ khoá và 2PC khi chuyển chat sang Riak (AP); hai server cùng sửa danh sách bạn tạo sibling, và lần đọc sau gộp **mutation log dạng CRDT** một cách xác định (hai lời mời đồng thời đều còn). [[riotgames-2015-chat-phan-3-persistence]]
- **2016 · Ele.me:** khi tách giao dịch thuận/nghịch, họ chưa tách hẳn **trạng thái** khỏi **sự kiện nghiệp vụ** phía trên. Theo tác giả, chính điều đó gây nhiều vấn đề ở ranh giới và distributed transaction về sau. [[eleme-2020-giao-dich-phan-6]]
- **2016→2026 · Uber:** nền tảng thanh toán Gulfstream: money order bất biến (điều chỉnh là money order mới), kiểm tổng bằng không trước commit cùng bút toán kép, đẩy dần nguyên tắc này lên hệ thượng nguồn (Entity Fares); microservice stateless qua Kafka, luồng người dùng đang chờ dùng Cadence; sau đó LedgerStore cho kiểm toán và ghi lô cho thực thể nóng. Hơn 1,2 tỉ thực thể sổ cái (bài 8/2026). [[uber-2026-payments-platform-10-nam]]
- **2016 · Square:** Cash App không chấp nhận transaction xuyên shard trong đường xử lý tiền: entity group (khách hàng) luôn cùng shard và ACID bên trong, ghi xuyên nhóm phải có biện pháp riêng. [[square-2018-sharding-cash]]
- **2016 · Cockroach Labs:** serializable mà không cần atomic clock: gặp giá trị trong khoảng lệch giờ thì chạy lại ở timestamp cao hơn. [[cockroach-2016-khong-can-atomic-clock]]
- **2016 · Vitess:** dựng Prepare của 2PC bên ngoài MySQL: proxy ghi câu lệnh vào redo log rồi chạy lại sau crash. Mới là đề xuất, còn để ngỏ lỗi của transaction manager. [[vitess-2016-2pc-tren-mysql]]
- **2018→2020 · Clear Street:** bỏ 2PC (theo họ chậm và phức tạp), dùng **transactional outbox + CDC (Debezium)** để publish lên Kafka nhất quán với giao dịch Postgres. [[clearstreet-2020-transactional-outbox]]
- **2018 · Dropbox:** transaction chéo shard trong Edgestore bằng 2PC sửa đổi: transaction record bền bên ngoài làm điểm commit tường minh (leader chết thì abort), staging copy-on-write (write amplification giảm tới 95%), đọc chỉ cần kiểm bảng staging nhỏ. Kiểm bằng harness dựng đồ thị thứ tự từ lịch sử (nhiều năm CPU) và chạy giao thức bóng trên production. Theo bài, khả thi vì chỉ 5–10% transaction chéo shard và cache đỡ hơn 95% đọc. [[dropbox-2018-cross-shard-transactions]]
- **2019 · eBay (GRIT):** hướng "hạ tầng lo": kết hợp OCC, 2PC và deterministic DB.
  - thực thi lạc quan ghi lại read-set/write-set;
  - mỗi DB kiểm tra xung đột rồi một bộ điều phối toàn cục ra quyết định; commit "logic" khi write-set đã ghi bền vào log;
  - áp xuống storage bất đồng bộ.

  Không khoá bi quan; hợp với giao dịch ít xung đột. [[ebay-2019-grit-giao-dich-phan-tan]]
- **2019 · Mercari (Merpay):** hướng "ứng dụng lo" cho thanh toán qua nhiều service, kể cả service bên ngoài:
  - **chốt ID giao dịch thành một pha riêng trước mọi thao tác**;
  - chia giao dịch thành các pha, coordinator là **state machine** (retry hoặc rollback theo chuyển trạng thái);
  - mọi API phía dưới phải nhận **idempotency key**;
  - bù trừ kiểu TCC (giữ chỗ → thực hiện);
  - **đối soát** sync và bất đồng bộ;
  - fault injection bắt buộc cho mọi luồng.

  Không dùng XA/2PC vì lo ngại hiệu năng, khả dụng và không áp dụng được cho bên ngoài. [[mercari-2019-giao-dich-thanh-toan]]
- **2019 · Walmart:** DR cho microservice gặp đúng định lý BAC: không thể vừa availability vừa consistency khi backup cả hệ; chọn về **trạng thái nhất quán gần nhất** bằng Entity Mutation Log + replay + consumer idempotent, chấp nhận mất một ít dữ liệu. [[walmart-2019-bcdr-microservices]]
- **2019 · Airbnb:** Orpheus, thư viện idempotency cho thanh toán SOA (không phải service, để giữ latency thấp): request chia Pre-RPC/RPC/Post-RPC, không network call trong transaction và không đụng DB trong pha RPC; lỗi chia retryable/non-retryable; lease có hạn trên idempotency key; client giữ key và retry có jitter. Theo Airbnb, nhất quán thanh toán đạt five nines khi khối lượng tăng gấp đôi. [[airbnb-2019-tranh-thanh-toan-kep]]
- **2019 · Netflix:** Giữ Elasticsearch và kho dẫn xuất sync với MySQL bằng CDC (DBLog/Delta) thay cho dual write hay transaction phân tán. [[netflix-2019-dblog-cdc]]
- **2019 · Shopify:** request thanh toán chia thành bước có tên theo loại side effect; retry chạy `recover` cho bước đã xong. [[shopify-2019-idempotency-graphql]]
- **2020→2021 · Notion:** shard theo workspace và đưa **mọi bảng nối tới `block`** vào cùng shard, chính để xoá block và cập nhật comment vẫn nằm trong một transaction. [[notion-2021-shard-postgres]]
- **2020 · Wix:** trong luồng Payments → Checkout → Delivery/Inventory, Checkout phát trùng là giao hai lần; họ dùng **Kafka transaction** gói event mới cùng offset vừa đọc và idempotent producer ở đầu luồng, để cặp consume-produce exactly-once. Chỉ phủ phần nằm trong Kafka. [[wix-2020-6-event-driven-patterns-phan-2]]
- **2020 · Jepsen (PostgreSQL):** kiểm theo tính chất bằng Elle: "repeatable read" là snapshot isolation (có G2-item), "serializable" không serializable vì bug phát hiện xung đột có từ 2011 khi có insert đồng thời; bộ test chọn tay của PostgreSQL và Hermitage bỏ sót suốt 9 năm. [[jepsen-2020-postgresql-12-3]]
- **2020→2022 · Etsy:** Chọn `transaction_mode=single` của Vitess: transaction chạm nhiều shard thì lỗi rõ ràng, thay vì `multi` (có thể commit một phần) hay `twopc` (thử nghiệm, chậm); rà tay mọi chỗ dùng transaction trước cutover. [[etsy-2023-payments-vitess-phan-3]]
- **2020 · Grab:** nhiều service cùng sửa một fare: optimistic locking theo version, client tự tính lại khi lệch, `transactionID` chống trùng khi retry. [[grab-2020-fare-storage-event-sourcing]]
- **2021 · Uber:** Flink và Kafka commit bằng 2PC theo checkpoint 2 phút; ra ngoài Kafka thì dựa vào record UUID để dedup. [[uber-2021-exactly-once-quang-cao]]
- **2021 · Shopify:** queue ở Redis không nằm trong transaction MySQL; outbox ghi job vào database trước rồi mới đẩy sang queue. [[shopify-2021-background-jobs]]
- **2022→2024 · Figma:** sharding tự xây **cố ý không hỗ trợ transaction nguyên tử xuyên shard**. Bảng cùng khoá shard được gom thành "colo" để vẫn join và transaction được bên trong. Transaction xuyên shard cho nghiệp vụ sống còn vẫn là việc còn lại. [[figma-2024-horizontal-sharding]]
- **2022 · Zalando:** Outbox không cần bảng riêng: DynamoDB Streams (CDC) làm outbox, Lambda phát event lên Nakadi, hết retry thì vào SQS DLQ và CronJob gửi lại; request chỉ còn phụ thuộc DynamoDB, đổi lại không giữ thứ tự event. Trả lời một phần câu hỏi outbox ở production. [[zalando-2022-transactional-outbox-dynamodb]]
- **2022 · Jepsen:** "Exactly-once" của Kafka/Redpanda không kiểm được vì client xử lý lại message ngay trong một transaction; cách dùng an toàn mà Redpanda gợi ý không có trong tài liệu công khai. [[jepsen-2022-redpanda-21-10-1]]
- **2022 · Meta:** API fbclock trả khoảng earliest–latest thay vì một timestamp (Window of Uncertainty khoảng 436 ns ở độ tin cậy 99,9999%); replica chờ hết khoảng này để đọc đúng thứ tự thay vì đọc quorum. [[meta-2022-ptp-deployment]]
- **2022 · Dropbox:** Panda dùng two-phase commit và hybrid logical clock trên MySQL; không có lock cho người dùng, chỉ có điều kiện kiểm lúc commit. [[dropbox-2022-panda]]
- **2023 · Deno:** Deno KV chỉ có **giao dịch không tương tác**: điều kiện (`versionstamp`), lệnh ghi và mutation không xung đột gửi một lần, xong trong 1–2 round-trip. Sequencer cấp số thứ tự tăng đơn điệu, evaluator dựng dependency graph theo lô và **thực thi suy đoán** trên kết quả chưa bền, writer ghi xuống FoundationDB; hiệu ứng chỉ lộ ra sau commit. [[deno-2023-deno-kv-internals]]
- **2023 · Grammarly:** hệ billing/payment nhiều PSP dùng **transactional outbox**, optimistic locking, idempotent message handling và retry thay cho giao dịch xuyên service (chỉ liệt kê, không có chi tiết). [[grammarly-2023-billing-platform]]
- **2023 · Uber:** lô cập nhật tài khoản: nhiều processor ở nhiều zone tranh một lô, chỉ một ghi thành công nhờ optimistic locking; audit log tạm được lưu trước rồi mới thành vĩnh viễn sau khi ghi; MicroUAC dưới 100 byte vẫn đủ cho idempotency; kiểm bằng shadow traffic so số dư cuối giữa hệ cũ và mới, khuếch đại shadow 10–15 lần để tìm trần (bài 3/2026). [[uber-2026-xu-ly-tai-khoan-thanh-toan]]
- **2023 · Jepsen (MySQL 8.0.34):** Repeatable Read mặc định của InnoDB cho phép G2-item, G-single, **lost update** và đọc không lặp lại được ngay trên một node khoẻ (một lần ghi làm giao dịch thấy thay đổi của giao dịch khác); theo Jepsen nó không phải Snapshot Isolation, nên mẫu ORM read-modify-write có thể mất thay đổi đã commit. RDS "Serializable" đọc từ replica vi phạm serializability khi `replica_preserve_commit_order=OFF`. Khuyến nghị: dùng Serializable hoặc `SELECT ... FOR UPDATE`. [[jepsen-2023-mysql-8-0-34]]
- **2024 · Trigger.dev:** queue trên Redis, trạng thái trên Postgres. Khi Postgres quá tải, hai bên lệch nhau và một số queue kẹt, phải can thiệp tay. Họ cần bảo đảm giao dịch mạnh hơn giữa hai kho. [[triggerdev-2024-xmin-horizon-vacuum]]
- **2024 · Stripe:** Ledger khớp event của nhiều hệ qua ID, không qua thứ tự; account trung gian khác 0 nghĩa là có event thiếu, muộn hoặc sai. [[stripe-2024-ledger]]
- **2024 · Uber:** index của sổ cái ghi bằng 2PC không cần coordinator bền: intent trước, bản ghi sau, người đọc chốt intent còn dở. [[uber-2024-ledgerstore-index]]
- **2024 · Vitess:** bỏ 2PC cho global index: commit theo thứ tự Pre, Main, Post nên lỗi giữa chừng chỉ để lại index thừa. [[vitess-2024-consistent-lookup-vindex]]
- **2025→2026 · Shopify:** chiều ngược lại: reservation trên Redis và sổ tồn kho trên MySQL là hai hệ, nên bước claim không nguyên tử. Họ **đưa reservation về MySQL** (mỗi đơn vị hàng một dòng + `SKIP LOCKED`) để có ACID cho cả reserve lẫn claim, bỏ hẳn một lớp bug. [[shopify-2026-redis-sang-mysql]]
- **2025 · Mercari:** quản lý đơn hàng mới cho Global App: lifecycle trạng thái theo từng mặt hàng; đặt đơn là **saga có điều phối** (kiểm tra → trừ coupon → thanh toán Merpay → ghi đơn → yêu cầu đối tác mua hộ) với giao dịch bù khi lỗi, chạy trên engine nội bộ Magician của Merpay; chọn saga thay TCC vì TCC bắt mọi module viết Try/Confirm/Cancel, chọn orchestration thay choreography để có điểm nhìn toàn cục. [[mercari-2025-order-management-global]]
- **2025 · Jepsen:** "Repeatable Read" (Snapshot Isolation) không giữ được khi đọc từ reader endpoint của RDS Multi-AZ; có thể chỉ là Parallel Snapshot Isolation. [[jepsen-2025-rds-postgresql-17-4]]
- **2026 · Stripe:** mọi dịch chuyển giá trị của credit đi qua Originated Money Transfer, vòng đời ba pha `submitted → prepared → disbursed` trong sổ cái; vòng đời credit là state machine có papertrail và duyệt hai người. Kết hợp nguy hiểm (tài khoản logic với tài khoản tiền thật) bị chặn ở tầng nền tảng chứ không trông vào caller. [[stripe-2026-stripe-credits]]
- **2026 · Render (nhà cung cấp, bài khái niệm):** agent gọi tool có tác dụng phụ trên queue at-least-once cần cả idempotency (một bước chạy hai lần) lẫn saga (một lần chạy dừng giữa chừng: mỗi hành động có hành động bù, chạy ngược thứ tự). Hành động bù cũng phải idempotent, cũng có thể lỗi nên cần retry có trần, dead-letter và lối thoát bằng tay; bù không phải mặc định khi thành công một phần là chấp nhận được. Workflow engine là chỗ tự nhiên cho saga vì đã ghi bước nào xong. [[render-2026-ha-tang-ung-dung-agent]]
- **2026 · Optiver:** tránh dual-write bằng cách chỉ ghi Postgres và phát thay đổi từ WAL (logical decoding); dùng thông tin hiển thị của transaction (`pg_current_snapshot()` trong Repeatable Read) để biết thay đổi nào đã nằm trong snapshot client nhận. [[optiver-2026-postgres-beyond-storage]]
- **2026 · Materialize:** bỏ SERIALIZABLE vì SIRead lock dồn lại gây metastable failure; thay bằng một bất biến và primary key. [[materialize-2026-log-linearizable-read-committed]]
- **2026 · Airbnb:** Skipper gọi các hàm bù trừ theo thứ tự ngược khi một bước hỏng hẳn. [[airbnb-2026-skipper-workflow-engine]]

## Các lựa chọn và đánh đổi
| Hướng | Ví dụ | Được | Mất |
|---|---|---|---|
| Gom dữ liệu liên quan vào cùng DB hoặc shard | Notion (bảng nối tới block), Figma (colo), Shopify (reservation về MySQL) | Transaction cục bộ, đơn giản | Ràng buộc cách chia; một kho có thể thành bottleneck |
| Thứ tự ghi có chủ đích | Wix (site trước, route sau) | Không cần transaction | Có orphan record; chỉ hợp ca đơn giản |
| Hạ tầng điều phối (2PC, GRIT) | eBay | Ứng dụng viết như có ACID | Cần tầng điều phối chung; OCC kém khi xung đột nhiều |
| Saga / TCC + idempotency + đối soát | Mercari | Chạy được với service ngoài, ưu tiên khả dụng | Code khó đọc (state machine), phải test lỗi và đối soát liên tục |
| Hai kho, chấp nhận lệch rồi phát hiện và bù | Trigger.dev (Redis + Postgres) | Throughput của kho chuyên dụng | Lệch khi incident, cần can thiệp |

## Quy tắc rút ra
1. **Cách rẻ nhất để có distributed transaction là không cần nó:** chọn khoá shard hoặc ranh giới service để những thứ phải nhất quán nằm cùng một nơi (Notion, Figma, Shopify). Xem [[sharding-va-tach-database]].
2. **Mọi lời gọi có thể bị retry phải idempotent**, và ID giao dịch phải được chốt trước khi gọi ra ngoài (Mercari).
3. **Eventual consistency phải được kiểm chứng**, bằng đối soát và fault injection, không chỉ bằng thiết kế (Mercari).
4. **Tách trạng thái khỏi sự kiện** để ranh giới giữa các hệ rõ ràng (Ele.me).
5. Hai kho cho cùng một trạng thái (cache/queue cộng DB) là một distributed transaction trá hình; hoặc gom về một chỗ (Shopify), hoặc chuẩn bị cơ chế phát hiện lệch (Trigger.dev). Xem [[chon-database-theo-workload]].
6. **Idempotency và bù là hai việc khác nhau:** một cho bước chạy hai lần, một cho lần chạy dừng giữa chừng; hành động bù cũng cần idempotent, retry có trần và lối thoát bằng tay. [[render-2026-ha-tang-ung-dung-agent]] (nhà cung cấp, bài khái niệm)
7. **Thêm ngữ nghĩa giao dịch mạnh vào hệ đang chạy: chứng minh bằng kiểm tính chất trên lịch sử (đồ thị thứ tự), rồi chạy giao thức mới ở shadow mode trên traffic thật, với write path cũ vẫn là source of truth.** Isolation level của DB phải đọc theo định nghĩa hình thức, không theo tên: "repeatable read" của PostgreSQL là snapshot isolation, và "serializable" từng có bug 9 năm mà test chọn tay bỏ sót. [[dropbox-2018-cross-shard-transactions]] [[jepsen-2020-postgresql-12-3]]
8. **Tên mức isolation không cho biết ngữ nghĩa:** "Repeatable Read" của PostgreSQL là Snapshot Isolation, của MySQL InnoDB thì yếu hơn và cho phép lost update; read-modify-write trong giao dịch MySQL mặc định cần `SELECT ... FOR UPDATE` hoặc Serializable. Tham số mặc định của dịch vụ managed (RDS) có thể khác upstream và phá serializability trên replica (Jepsen 2023). [[jepsen-2023-mysql-8-0-34]] [[jepsen-2020-postgresql-12-3]]
9. **Không có transaction chung thì chọn thứ tự ghi để lỗi giữa chừng để lại trạng thái vô hại,** và cho người đọc đối chiếu với bản ghi gốc. Vitess để lại index thừa, Uber để lại intent chưa chốt. [[vitess-2024-consistent-lookup-vindex]] [[uber-2024-ledgerstore-index]]
10. **Exactly-once chỉ kéo dài tới ranh giới của transaction.** Từ đó trở đi cần một key ổn định để dedup. [[uber-2021-exactly-once-quang-cao]]

## Câu hỏi mở
- **2PC trong production:** đã có Dropbox 2018 (Edgestore, 10 triệu request/giây) ([[dropbox-2018-cross-shard-transactions]]), nhưng chỉ 5–10% transaction là chéo shard và cache đỡ hơn 95% đọc; chưa có nguồn kể 2PC khi phần lớn transaction chéo shard, hay XA giữa các DB khác loại. GRIT chỉ có bài giới thiệu protocol. Uber 2024 dùng 2PC cho index của sổ cái ở production, nhưng trong phạm vi một bản ghi và các index của nó ([[uber-2024-ledgerstore-index]]).
- Saga hay outbox pattern: Clear Street (2018–2020) kể outbox + Debezium ở production nhưng chưa kể incident ([[clearstreet-2020-transactional-outbox]]); Zalando 2022 là nguồn production thứ hai: DynamoDB Streams làm outbox, Lambda + DLQ, chấp nhận lệch thứ tự event, nhưng cũng không có số liệu incident ([[zalando-2022-transactional-outbox-dynamodb]]); saga vẫn chưa có nguồn. Grammarly 2023 xác nhận dùng transactional outbox trong hệ billing nhưng chỉ liệt kê, không kể cách triển khai hay incident ([[grammarly-2023-billing-platform]]).
- Liên hệ: [[monolith-va-microservices]] (tách service sinh ra bài toán này), [[migration-khong-downtime]] (dual write cũng là một dạng giao dịch hai kho).
- Liên hệ: [[event-driven-va-message-queue]] (event và CDC thay giao dịch xuyên service; outbox: Grammarly 2023 nhắc tên, Clear Street 2020 kể cách làm).
- Đọc sâu (trả phí): [[dong-ho-la-mot-dependency]] (khi thứ tự dựa vào timestamp: Cassandra LWW, Chrono, fbclock).
- Liên hệ: [[ledger-va-doi-soat-tien]] (ghi sổ và chứng minh sổ đúng), [[event-sourcing-va-cqrs]] (lưu chuỗi thay đổi, version và idempotency key).
- Liên hệ: [[order-inventory-va-reservation]] (giữ chỗ và trừ tồn kho trong một transaction hay qua hai hệ).
- Liên hệ: [[consensus-va-consistency]] (thứ tự và quorum bên dưới giao dịch).
- Liên hệ: [[idempotency-va-dedup]] (retry an toàn giữa các service).
- Liên hệ: [[job-queue-va-workflow]] (workflow engine chạy saga).
