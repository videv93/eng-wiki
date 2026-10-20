---
type: "company"
name: "Algolia"
years: "2015–2024"
sources: 2
---
# Algolia

## Mạch tiến hoá
Search-as-a-service đặt mục tiêu 99,9999%. Năm 2015 họ coi DNS là điểm hỏng: API client tự viết dùng hai tên miền ở hai nhà cung cấp DNS và hai TLD, chỉ dùng đường phụ khi đường chính lỗi [[algolia-2015-dns-fallback]]. Năm 2024, một bài recap hội thảo trên blog của họ coi CI/CD là nền tảng: tách lỗi code khỏi lỗi hạ tầng CI, đo chi phí mỗi PR, và cảnh giác với thói chạy lại tới khi xanh [[algolia-2024-cicday-nen-tang-ci-cd]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2015 | 2. Tăng trưởng | DNS fallback trong API client: algolia.net (NSONE) chính, algolianet.com (Route53) dự phòng. | [[algolia-2015-dns-fallback]] |
| 2024 | 3. Quy mô lớn | Recap CI/CDay (nguồn thứ cấp): Failure vs Error, CI fatigue, đo $/PR, CI là platform cần team riêng. | [[algolia-2024-cicday-nen-tang-ci-cd]] |

## Concept liên quan
- [[ci-va-build-quy-mo-lon]]
- [[do-tin-cay-va-multi-region]]
