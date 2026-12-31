---
type: concept
name: Data modelling theo access pattern
sources: [linkedin-2016-knowledge-graph, discord-2017-billions-messages, shopify-2017-hai-domain-model-amazon, slack-2018-workspace-preferences-eav, yelp-2018-fast-order-search, expedia-2018-dynamodb-data-modeling, shopify-2020-type-2-dimensional, walmart-2020-retail-graph, grab-2020-fare-storage-event-sourcing, notion-2021-data-model-block, allegro-2021-data-model-mongodb-size, paypal-2021-graph-database-chong-gian-lan, airbnb-2026-identity-graph, grab-2022-orders-oltp-olap, shopify-2022-double-entry-transition-tables, monzo-2024-incremental-modelling, airbnb-2025-du-lieu-da-san-pham, monzo-2026-data-mesh-data-model, yelp-2016-quang-cao-cassandra]
---
# Data modelling theo access pattern

## Bài toán
Cùng một dữ liệu có thể lưu theo nhiều hình: một hàng, một blob, nhiều hàng, một document, một cạnh trong đồ thị, một chuỗi event. Hình nào cũng làm vài câu hỏi rẻ đi và vài câu hỏi đắt lên. Trang này theo dõi bốn câu hỏi lặp lại ở nhiều công ty:
1. Chọn **key và độ mịn** theo query nào?
2. **Một model hay nhiều model** cho cùng dữ liệu (ghi, đọc, phân tích)?
3. Giữ **state hiện tại hay lịch sử**?
4. Ai được dựa vào model này, và **đổi nó về sau** tốn gì?

Chọn loại database nằm ở [[chon-database-theo-workload]]; chia dữ liệu ra nhiều máy ở [[sharding-va-tach-database]].

