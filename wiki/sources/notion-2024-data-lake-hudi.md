---
type: "source"
company: "Notion"
year: 2024
year_note: "Ngày 1/7/2024 theo metadata của trang."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.notion.com/blog/building-and-scaling-notions-data-lake"
tags: "Debezium, Kafka, Apache Hudi, Spark, Snowflake, S3"
concepts: ["cdc-va-lakehouse", "pipeline-du-lieu-va-analytics", "chi-phi-ha-tang"]
fulltext: true
---
# Data lake cho dữ liệu 90% là sửa (Notion, 2024)

**[[notion]] · 2024 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.notion.com/blog/building-and-scaling-notions-data-lake)

> Số liệu là theo Notion, 2024.

## Bối cảnh
Mọi thứ trong Notion là một block, một dòng trong Postgres. Từ hơn 20 tỉ dòng đầu 2021 lên hơn 200 tỉ, chia thành 480 shard.

Năm 2021, Fivetran chép từng shard sang Snowflake mỗi giờ. Cách đó gãy ở ba chỗ:

- **Vận hành.** 480 connector phải trông, và phải sync lại mỗi lần chia shard hay nâng cấp Postgres.
- **Kiểu ghi.** 90% là sửa block đã có. Snowflake tối ưu cho thêm mới, nên ngày càng chậm và đắt.
- **Tính toán.** Quyền của một block phải lần ngược cây tới gốc. Làm bằng SQL trên hàng trăm tỉ block thì timeout.

## Thay đổi chính
Từ 2022:

1. **Debezium**, mỗi host Postgres một connector, đọc thay đổi.
2. **Kafka** nhận về, mỗi bảng **một** topic cho cả 480 shard.
3. **Hudi** ghi vào S3, giữ dữ liệu thô như trong Postgres.
4. **Spark** tính cây quyền và các view, ghi lại S3.
5. Chỉ dữ liệu đã sạch mới sang Snowflake, Elasticsearch, vector database.

**Bảng mới** được nạp bằng snapshot của RDS lấy lúc `t`, rồi đọc Kafka từ `t` để bù phần đổi trong lúc chụp. Mất dưới 24 giờ.

## Ép số file phải viết lại
Hudi copy-on-write viết lại cả file có dòng bị sửa, nên mục tiêu là để các sửa đổi rơi vào ít file:

- Chia S3 theo đúng 480 shard của Postgres.
- Sắp theo lần sửa cuối, vì block mới hay bị sửa lại; file toàn block cũ được bỏ qua.
- Index bằng bloom filter.

## Vì sao chọn vậy
- **Thay đổi, không phải snapshot:** dump cả bảng mất hơn 10 giờ và đắt gấp đôi.
- **Hudi, không phải Iceberg hay Delta Lake:** năm 2022 hai cái kia chưa hợp với dữ liệu sửa nhiều, hoặc chưa có bản open source hiểu message của Debezium.

## Kết quả
Từ hơn một ngày xuống vài phút với bảng nhỏ, tới hai giờ với bảng block. Tiết kiệm hơn một triệu USD trong 2022.

## Cái giá
Lake này không phục vụ được việc cần latency cỡ giây. Snowflake và Fivetran vẫn ở lại cho dữ liệu ít sửa và nguồn bên ngoài.

## Bài học cho SWE
- Khi chọn nơi chứa thì đo tỉ lệ sửa so với thêm mới trước (vì nhiều warehouse chỉ giỏi thêm mới).
- Khi dùng copy-on-write thì sắp dữ liệu để các sửa đổi nằm gần nhau (vì chi phí theo số file bị chạm).

## Liên quan
- [[cdc-va-lakehouse]] · [[pipeline-du-lieu-va-analytics]] · [[chi-phi-ha-tang]]
- [[notion-2021-shard-postgres]] · [[notion-2021-data-model-block]] · [[notion-2026-spark-kubernetes-chi-phi]]
