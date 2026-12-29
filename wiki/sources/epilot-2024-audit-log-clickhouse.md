---
type: "source"
company: "epilot"
year: 2024
year_note: "`datePublished` 2024-11-26."
stage: "2. Tăng trưởng"
difficulty: "Cơ bản"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://dev.to/epilot/building-a-scalable-audit-log-system-with-aws-and-clickhouse-jn5"
tags: "Audit log, SQS, Lambda, ClickHouse, API Gateway, OpenAPI, Middleware"
concepts: ["audit-log-va-compliance"]
fulltext: true
---
# epilot dựng audit log từ event của API Gateway (epilot, 2024)

**[[epilot]] · 2024 · 2. Tăng trưởng · Độ khó: Cơ bản** — [bài gốc](https://dev.to/epilot/building-a-scalable-audit-log-system-with-aws-and-clickhouse-jn5)

> Theo epilot, 2024. Bài không nêu lưu lượng, chi phí hay incident nào.

## Bối cảnh
Một khách báo cấu hình workflow biến mất và hỏi ai đã xoá. Kỹ sư mở log ứng dụng: phần lớn log ở production không bật, phần có bật thì chỉ sample khoảng **10%** traffic. Không đủ để trả lời.

## Luồng một event
1. Middleware `withAuditLog` bọc handler của service, lấy event của API Gateway: ai gọi, payload, IP, header.
2. Middleware bỏ qua GET, trừ khi service đăng ký ghi, rồi đẩy event vào SQS.
3. Một Lambda kiểm tra, bổ sung thông tin từ OpenAPI và đổi sang format chung.
4. ClickHouse lưu; ứng dụng chỉ đọc, không sửa.
5. Một service riêng cho khách tìm và lọc, kèm câu mô tả dễ đọc soạn riêng theo từng service.

## Vì sao chọn vậy
- **SQS** tách việc ghi log khỏi request, nên người dùng không phải chờ. Họ có xem EventBridge và Kinesis, rồi chọn SQS vì chỉnh được batch và throughput.
- **ClickHouse** đã chạy cho data lake của họ, và lọc bằng SQL dễ hơn nhiều so với DynamoDB.
- **Middleware** vì mọi service đã dùng chung một thư viện middleware. Thêm audit log chỉ còn là một dòng và một quyền gửi SQS.

## Cái giá
- Bỏ GET nghĩa là mặc định không biết ai đã **xem** dữ liệu. Ghi cả GET thì Lambda có thể chiếm phần concurrency của service khác.
- Một độc giả bình luận dưới bài: ClickHouse mặc định vẫn sửa được dữ liệu. Muốn làm bằng chứng cho kiểm toán thì cần thêm kho chỉ ghi thêm hoặc hash chain.
- GDPR cho khách quyền yêu cầu xoá, nên vẫn phải có đường xoá hết log của một khách.

## Bài học cho SWE
- Khi cần trả lời "ai đã làm" thì đừng dựa vào log ứng dụng (vì log đó bị sample và thiếu trường).
- Khi nhiều team phải ghi audit thì gắn vào middleware chung (vì mỗi team tự làm sẽ lệch nhau).

## Liên quan
- [[audit-log-va-compliance]]
- [[cloudflare-2025-audit-log-tu-dong]] (cùng ý tưởng bắt ở gateway, ở quy mô lớn hơn nhiều)
