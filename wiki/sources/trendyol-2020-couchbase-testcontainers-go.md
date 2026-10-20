---
type: "source"
company: "Trendyol"
year: 2020
year_note: "Ngày đăng 21/12/2020 hiện trên trang (bản Wayback của Medium). Sheet không ghi năm."
stage: "2. Tăng trưởng"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://medium.com/trendyol-tech/couchbase-integration-testing-for-golang-via-testcontainers-25b906bc2c0d"
tags: "Integration test, Testcontainers, Couchbase, Go, TDD, sync.Once, Docker image cấu hình bằng biến môi trường, GitLab pipeline"
concepts: ["kiem-thu-do-tin-cay", "ci-va-build-quy-mo-lon"]
fulltext: false
read_via: webfetch
---
# Couchbase Integration Testing for Golang via Testcontainers

**[[trendyol]] · 2020 · 2. Tăng trưởng · Độ khó: Dễ** — [bài gốc](https://medium.com/trendyol-tech/couchbase-integration-testing-for-golang-via-testcontainers-25b906bc2c0d)

> Bài hướng dẫn ngắn của một kỹ sư Trendyol. Medium chặn crawler và box không tải được Wayback, nên toàn văn được đọc qua bản Wayback bằng WebFetch; `raw/` chỉ là placeholder. Cặp với [[trendyol-2020-acceptance-test-tren-ci]] (cùng năm, cùng Couchbase).

## Bối cảnh
- Trendyol viết một phần microservice bằng Go theo TDD; unit test không đủ khi code phụ thuộc database hay queue.
- Testcontainers cho Go lúc đó chưa có module Couchbase, và image chính thức phải khởi tạo qua UI/CLI.

## Thay đổi chính
- Tác giả làm một image Couchbase mã nguồn mở tự khởi tạo bằng biến môi trường (`trendyoltech/couchbase-testcontainer`).
- Test dựng container, chờ dòng log báo sẵn sàng (timeout khoảng 45 giây), huỷ container sau test. Runner thiếu RAM/CPU thì test đỏ vì timeout chứ không vì code.
- Code kết nối dùng `sync.Once` để chỉ tạo cluster một lần; bộ test chạy trên pipeline GitLab làm bước chặn trước deploy.

## Vì sao
- Theo tác giả, test với dependency thật gần production hơn mock.

## Bài học cho SWE
- Một image tự cấu hình bằng biến môi trường biến dependency khó dựng thành thứ mọi team dùng lại được.
- Chờ tín hiệu sẵn sàng thật, kèm timeout; thiếu tài nguyên runner cũng hiện ra thành test đỏ.

## Liên quan
- [[trendyol-2020-acceptance-test-tren-ci]] · [[trendyol-2021-pit-mutation-testing]]
- [[kiem-thu-do-tin-cay]] · [[ci-va-build-quy-mo-lon]]
