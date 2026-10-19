---
type: "company"
name: "Buildkite"
years: "2023–2023"
sources: 1
---
# Buildkite

## Mạch tiến hoá
Nguồn duy nhất của Buildkite (dịch vụ CI) trong wiki là bài 2023 về khoá chính: từ hai định danh (số nguyên tăng dần làm khoá chính, UUID cho bên ngoài) sang UUID có thời gian. Bản thử "v4 có timestamp" năm 2022 làm WAL của primary giảm 50%, còn đặt nhãn v7 thì làm hỏng hệ thống của vài khách vốn kiểm version; năm 2023 họ dùng UUIDv7 làm khoá chính cho mọi bảng mới vì sắp shard DB theo organization [[buildkite-2023-uuidv7]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2022 | 2. Tăng trưởng | UUID "v4 có timestamp" thay UUID ngẫu nhiên; WAL primary −50%; nhãn v7 làm hỏng hệ thống của khách (bài 2023). | [[buildkite-2023-uuidv7]] |
| 2023 | 2. Tăng trưởng | UUIDv7 làm khoá chính cho mọi bảng mới, chuẩn bị shard DB Pipelines theo organization. | [[buildkite-2023-uuidv7]] |

## Concept liên quan
- [[sharding-va-tach-database]]
- [[sinh-id-phan-tan]]
