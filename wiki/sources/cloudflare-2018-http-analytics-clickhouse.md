---
type: "source"
company: "Cloudflare"
year: 2018
year_note: "Ngày đăng 2018-03-06 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://blog.cloudflare.com/http-analytics-for-6m-requests-per-second-using-clickhouse/"
tags: "ClickHouse, Kafka, Citus, Materialized view, Index granularity"
concepts: ["olap-va-query-engine", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Thay Postgres và Citus bằng ClickHouse cho 6 triệu request mỗi giây (Cloudflare, 2018)

**[[cloudflare]] · 2018 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://blog.cloudflare.com/http-analytics-for-6m-requests-per-second-using-clickhouse/)

> Số liệu là theo Cloudflare, 2018.

## Bối cảnh
Cloudflare cho khách xem thống kê traffic HTTP của từng domain. Pipeline năm 2014 đọc log từ Kafka, cộng dồn theo phút trong một Postgres, rồi cron gộp tiếp theo giờ, ngày, tháng và chép sang Citus.

Nó được thiết kế cho dưới 1 triệu request mỗi giây; tới 2018 là **6 triệu**. Postgres và node chính của Citus đều là single point of failure. API chỉ chịu được khoảng 15 query mỗi giây, nên khách lớn bị chặn bớt.

Họ thử Flink trước, nhưng nó không theo kịp lượng dữ liệu trên mỗi partition.

## Thay đổi chính
1. 106 consumer Go đọc Kafka và chỉ tách trường, không cộng dồn nữa.
2. Cluster ClickHouse 36 node, mỗi dòng ba bản, nhận log thô.
3. Materialized view trong ClickHouse tự cộng dồn khi có log mới.
4. API viết lại bằng Go đọc các bảng đã cộng.

Dữ liệu một năm, hơn 60 tỉ dòng, được chép từ Citus sang trong vài ngày, có kiểm khớp, rồi hệ cũ mới tắt.

## Chọn schema: lần đầu không được
- **Lần một:** tám view, mỗi view một cách chia (quốc gia, mã lỗi, trình duyệt…). Ghép lại cần câu SQL hơn 300 dòng; query riêng từng view thì chỉ nhanh hơn Citus một chút.
- **Lần hai:** gộp các cách chia vào cột dạng map trong một bảng, giống cấu trúc Citus cũ. ClickHouse lúc đó thiếu hàm cộng map, nên họ viết `sumMap` và góp lại. Số khách truy cập duy nhất phải nằm ở view riêng.

## Chỉnh index theo cách đọc
ClickHouse chỉ đánh dấu index mỗi 8.192 dòng. Bảng đã cộng dồn mỗi lần chỉ trả vài dòng, nên họ hạ xuống **32**: latency giảm một nửa, throughput gấp khoảng ba. Bảng log thô quét hàng triệu dòng thì ngược lại, họ nâng lên 16.384.

## Kết quả
API phục vụ khoảng 40 query mỗi giây, load test tới khoảng 150. Họ bỏ được 12 node Citus và hàng chục nghìn dòng code.

## Cái giá
- Log thô cho một năm cần khoảng 18,5 PiB, ước tính 1,9 triệu USD, nên vẫn chỉ giữ số đã cộng.
- ClickHouse chạy chưa tốt khi các node khác cấu hình, và không tự hãm tốc độ khi phục hồi node. Đổi phần cứng phải làm dần đủ 36 node.

## Bài học cho SWE
- Khi bảng chỉ trả vài dòng mỗi lần thì hạ index granularity (vì mặc định được chọn cho quét lớn).
- Khi database có materialized view thì để nó cộng dồn lúc ghi (vì bớt được cron, bớt code và bớt chỗ hỏng).

## Liên quan
- [[olap-va-query-engine]]
- [[pipeline-du-lieu-va-analytics]]
- [[trip-2024-logging-50pb-clickhouse]] · [[linkedin-2014-pinot]]
