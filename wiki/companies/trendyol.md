---
type: "company"
name: "Trendyol"
years: "2020–2021"
sources: 2
---
# Trendyol

## Mạch tiến hoá
Trendyol là sàn thương mại điện tử Thổ Nhĩ Kỳ; bài 1/2021 trên blog trendyol-tech kể team Search đưa mutation testing (PIT) vào pipeline GitLab: chỉ đột biến class đã đổi trong nhánh để vừa vòng CI, kết quả đẩy vào SonarQube để quality gate sẵn có chặn merge, bản đầy đủ chỉ chạy theo yêu cầu [[trendyol-2021-pit-mutation-testing]]. Trước đó (6/2020), một scrum team khác đưa component test vào pipeline: service chạy với Couchbase dựng sẵn và API ngoài giả bằng WireMock trong Docker Compose, để lỗi do môi trường chung không còn kéo dài Lead Time [[trendyol-2020-acceptance-test-tren-ci]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020 | 2. Tăng trưởng | Component test trong GitLab CI: Docker Compose dựng service + Couchbase + WireMock giả API ngoài, test hỏng thì dừng pipeline; mục tiêu giảm Lead Time. | [[trendyol-2020-acceptance-test-tren-ci]] |
| 2021 | 2. Tăng trưởng | PIT mutation testing trên code đã đổi của mỗi nhánh, gate qua SonarQube; 15 giây đến 2 phút 44 giây mỗi lần. | [[trendyol-2021-pit-mutation-testing]] |

## Concept liên quan
- [[ci-va-build-quy-mo-lon]]
- [[kiem-thu-do-tin-cay]]
