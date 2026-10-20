---
type: "company"
name: "Bumble"
years: "2019–2021"
sources: 3
---
# Bumble

## Mạch tiến hoá
Bumble là tập đoàn hẹn hò sở hữu Badoo; bài 5/2019 trên blog bumble-tech kể cách backend PHP nguyên khối của Badoo được test khi tính năng lên server trước mọi client hàng tháng: SoftMocks cho code cũ đi kèm quy tắc giới hạn chỗ dùng, bảng tạm trên tmpfs để test DB song song, API test chạy cả trên pre-production với test user cô lập bằng cờ cố định, và cloud chạy test chia chunk theo thời gian đo được đưa cả bộ từ khoảng 12 giờ xuống dưới 22 phút [[bumble-2019-test-cho-hang-tram-phien-ban-client]]. Từ 2018, lỗi client của web và app được gom về Gelato, hệ tự host thay HockeyApp sau khi Microsoft đổi luật, với bản tổng hợp lỗi theo phiên bản là một bước của phát hành [[bumble-2020-error-tracking-client]]. Năm 2021, đội Data Science đưa một model kiểm duyệt tin nhắn đa ngôn ngữ lên hạ tầng serving sẵn có, với cổng phát hành là validation offline vì tin độc hại quá hiếm để đo trên traffic thật [[bumble-2021-kiem-duyet-tin-nhan-phan-1]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2018 | 3. Quy mô lớn | Gelato: hệ thu lỗi client tự host thay HockeyApp và hệ JS trên MySQL; LSD queue, Elasticsearch, ReTrace/Symbolic, so lỗi giữa hai phiên bản (bài 12/2020). | [[bumble-2020-error-tracking-client]] |
| 2019 | 3. Quy mô lớn | Badoo: SoftMocks, DBMocks, mutation testing, pool test user + QA API, test trên pre-production; 120.000 test từ khoảng 12 giờ xuống dưới 22 phút, chọn test theo coverage. | [[bumble-2019-test-cho-hang-tram-phien-ban-client]] |
| 2021 | 3. Quy mô lớn | Rude Message Detector: XLM-R đa ngôn ngữ trên hạ tầng serving TensorFlow, tokenizer thành layer trong graph, GPU hai zone + dynamic batching, cổng validation offline (bài 11/2021). | [[bumble-2021-kiem-duyet-tin-nhan-phan-1]] |

## Concept liên quan
- [[chon-database-theo-workload]]
- [[ci-va-build-quy-mo-lon]]
- [[kiem-thu-do-tin-cay]]
- [[kien-truc-frontend]]
- [[nen-tang-ml]]
- [[observability-va-monitoring]]
