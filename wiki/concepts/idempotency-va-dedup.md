---
type: concept
name: Idempotency và dedup
sources: [google-2016-distributed-cron, segment-2017-dedup-kafka-rocksdb, airbnb-2019-tranh-thanh-toan-kep, shopify-2019-idempotency-graphql, mercari-2019-giao-dich-thanh-toan, mixpanel-2019-dedup-luc-doc, appian-2019-jepsen-chaos-testing-phan-3, wix-2020-6-event-driven-patterns-phan-2, uber-2021-exactly-once-quang-cao, jepsen-2022-redpanda-21-10-1, warpstream-2024-billing-theo-usage, warpstream-2023-idempotent-producer, warpstream-2024-compacted-topic-hai-luot-doc, shopify-2021-background-jobs, grab-2024-membership-temporal, airbnb-2026-skipper-workflow-engine, amazon-2019-timeout-retry-jitter, zalando-2023-chon-timeout]
---
# Idempotency và dedup

## Bài toán
Client gửi một request rồi bị timeout. Nó không biết việc đã xong chưa, nên gửi lại. Không gửi lại thì mất; gửi lại thì có thể làm hai lần: trừ tiền hai lần, đếm hai lần, giao hàng hai lần.

"Exactly-once" vì thế thường là **ít nhất một lần cộng với nhận ra bản trùng**. Phần khó là nhớ những gì đã thấy: nhớ ở đâu, nhớ bao lâu, và ghi nhớ cùng lúc với làm việc thế nào.

