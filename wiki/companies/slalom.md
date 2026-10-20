---
type: "company"
name: "Slalom Build"
years: "2016–2019"
sources: 4
---
# Slalom Build

## Mạch tiến hoá
Slalom Build là công ty tư vấn; nguồn đầu tiên trong wiki là bài đề xuất kèm proof of concept năm 2016: "Lego monolith" gom nhiều bounded context vào một repo và một đơn vị deploy, ép ranh giới bằng phụ thuộc module Gradle, cho service nói chuyện qua REST hoặc queue. Theo tác giả, cách này cho phần lớn lợi ích của microservices mà không đòi trước các điều kiện như provisioning nhanh, monitoring cho tracing, CD và autoscale, và tách một service ra sau là việc dễ [[slalom-2016-lego-monolith]]. Năm 2018 họ mô tả kiến trúc nhiều tài khoản AWS đã làm cho Discover: tài khoản lõi tách đăng nhập và log, tài khoản team đồng nhất tạo bằng pipeline [[slalom-2018-aws-multi-account]]. Năm 2017 họ đặt ba mức quản lý secret và mô tả hai kiến trúc đã dựng cho khách, khác nhau ở chỗ instance được dựng lại hay vá tại chỗ [[slalom-2017-kien-truc-quan-ly-secret]]; năm 2019, một bài quan điểm phân loại lý do test API/UI không vào được pipeline và cách sửa từng loại [[slalom-2019-test-automation-tren-pipeline]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2016 | 1. Khởi đầu | (Bài đề xuất, POC) Lego monolith: bounded context trong một repo và một deploy, module Gradle, REST/queue giữa service, datasource riêng. | [[slalom-2016-lego-monolith]] |
| 2017 | 2. Tăng trưởng | Ba mức quản lý secret; hai kiến trúc cho khách: git-crypt + Jenkins + Chef Vault, và thêm HashiCorp Vault với token làm mới bằng cron. | [[slalom-2017-kien-truc-quan-ly-secret]] |
| 2018 | 2. Tăng trưởng | Kiến trúc nhiều tài khoản AWS cho khách hàng Discover: identity/logging/core, assume role, pipeline tạo tài khoản. | [[slalom-2018-aws-multi-account]] |
| 2019 | 2. Tăng trưởng | Bài quan điểm: vì sao test API/UI không vào pipeline (giá trị, kiến trúc, khả thi); module test trước merge, site test sau deploy; bốn ca khách. | [[slalom-2019-test-automation-tren-pipeline]] |

## Concept liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[ci-va-build-quy-mo-lon]]
- [[kiem-thu-do-tin-cay]]
- [[monolith-va-microservices]]
