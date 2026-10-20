---
type: "company"
name: "Trendyol"
years: "2020–2021"
sources: 3
---
# Trendyol

## Mạch tiến hoá
Trendyol là sàn thương mại điện tử Thổ Nhĩ Kỳ; bài 1/2021 trên blog trendyol-tech kể team Search đưa mutation testing (PIT) vào pipeline GitLab: chỉ đột biến class đã đổi trong nhánh để vừa vòng CI, kết quả đẩy vào SonarQube để quality gate sẵn có chặn merge, bản đầy đủ chỉ chạy theo yêu cầu [[trendyol-2021-pit-mutation-testing]]. Trước đó, năm 2020, các team đã đưa test có dependency thật vào pipeline: component test dựng cả môi trường bằng Docker Compose cho mỗi lần push thay cho môi trường test dùng chung [[trendyol-2020-acceptance-test-tren-ci]], và integration test Go bằng Testcontainers với một image Couchbase tự làm [[trendyol-2020-couchbase-testcontainers-go]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020 | 2. Tăng trưởng | Component test trên GitLab CI: Docker Compose dựng service, Couchbase tự khởi tạo và WireMock mỗi lần push. | [[trendyol-2020-acceptance-test-tren-ci]] |
| 2020 | 2. Tăng trưởng | Integration test Go bằng Testcontainers với image Couchbase cấu hình qua biến môi trường (mã nguồn mở). | [[trendyol-2020-couchbase-testcontainers-go]] |
| 2021 | 2. Tăng trưởng | PIT mutation testing trên code đã đổi của mỗi nhánh, gate qua SonarQube; 15 giây đến 2 phút 44 giây mỗi lần. | [[trendyol-2021-pit-mutation-testing]] |

## Concept liên quan
- [[ci-va-build-quy-mo-lon]]
- [[kiem-thu-do-tin-cay]]