## Diễn tiến theo thời gian
- **2016 · Google:** cron đặt tên job theo tên cron và giờ dự kiến, để leader mới tra được lần nào đã tạo. [[google-2016-distributed-cron]]
- **2017 · Segment:** dedup 60 tỉ ID trong RocksDB, chia partition theo ID; topic đầu ra là source of truth khi worker chết. [[segment-2017-dedup-kafka-rocksdb]]
- **2019 · Airbnb:** Orpheus chia request thành ba pha, không gọi network trong transaction. [[airbnb-2019-tranh-thanh-toan-kep]]
- **2019 · Shopify:** mỗi bước có tên và có hàm `recover`, nên retry biết phải làm tiếp từ đâu. [[shopify-2019-idempotency-graphql]]
- **2019 · Mercari:** chốt ID giao dịch thành một pha riêng trước mọi thao tác. [[mercari-2019-giao-dich-thanh-toan]]
- **2019 · Mixpanel:** nhận hết, đánh dấu bản trùng lúc compaction, bỏ qua lúc đọc; không có giới hạn cửa sổ. [[mixpanel-2019-dedup-luc-doc]]
- **2019 · Appian:** thư viện client tự retry ghi một message hai lần; hệ bỏ qua bản thừa nhưng tự kẹt hơn hai phút. [[appian-2019-jepsen-chaos-testing-phan-3]]
- **2019 · Amazon:** API có side effect chỉ retry được khi idempotent, ví dụ token của EC2 RunInstances. [[amazon-2019-timeout-retry-jitter]]
- **2020 · Wix:** khi mọi consumer đều phải tự dedup thì chuyển sang phát event trong transaction của Kafka. [[wix-2020-6-event-driven-patterns-phan-2]]
- **2021 · Uber:** transaction chỉ bao được Flink và Kafka; ra ngoài thì dựa vào record UUID. [[uber-2021-exactly-once-quang-cao]]
- **2021 · Shopify:** worker im lặng thì phải chọn: có thể chạy hai lần hoặc có thể không chạy; chọn chạy lại thì job phải idempotent. [[shopify-2021-background-jobs]]
- **2022 · Jepsen (Redpanda):** ghi trùng ngay với cấu hình mặc định, vì client bật idempotence mà server chưa bật. [[jepsen-2022-redpanda-21-10-1]]
- **2023 · WarpStream:** Agent ghi cả batch trùng; metadata store so số thứ tự lúc commit và không bao giờ trả batch trùng cho consumer. [[warpstream-2023-idempotent-producer]]
- **2023 · Zalando:** `Idempotency-Key` để retry thao tác ghi sau timeout. [[zalando-2023-chon-timeout]]
- **2024 · WarpStream:** metering luôn nghiêng về gửi lại, để hệ billing dedup bằng idempotency key. [[warpstream-2024-billing-theo-usage]]
- **2024 · WarpStream:** dedup theo key bằng hai lượt đọc và một bảng hash: 128 MB nhớ được hơn 5 triệu key. [[warpstream-2024-compacted-topic-hai-luot-doc]]
- **2024 · Grab:** retry cả bước sinh key mới nên quyền lợi bị trao hai lần; chuyển key vào state của workflow. [[grab-2024-membership-temporal]]
- **2026 · Airbnb:** action chạy lại nếu process chết trước khi checkpoint, nên durable execution vẫn cần idempotent. [[airbnb-2026-skipper-workflow-engine]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Idempotency key kèm bảng ghi trạng thái | Trả lại đúng kết quả cũ | Thêm lần ghi database cho mỗi request | [[shopify-2019-idempotency-graphql]] [[airbnb-2019-tranh-thanh-toan-kep]] |
| Dedup lúc nhận, trong một cửa sổ | Phía sau sạch | Bản trùng tới muộn vẫn lọt; thêm một kho ID | [[segment-2017-dedup-kafka-rocksdb]] |
| Đánh dấu rồi bỏ qua lúc đọc | Không giới hạn thời gian, sửa lại được | Tốn chỗ; query chậm hơn một chút | [[mixpanel-2019-dedup-luc-doc]] |
| Ghi cả bản trùng, bỏ lúc commit metadata | Không thêm round-trip hay lock trước khi ghi | Mọi lượt đọc phải qua metadata; bản trùng chiếm chỗ tới lần compaction | [[warpstream-2023-idempotent-producer]] |
| Transaction của Kafka | Consumer khỏi tự dedup | Chỉ trong phạm vi Kafka | [[uber-2021-exactly-once-quang-cao]] [[wix-2020-6-event-driven-patterns-phan-2]] |
| Tên suy ra được từ nội dung việc | Không cần kho riêng | Tên phải đủ để phân biệt từng lần chạy | [[google-2016-distributed-cron]] |

## Quy tắc rút ra
1. **Timeout là "chưa biết", không phải "thất bại".** [[appian-2019-jepsen-chaos-testing-phan-3]] [[mercari-2019-giao-dich-thanh-toan]]
2. **Đặt ID trước khi làm bất cứ việc gì,** và để ID đi theo suốt đường. [[mercari-2019-giao-dich-thanh-toan]] [[uber-2021-exactly-once-quang-cao]]
3. **Đưa bản trùng về cùng một chỗ.** Chia partition hay shard theo thứ mà hai bản trùng chắc chắn giống nhau. [[segment-2017-dedup-kafka-rocksdb]] [[mixpanel-2019-dedup-luc-doc]]
4. **Đừng trộn ghi database với gọi ra ngoài trong một bước.** [[shopify-2019-idempotency-graphql]] [[airbnb-2019-tranh-thanh-toan-kep]]
5. **Biết bảo đảm exactly-once dừng ở đâu,** rồi đặt idempotency key ở ranh giới đó. [[uber-2021-exactly-once-quang-cao]]
6. **Kiểm cấu hình ở cả hai phía.** [[jepsen-2022-redpanda-21-10-1]]
7. **Bộ nhớ có hạn thì nhớ hash và vị trí, đừng nhớ dữ liệu.** [[warpstream-2024-compacted-topic-hai-luot-doc]]

## Câu hỏi mở
- Segment thấy khoảng 0,6% bản trùng trong bốn tuần; chưa có nguồn đo bao nhiêu bản tới sau khi cửa sổ đóng.
- Mixpanel dựa vào việc bản trùng cùng user và cùng thời điểm; bài không nêu chuyện gì xảy ra khi client đổi một trong hai lúc gửi lại.
- Liên hệ: [[consensus-va-consistency]], [[event-driven-va-message-queue]], [[giao-dich-phan-tan]], [[ledger-va-doi-soat-tien]], [[webhook-va-event-delivery]], [[stream-processing]].
- Liên hệ: [[job-queue-va-workflow]] (job chạy lại và key phải lưu trước khi gọi).