## Diễn tiến theo thời gian
- **2016 · LinkedIn:** dữ liệu do thành viên gõ được ánh xạ về entity có ID; cạnh *explicit* và *inferred* giữ riêng, mỗi thuộc tính có điểm tin cậy. [[linkedin-2016-knowledge-graph]]
- **2016 · Yelp:** partition key theo chiến dịch hợp query lẻ nhưng làm báo cáo tháng đọc hàng nghìn partition; loại đọc đó cần bảng thứ hai theo ngày. [[yelp-2016-quang-cao-cassandra]]
- **2017 · Discord:** primary key `((channel_id, bucket), message_id)` trên Cassandra. Bucket khoảng 10 ngày giữ mỗi partition dưới 100 MB, đọc theo kênh vẫn đúng thứ tự thời gian. [[discord-2017-billions-messages]]
- **2017 · Shopify:** nối domain model của Amazon và Shopify buộc app lưu order gốc, dù constraint ban đầu là không lưu. [[shopify-2017-hai-domain-model-amazon]]
- **2018 · Slack:** tuỳ chọn workspace rời một JSON blob (có blob vượt 55 KB) sang bảng EAV, mỗi tuỳ chọn một hàng, để đọc và invalidate cache từng cái. [[slack-2018-workspace-preferences-eav]]
- **2018 · Yelp:** MySQL giữ state machine của order, Elasticsearch giữ document denormalize từ hơn 15 bảng, dựng qua binlog, trễ 10–20 giây. [[yelp-2018-fast-order-search]]
- **2018 · Expedia (bài hướng dẫn):** liệt kê query trước rồi mới chọn partition key; dữ liệu chia đều không có nghĩa tải chia đều. [[expedia-2018-dynamodb-data-modeling]]
- **2020 · Shopify:** Type 2 dimensional model giữ lịch sử của bảng cập nhật tại chỗ, dựng từ event log sau commit. [[shopify-2020-type-2-dimensional]]
- **2020 · Walmart:** product graph so labeled property graph với RDF và chọn loại đầu; triple có độ tin cậy thấp phải qua người duyệt. [[walmart-2020-retail-graph]]
- **2020 · Grab:** fare tách khỏi bảng booking, lưu thành chuỗi event; metadata là bytes với storage service nên team thêm field không cần deploy nó. [[grab-2020-fare-storage-event-sourcing]]
- **2021 · Notion:** mọi nội dung là block; thuộc tính tách khỏi loại, con trỏ xuống để render và con trỏ lên để tính quyền. [[notion-2021-data-model-block]]
- **2021 · Allegro (thí nghiệm):** document database lưu schema trong từng document, nên tên field, `null` và ID kiểu string chiếm dung lượng thật. [[allegro-2021-data-model-mongodb-size]]
- **2021 · PayPal:** quan hệ giữa tài khoản lưu thành đồ thị, Gremlin trên Aerospike; query 2 hop trung bình khoảng 10 ms. [[paypal-2021-graph-database-chong-gian-lan]]
- **2021→2026 · Airbnb:** identity graph đi từ bảng quan hệ cộng danh sách edge dạng JSON, qua graph database SaaS (2021), tới JanusGraph trên DynamoDB; 7 tỉ node, 11 tỉ edge, query 4–8 hop (2026). [[airbnb-2026-identity-graph]]
- **2022 · Grab:** order tách hai model: DynamoDB theo `order_id` cho giao dịch, MySQL cho lịch sử và thống kê; sparse index chỉ chứa order đang chạy. [[grab-2022-orders-oltp-olap]]
- **2022 · Shopify:** double entry transition table ghi mỗi lần đổi state thành hai dòng -1/+1, để đếm bằng phép cộng. [[shopify-2022-double-entry-transition-tables]]
- **2024 · Monzo:** model incremental cho hơn 3 tỉ event mỗi ngày, kèm full refresh định kỳ để sửa drift. [[monzo-2024-incremental-modelling]]
- **2025 · Airbnb:** warehouse đón thêm sản phẩm mới: mỗi domain hoặc tách hẳn hoặc gộp hẳn, cấm model lai. [[airbnb-2025-du-lieu-da-san-pham]]
- **2026 · Monzo:** hơn 100 team, 12.000 model dbt: bốn lớp cố định, chỉ model khai báo là interface mới được team khác dùng, CI kiểm chuẩn. [[monzo-2026-data-mesh-data-model]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Blob trong một hàng | Đơn giản, đọc một lần là đủ | Đọc thừa, sửa một phần là invalidate cả khối | [[slack-2018-workspace-preferences-eav]] |
| Mỗi thuộc tính một hàng (EAV) | Thêm thuộc tính không đổi schema | Kiểu dữ liệu phải giữ ở code | [[slack-2018-workspace-preferences-eav]] |
| Denormalize thành document | Một lần đọc, search linh hoạt | Trễ, thêm pipeline, phải kiểm thiếu hụt | [[yelp-2018-fast-order-search]] |
| Thêm hậu tố vào hot key | Rải tải ghi | Đọc cả nhóm thành scatter-gather | [[expedia-2018-dynamodb-data-modeling]] |
| Danh sách edge trong key-value store | Dùng kho sẵn có | Càng dày càng đắt | [[airbnb-2026-identity-graph]] |
| Graph engine trên kho key-value | Đi nhiều hop, vẫn dùng storage đã quen | Phải tự sửa engine và query | [[paypal-2021-graph-database-chong-gian-lan]], [[airbnb-2026-identity-graph]] |
| Lịch sử theo khoảng (Type 2) | Hỏi được state tại một thời điểm | Dựng từ log có thể thiếu event | [[shopify-2020-type-2-dimensional]] |
| Lịch sử theo biến động (+1/-1) | Đếm bằng phép cộng, thêm thuộc tính không phải sửa query | Bản đầu tốn công dựng | [[shopify-2022-double-entry-transition-tables]] |

## Quy tắc rút ra
1. **Viết danh sách query trước khi vẽ bảng,** gồm cả query sắp có (vì đổi key nghĩa là dựng lại dữ liệu). [[expedia-2018-dynamodb-data-modeling]] [[discord-2017-billions-messages]]
2. **Khi hai nhóm query cần hai hình khác nhau thì giữ một model ghi và dựng model đọc từ log của nó,** đừng ép một bảng làm cả hai. [[yelp-2018-fast-order-search]] [[grab-2022-orders-oltp-olap]]
3. **Model dẫn xuất phải dựng lại được và phải được đối chiếu định kỳ** (vì thiếu dữ liệu không tự báo lỗi). [[yelp-2018-fast-order-search]] [[monzo-2024-incremental-modelling]]
4. **Lấy lịch sử từ log của database thay vì từ code app khi có thể** (vì app không phải nơi duy nhất ghi). [[shopify-2020-type-2-dimensional]]
5. **Tách phần hay đổi khỏi phần ổn định:** thuộc tính khỏi loại, metadata khỏi storage service. [[notion-2021-data-model-block]] [[grab-2020-fare-storage-event-sourcing]]
6. **Khi nối hai domain model thì giữ bản gốc của bên chi tiết hơn** (vì chiều ngược lại sẽ cần nó). [[shopify-2017-hai-domain-model-amazon]]
7. **Khi nhiều team đọc chung thì đánh dấu rõ model nào là contract** (vì model nội bộ sẽ đổi mà không báo). [[monzo-2026-data-mesh-data-model]]

## Câu hỏi mở
- Cấm model lai (Airbnb 2025, cho warehouse) và giữ nhiều model cho cùng dữ liệu (Yelp, Grab, cho hệ online) là lời khuyên cho hai bối cảnh khác nhau; chưa có nguồn nào kể cả hai trong cùng một công ty.
- Chưa có nguồn kể chi phí đổi primary key của một bảng lớn đang chạy, ngoài các bài shard.
- Các bài đồ thị không nêu chi phí so với giữ trong database quan hệ có index tốt.
- Liên hệ: [[chon-database-theo-workload]], [[pipeline-du-lieu-va-analytics]], [[event-sourcing-va-cqrs]] (lưu event thay cho state), [[migration-khong-downtime]] (đổi model khi đang chạy).
