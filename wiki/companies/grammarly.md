---
type: "company"
name: "Grammarly"
years: "2021–2023"
sources: 4
---
# Grammarly

## Mạch tiến hoá
Hạ tầng AWS ban đầu một region, mỗi team một tài khoản và một VPC, nối bằng peering. Năm 2021, để đưa model và API gần user và đạt chuẩn tuân thủ, họ chuyển sang mỗi tài khoản một môi trường của một project, Transit Gateway với route tổng hợp theo region, tài khoản tạo tự động trong khoảng hai giờ [[grammarly-2021-aws-nhieu-region]]. Năm 2023 Grammarly mô tả tổng quan hệ billing/payment cho hơn 30 triệu người dùng mỗi ngày, chủ yếu là danh sách pattern chịu lỗi [[grammarly-2023-billing-platform]]. Cùng năm 2021, chỗ cuối cùng còn ở on-premise là build iOS/macOS cũng chuyển lên EC2 Mac [[grammarly-2021-macos-build-len-aws]]. Ở phía client (2022), gợi ý được biểu diễn cùng định dạng Delta với chỉnh sửa, nên giao thức không phải đổi khi gợi ý lớn dần [[grammarly-2022-editor-suggestions]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2021 | 3. Quy mô lớn | Từ tài khoản theo team, một region sang tài khoản theo môi trường/project, Transit Gateway, sẵn sàng cho ít nhất 5 region. | [[grammarly-2021-aws-nhieu-region]] |
| 2021 | 2. Tăng trưởng | Build iOS/macOS từ dàn máy Apple ở văn phòng lên EC2 Mac: Ansible + Packer cho AMI, runner GitLab tự đăng ký; khởi động 5–7 phút, không Auto Scaling. | [[grammarly-2021-macos-build-len-aws]] |
| 2022 | 3. Quy mô lớn | Editor: gợi ý là Delta OT, rebase ở client; áp nhiều gợi ý bằng compose một Delta. | [[grammarly-2022-editor-suggestions]] |
| 2023 | 3. Quy mô lớn | Tổng quan hệ billing/payment: nhiều PSP, outbox, idempotency, circuit breaker, alert theo chỉ số kinh doanh. | [[grammarly-2023-billing-platform]] |

## Concept liên quan
- [[batching-va-round-trip]]
- [[ci-va-build-quy-mo-lon]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[giao-dich-phan-tan]]
- [[kien-truc-frontend]]
- [[nen-tang-noi-bo-cho-service]]
- [[tu-dong-hoa-van-hanh]]
