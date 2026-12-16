---
type: "source"
company: "Meta"
year: 2025
year_note: "Bài đăng 2025-02-04 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 80)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2025/02/04/security/data-logs-the-latest-evolution-in-metas-access-tools/"
tags: "Data logs, Download Your Information, Hive, Batching, Core Workflow Service, Data warehouse, Privacy"
concepts: ["pipeline-du-lieu-va-analytics", "batching-va-round-trip"]
fulltext: true
---
# Data logs: the latest evolution in Meta's access tools (2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2025/02/04/security/data-logs-the-latest-evolution-in-metas-access-tools/)

> Số liệu là theo Meta, năm 2025.

## Bối cảnh
- Từ 2/2024, Meta đưa **data logs** vào công cụ Download Your Information (DYI): mỗi entry là một row Hive đã được định dạng để người dùng đọc hiểu (ví dụ nội dung đã xem trên Facebook).
- Data warehouse chạy Hive, thiết kế cho ít query lớn, không chịu nổi tần suất query của production (hàng tỉ query mỗi giây nhờ cache). Hive table được partition theo ngày giờ, nên lấy dữ liệu của một user phải quét mọi row của mọi partition. Với hơn 3 tỉ user hằng tháng, khoảng 99,999999967% row phải xử lý là không liên quan.

## Thay đổi chính
Meta xem xét ba thiết kế:
1. **Chạy query riêng cho từng yêu cầu DYI**: loại, vì mỗi request quét cả table và chi phí tăng tuyến tính theo số request.
2. **Cache data logs vào hệ thống online có index theo user**: loại, vì chi phí tính toán và lưu trữ khi copy dữ liệu không đền bù bằng hiệu quả của cache.
3. **Batch nhiều request vào một lần quét** (được chọn, mất nhiều năm đầu tư hạ tầng):
   - Một job theo lịch gom các yêu cầu data logs trong khoảng thời gian ngắn thành một batch và đưa vào hệ thống xây trên **Core Workflow Service**.
   - Danh sách user ID của batch được copy vào một Hive table mới; mỗi data logs table có một worker task lấy metadata cách query, rồi tạo task theo từng partition để quét và lọc theo danh sách user.

## Vì sao
- Batch chia chi phí quét toàn table cho nhiều user. Theo bài, dù batch nhỏ so với tổng user, đã có đủ hiệu quả và hiệu năng đủ dự đoán để các team hạ tầng chấp nhận.
- Core Workflow Service cung cấp bảo đảm cho task chạy dài nhiều bước với hiệu năng và độ tin cậy dự đoán được.
- Bài nêu các nguyên tắc bắt buộc khi trình bày dữ liệu: minh bạch và dễ hiểu cho người dùng.
- Cái giá: người dùng phải chờ batch chạy theo lịch thay vì có kết quả tức thì; bài không nêu thời gian chờ hay thông số quy mô.

## Bài học cho SWE
- Khi cần truy xuất theo một user trong data warehouse được partition theo thời gian, gom nhiều yêu cầu vào một lần quét (vì chi phí quét cố định, chia cho cả batch, còn query riêng lẻ tăng tuyến tính).
- Khi hai phương án đơn giản đều quá đắt, cân nhắc đổi mô hình từ tức thì sang theo batch có lịch (vì latency tăng chấp nhận được đổi lấy chi phí dự đoán được).

## Liên quan
- [[pipeline-du-lieu-va-analytics]] · [[batching-va-round-trip]]
- [[meta-2009-hive]] · [[meta-2014-data-warehouse-300-pb]] · [[meta-2023-automating-data-removal]]
