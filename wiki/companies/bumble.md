---
type: "company"
name: "Bumble"
years: "2019–2019"
sources: 1
---
# Bumble

## Mạch tiến hoá
Bumble là tập đoàn hẹn hò sở hữu Badoo; nguồn duy nhất trong wiki (5/2019, blog bumble-tech) kể cách backend PHP nguyên khối của Badoo được test khi tính năng lên server trước mọi client hàng tháng: SoftMocks cho code cũ đi kèm quy tắc giới hạn chỗ dùng, bảng tạm trên tmpfs để test DB song song, API test chạy cả trên pre-production với test user cô lập bằng cờ cố định, và cloud chạy test chia chunk theo thời gian đo được đưa cả bộ từ khoảng 12 giờ xuống dưới 22 phút [[bumble-2019-test-cho-hang-tram-phien-ban-client]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 3. Quy mô lớn | Badoo: SoftMocks, DBMocks, mutation testing, pool test user + QA API, test trên pre-production; 120.000 test từ khoảng 12 giờ xuống dưới 22 phút, chọn test theo coverage. | [[bumble-2019-test-cho-hang-tram-phien-ban-client]] |

## Concept liên quan
- [[ci-va-build-quy-mo-lon]]
- [[kiem-thu-do-tin-cay]]
