---
type: "source"
company: "Trendyol"
year: 2020
year_note: "Ngày đăng 3/6/2020 hiện trên trang (bản Wayback của Medium). Sheet không ghi năm."
stage: "2. Tăng trưởng"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://medium.com/trendyol-tech/acceptance-tests-on-ci-pipeline-e6272c418152"
tags: "Component test, Acceptance test, Test pyramid, Docker Compose, WireMock, Couchbase, GitLab CI, Lead time"
concepts: ["kiem-thu-do-tin-cay", "ci-va-build-quy-mo-lon"]
fulltext: false
read_via: webfetch
---
# Acceptance Tests On CI Pipeline

**[[trendyol]] · 2020 · 2. Tăng trưởng · Độ khó: Dễ** — [bài gốc](https://medium.com/trendyol-tech/acceptance-tests-on-ci-pipeline-e6272c418152)

> Bài ngắn của một team scrum ở Trendyol. Đọc qua bản Wayback bằng WebFetch (Medium chặn crawler, box không tải được Wayback); `raw/` chỉ là placeholder. Cặp với [[trendyol-2020-couchbase-testcontainers-go]].

## Bối cảnh
- Khi refactor một ứng dụng legacy, team thấy việc test trong sprint hay bị kéo dài bởi lỗi do môi trường dùng chung, làm tăng lead time (một trong bốn chỉ số của sách *Accelerate*).

## Thay đổi chính
- Chọn **component test**: kiểm hành vi cả service với mọi dependency là stub.
- Docker Compose dựng môi trường cô lập: image Couchbase tự làm tạo sẵn bucket và index, WireMock giả hai API ngoài.
- Stage Test mới trong pipeline GitLab dựng service, DB, mock, container test mỗi lần push; đỏ thì dừng pipeline. (Team Search của Trendyol thì deploy container theo nhánh lên Kubernetes.)

## Vì sao
- Theo tác giả, ít dependency ngoài thì ít kịch bản lỗi phải xử lý; khi không giảm được dependency thì contract test là bước bổ sung.

## Bài học cho SWE
- Môi trường dựng theo từng pipeline đổi chi phí máy lấy thời gian chờ môi trường dùng chung.
- Dữ liệu khởi tạo (bucket, index, mock) là một phần của test, nên đóng gói chứ không làm tay.

## Liên quan
- [[trendyol-2020-couchbase-testcontainers-go]] · [[trendyol-2021-pit-mutation-testing]] · [[miro-2023-contract-testing-tu-openapi]]
- [[kiem-thu-do-tin-cay]] · [[ci-va-build-quy-mo-lon]]
