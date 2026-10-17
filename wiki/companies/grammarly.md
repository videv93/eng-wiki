---
type: "company"
name: "Grammarly"
years: "2021–2021"
sources: 1
---
# Grammarly

## Mạch tiến hoá
Hạ tầng AWS ban đầu một region, mỗi team một tài khoản và một VPC, nối bằng peering. Năm 2021, để đưa model và API gần user và đạt chuẩn tuân thủ, họ chuyển sang mỗi tài khoản một môi trường của một project, Transit Gateway với route tổng hợp theo region, tài khoản tạo tự động trong khoảng hai giờ [[grammarly-2021-aws-nhieu-region]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2021 | 3. Quy mô lớn | Từ tài khoản theo team, một region sang tài khoản theo môi trường/project, Transit Gateway, sẵn sàng cho ít nhất 5 region. | [[grammarly-2021-aws-nhieu-region]] |

## Concept liên quan
- [[do-tin-cay-va-multi-region]]
- [[nen-tang-noi-bo-cho-service]]
