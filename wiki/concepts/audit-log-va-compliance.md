---
type: concept
name: Audit log và compliance
sources: [slack-2016-syscall-audit, netflix-2018-phat-hien-lo-credential-aws, postman-2019-audit-aws-iam, stackoverflow-2021-su-co-bao-mat-2019, harness-2020-audit-log-la-mai-mai, monzo-2022-security-detection-sigma, epilot-2024-audit-log-clickhouse, cloudflare-2025-audit-log-tu-dong, slack-2025-anomaly-event-response, coinbase-2026-control-center-van-hanh-noi-bo, uber-2026-superuser-gateway, trivago-2026-graphql-gateway-noi-bo]
---
# Audit log và compliance

## Bài toán
Audit log trả lời một câu: **ai đã làm gì, lúc nào, từ đâu**. Log ứng dụng thường không trả lời được, vì bị sample và thiếu trường. Khó ở bốn chỗ: ghi cho đủ mà không trông vào trí nhớ từng team, không làm chậm request, không ghi luôn dữ liệu nhạy cảm, và để người có quyền cao không xoá được dấu vết của mình.

## Diễn tiến theo thời gian
- **2016 · Slack:** gửi mọi syscall của 5.500 máy về một nơi, gần như không lọc trên máy. [[slack-2016-syscall-audit]]
- **2018 · Netflix:** đọc CloudTrail để biết credential của một máy đang bị dùng ở máy khác. [[netflix-2018-phat-hien-lo-credential-aws]]
- **2019 · Postman:** việc kiểm quyền IAM chuyển từ làm tay sang chạy theo lịch. [[postman-2019-audit-aws-iam]]
- **2019 · Stack Overflow:** dựng lại đường đi của kẻ xâm nhập nhờ database ghi toàn bộ traffic. [[stackoverflow-2021-su-co-bao-mat-2019]]
- **2020 · Split:** thống nhất cấu trúc event, vì log đã ghi thì không đổi được nữa. [[harness-2020-audit-log-la-mai-mai]]
- **2019→2022 · Monzo:** rule phát hiện trên audit event đổi từ Go sang Sigma để analyst tự viết. [[monzo-2022-security-detection-sigma]]
- **2020→2026 · trivago:** audit ghi cả giá trị mong đợi, gateway so với kết quả trả về rồi mới coi là thành công; không hợp cập nhật chạy nền. [[trivago-2026-graphql-gateway-noi-bo]]
- **2024 · epilot:** middleware chung đẩy event sang SQS rồi ClickHouse. [[epilot-2024-audit-log-clickhouse]]
- **2025 · Cloudflare:** ghi tại API Gateway thay cho từng team, độ phủ từ 75% lên 95%. [[cloudflare-2025-audit-log-tu-dong]]
- **2025 · Slack:** event bất thường tự cắt session, và chính hành động đó cũng được ghi lại. [[slack-2025-anomaly-event-response]]
- **2026 · Coinbase:** audit là một bước trong chuỗi kiểm tra chung, handler không quên được. [[coinbase-2026-control-center-van-hanh-noi-bo]]
- **2026 · Uber:** lệnh superuser đi qua pull request, vì log cũ chỉ ghi tài khoản chung. [[uber-2026-superuser-gateway]]

## Các lựa chọn và đánh đổi
| Ghi ở đâu | Được | Cái giá | Nguồn |
|---|---|---|---|
| Kernel của từng máy | Biết process và user, kể cả ngoài ứng dụng | Hàng trăm GB mỗi ngày; người có quyền trên máy tắt được | [[slack-2016-syscall-audit]] |
| Middleware trong service | Thêm vào bằng một dòng | Service nào quên gắn thì không có log | [[epilot-2024-audit-log-clickhouse]] |
| API Gateway | Phủ gần hết, một format | Không thấy việc hệ thống tự làm; phải lọc trường nhạy cảm | [[cloudflare-2025-audit-log-tu-dong]] |
| Log của cloud provider | Có sẵn, chạy được trên dữ liệu cũ | Phải tự hiểu các trường hợp gây báo nhầm | [[netflix-2018-phat-hien-lo-credential-aws]] |
| Cổng duyệt lệnh | Có cả người yêu cầu và người duyệt | Thêm một bước cho on-call lúc gấp | [[uber-2026-superuser-gateway]] |

## Quy tắc rút ra
1. **Ghi ở nơi mọi thao tác đi qua,** đừng nhờ từng team nhớ. [[cloudflare-2025-audit-log-tu-dong]] [[coinbase-2026-control-center-van-hanh-noi-bo]]
2. **Đưa log ra khỏi máy ngay,** và theo dõi cả khi log im lặng. [[slack-2016-syscall-audit]]
3. **Tên event là hợp đồng lâu dài.** Đặt chung cho cả sản phẩm từ đầu. [[harness-2020-audit-log-la-mai-mai]]
4. **Chỉ giữ trường được phép,** và bỏ phần còn lại ở bước đầu tiên. [[cloudflare-2025-audit-log-tu-dong]]
5. **Tài khoản dùng chung làm audit log vô nghĩa.** [[uber-2026-superuser-gateway]]

## Câu hỏi mở
- Bằng chứng log không bị sửa (hash chain, kho chỉ ghi một lần): mới có Coinbase nêu yêu cầu, chưa có nguồn kể cách làm và chi phí.
- Khi pipeline audit nghẽn thì chặn thao tác hay chấp nhận mất log: chưa nguồn nào trả lời.
- Liên hệ: [[bao-mat-ha-tang-va-secret]], [[xac-thuc-va-phan-quyen]], [[data-retention-va-xoa-du-lieu]] (giữ bảy năm gặp quyền được xoá), [[observability-va-monitoring]].
