---
type: "source"
company: "Trip.com"
year: 2024
year_note: "Ngày đăng 2024-06-12 (`datePublished`); migration xong năm 2022."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://clickhouse.com/blog/how-trip.com-migrated-from-elasticsearch-and-built-a-50pb-logging-solution-with-clickhouse"
tags: "ClickHouse, Elasticsearch, Kibana, ZooKeeper, Kubernetes, ANTLR"
concepts: ["olap-va-query-engine", "observability-va-monitoring"]
fulltext: true
---
# Log từ Elasticsearch sang ClickHouse, 4 PB tới hơn 40 PB (Trip.com, 2024)

**[[trip]] · 2024 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://clickhouse.com/blog/how-trip.com-migrated-from-elasticsearch-and-built-a-50pb-logging-solution-with-clickhouse)

> Trip.com viết, đăng trên blog của ClickHouse (nhà cung cấp). Số liệu là theo Trip.com.

## Bối cảnh
Từ 2012, Trip.com gom log cả công ty về Elasticsearch. Tới 4 PB thì hệ đuối:

- mỗi ngày dời 200 TB từ node nóng sang node lạnh, kéo cả cluster chậm theo;
- shard chia không đều, có node quá tải; query lớn gây OOM;
- nén kém nên phải giữ log ngắn hơn mong muốn.

## Chuyển mà người dùng không phải đổi gì
Họ giữ Kafka ở đầu vào và Kibana ở đầu ra, chỉ thay phần giữa.

- **Kibana được sửa** để đọc ClickHouse, và script chuyển 95% dashboard.
- **Bảng log** chia theo ngày, sắp theo mức log rồi thời gian, có bloom filter trên 128 ký tự đầu của message.

Sau khi xong năm 2022, chỗ chứa giảm hơn một nửa. Query nhanh hơn 4–30 lần, P90 dưới 300 ms, P99 dưới 1,5 giây.

## Một cluster rồi cũng quá to
Gần 30 PB, metadata trong ZooKeeper thành bottleneck và lệnh đổi schema bị timeout. Họ tách thành **nhiều cluster** trên Kubernetes; dựng một cluster từ hai ngày còn năm phút.

Nhưng một bảng khi đó bị ghim vào một cluster. Đầy đĩa thì phải ghi cả hai nơi rồi chờ dữ liệu cũ hết hạn. Cách gỡ là **chia bảng theo thời gian trên nhiều cluster**: hôm nay ghi cluster 1, mai ghi cluster 2. Một proxy đứng trước lo phần còn lại:

1. Proxy phân tích câu SQL thành cây cú pháp.
2. Nó xem khoảng thời gian và cột được hỏi.
3. Nó chỉ gửi tới các cluster có dữ liệu đó, sửa câu SQL nếu cần.
4. Nó chặn theo QPS, lượng quét và thời gian chạy, rồi ghi lại từng query.

Cách này cũng cho đổi `ORDER BY`, thứ ClickHouse không cho sửa trên bảng có sẵn: bảng mới dùng key mới, bảng cũ tự hết hạn.

## Cái giá
Thêm một layer định tuyến phải nuôi. Người dùng chọn index sai thì vẫn phải nạp lại dữ liệu. Họ đang thử bản thương mại tách storage; ở bài thử 3 TB, bản cộng đồng bắt đầu lỗi khi concurrency tăng, nhưng hai bên khác phần cứng.

## Bài học cho SWE
- Khi thay kho dữ liệu thì giữ nguyên công cụ người dùng đang mở (vì họ là phần khó chuyển nhất).
- Khi dữ liệu có hạn dùng thì đổi schema trên bảng mới và để bảng cũ hết hạn (vì không phải chép lại gì).

## Liên quan
- [[olap-va-query-engine]]
- [[observability-va-monitoring]]
- [[clickhouse-2025-observability-100pb]] · [[cloudflare-2018-http-analytics-clickhouse]]
