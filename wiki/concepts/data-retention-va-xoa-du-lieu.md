---
type: concept
name: Data retention và xoá dữ liệu
sources: [meta-2017-logdevice, discord-2017-billions-messages, segment-2018-centrifuge, meta-2019-off-facebook-activity, shopify-2021-tokenization-xoa-pii, meta-2023-automating-data-removal, allegro-2023-3tb-xuong-100gb, allegro-2024-couchbase-ttl-replication-lag, netflix-2024-timeseries-abstraction, uber-2024-pinot-xoa-upsert, planetscale-2026-drop-table-thay-delete, inngest-2026-su-co-thang-9, harness-2020-audit-log-la-mai-mai, linkedin-2019-ambry-compaction, yelp-2026-partition-access-s3]
---
# Data retention và xoá dữ liệu

## Bài toán
Xoá trông như phép ngược của ghi, nhưng phần lớn database coi xoá là **một lần ghi nữa**: thêm tombstone, thêm dead tuple, thêm bản ghi phải replicate. Có ba câu hỏi khác nhau:
1. **Hết hạn:** bỏ dữ liệu cũ theo tuổi sao cho rẻ.
2. **Xoá theo yêu cầu:** một người đòi xoá, dữ liệu của họ đã chép đi nhiều nơi.
3. **Dọn thứ không dùng:** làm sao biết chắc không ai cần, và cứu lại được khi nhầm.

## Diễn tiến theo thời gian
- **2017 · Facebook:** LogDevice chia RocksDB thành partition theo thời gian ghi, xoá partition cũ để lấy chỗ thay cho compaction. [[meta-2017-logdevice]]
- **2017 · Discord:** một kênh xoá hàng triệu tin còn lại hàng triệu tombstone; mở kênh làm GC dừng 10 giây. [[discord-2017-billions-messages]]
- **2018 · Segment:** queue trong MySQL xoay cả database khoảng 30 phút một lần rồi `drop table`. [[segment-2018-centrifuge]]
- **2019 · Facebook:** warehouse không sửa được từng dòng, nên thay UID bằng một ID tách được và xoá mapping khi user yêu cầu. [[meta-2019-off-facebook-activity]]
- **2019 · LinkedIn:** object hết TTL hay đã xoá vẫn nằm trên đĩa của Ambry; quét hết mọi segment thì bảo đảm xoá sạch trong thời hạn, chọn theo thống kê thì rẻ hơn nhưng không hứa. [[linkedin-2019-ambry-compaction]]
- **2020 · Split:** audit log phải giữ nhiều năm; gợi ý chỉ để một hai tháng gần nhất ở kho nhanh. [[harness-2020-audit-log-la-mai-mai]]
- **2021 · Shopify:** đổi PII thành token trước khi vào warehouse; xoá mapping trong vault mất chưa tới một giây. [[shopify-2021-tokenization-xoa-pii]]
- **2023 · Meta:** tự tìm loại dữ liệu không dùng, chặn đọc ghi một thời gian rồi mới xoá. [[meta-2023-automating-data-removal]]
- **2023 · Allegro:** đưa 3 TB dữ liệu lịch sử ra archive, thử khôi phục trước khi xoá; shrink xong thì index phân mảnh trên 90%. [[allegro-2023-3tb-xuong-100gb]]
- **2024 · Allegro:** Couchbase dọn document hết hạn dồn một lần mỗi giờ và replicate từng lần xoá, làm thay đổi thật bị trễ. [[allegro-2024-couchbase-ttl-replication-lag]]
- **2024 · Netflix:** mỗi khoảng thời gian một bảng Cassandra, hết hạn thì drop bảng, không dùng TTL theo dòng. [[netflix-2024-timeseries-abstraction]]
- **2024 · Uber:** key đã xoá trong Pinot vẫn chiếm RAM; phải bỏ khỏi map sau một TTL, rồi compaction khỏi đĩa. [[uber-2024-pinot-xoa-upsert]]
- **2026 · PlanetScale (nhà cung cấp):** trên Postgres, thiết kế partition để xoá bằng `DROP`; buộc phải `DELETE` thì chia lô. [[planetscale-2026-drop-table-thay-delete]]
- **2026 · Inngest:** một lệnh xoá account có `ON DELETE CASCADE` lan qua phần lớn schema trong một transaction và giữ lock tới khi commit. [[inngest-2026-su-co-thang-9]]
- **2026 · Yelp:** dữ liệu quá hạn chưa dám xoá thì chặn bằng IAM; muốn đọc phải xin và thấy trước chi phí. [[yelp-2026-partition-access-s3]]

## Các lựa chọn và đánh đổi
| Cách | Được | Mất | Nguồn |
|---|---|---|---|
| Drop cả bảng hay partition | Rẻ, không để lại tombstone | Chỉ xoá theo trục đã chia; dữ liệu sống quá hạn một chút | [[netflix-2024-timeseries-abstraction]], [[planetscale-2026-drop-table-thay-delete]] |
| TTL theo dòng | Ít phải viết code | Tombstone, dọn dồn lô, có thể tràn sang replication | [[allegro-2024-couchbase-ttl-replication-lag]], [[discord-2017-billions-messages]] |
| Xoá mapping, giữ token | Nhanh, một chỗ duy nhất | Phải token hoá từ đầu; dữ liệu cũ phải dựng lại | [[shopify-2021-tokenization-xoa-pii]], [[meta-2019-off-facebook-activity]] |
| Chặn đọc ghi rồi mới xoá | Nhầm thì lấy lại được | Dữ liệu còn chiếm chỗ thêm một thời gian | [[meta-2023-automating-data-removal]] |

## Quy tắc rút ra
1. **Chọn trục xoá lúc thiết kế schema.** Partition theo thời hạn thì xoá gần như miễn phí; thêm sau rất đắt. [[planetscale-2026-drop-table-thay-delete]] [[segment-2018-centrifuge]]
2. **Hỏi hệ thống dọn thật vào lúc nào.** Hết hạn không có nghĩa là đã xoá, và việc dọn dồn lô là tải ghi ẩn. [[allegro-2024-couchbase-ttl-replication-lag]]
3. **Bỏ tombstone sau cùng.** Bỏ trước khi mọi bản cũ mất thì dữ liệu đã xoá sống lại. [[uber-2024-pinot-xoa-upsert]]
4. **PII chỉ nên có một chỗ để xoá.** Đổi thành token trước lần chép đầu tiên. [[shopify-2021-tokenization-xoa-pii]]
5. **Xoá tự động phải có khoảng khôi phục.** [[meta-2023-automating-data-removal]] [[allegro-2023-3tb-xuong-100gb]]
6. **Xoá lớn không nằm trong request path,** và phải chia lô. [[inngest-2026-su-co-thang-9]]

## Câu hỏi mở
- Chưa có nguồn nào nói cách xoá một người khỏi **backup**.
- Chưa có nguồn nêu cách chứng minh với bên kiểm toán rằng dữ liệu đã xoá ở mọi bản sao.
- Vault token là điểm phụ thuộc mới; Shopify không nêu cách nó chịu lỗi.
- Liên hệ: [[chi-phi-ha-tang]], [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]], [[mo-hinh-hoa-du-lieu]], [[time-series-storage]].
- Liên hệ: [[audit-log-va-compliance]] (log phải giữ nhiều năm).
