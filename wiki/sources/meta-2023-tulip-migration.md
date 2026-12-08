---
type: "source"
company: "Meta"
year: 2023
year_note: "Ngày đăng 2023-01-26 (trong URL). Phần 2 của hai bài về Tulip; phần 1 là meta-2022-tulip. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 66)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2023/01/26/data-infrastructure/tulip-modernizing-metas-data-platform/"
tags: "Tulip, Migration, Serialization, Mixed mode, Shadow logger, Rate limit, Reader library, Scribe, Hive Text, JSON, Self-serve migration"
concepts: ["migration-khong-downtime", "pipeline-du-lieu-va-analytics", "quan-ly-fleet-va-migrate-code"]
fulltext: true
---
# Tulip: Modernizing Meta's data platform (2023)

**[[meta]] · 2023 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2023/01/26/data-infrastructure/tulip-modernizing-metas-data-platform/)

> Theo Meta, năm 2023. Biểu đồ tiết kiệm byte trong bài được ngoại suy từ năm logging schema lớn nhất.

## Bối cảnh
- Logger ghi dữ liệu analytics và vận hành tới Scuba, Hive và các pipeline stream qua Scribe, bằng Hive Text Delimited hoặc JSON. Tulip ([[meta-2022-tulip]]) là format binary thay cả hai.
- Không thể đổi mọi producer và consumer cùng lúc. Có hệ thống còn dựa thẳng vào format text trong code ứng dụng, tức là đã xuyên qua abstraction layer serialization.

## Thay đổi chính
Migration chia hai pha: chuẩn bị và thử nghiệm (validate tự động trước khi đổi bất cứ thứ gì, migrate consumer trước producer, làm tay cho vài team quan trọng), rồi scale.
1. **Mixed mode trên cùng một stream Scribe**: payload Tulip có tiền tố hai byte `0x80 0x00`, một chuỗi UTF-8 không hợp lệ, nên reader phân biệt được với Hive Text và JSON mà không phải đổi các format cũ.
2. **Library Reader** nhận cả ba format và trả object có cấu trúc; consumer chuyển sang Reader trước khi migration bắt đầu. Chỗ nào sửa code quá đắt thì consumer có bộ chuyển Tulip ngược về Hive Text hoặc JSON.
3. **Shadow logger** ghi một phần nhỏ row vào bảng riêng, kèm cột format và row ID; một Spark job so các row cùng ID nhưng khác format để bảo đảm nội dung giống hệt.
4. **Rate limiter** và rollout từng phần để dừng ngay nếu có lỗi; CLI loggertail giải mã một stream thành JSON để kiểm bằng mắt.
5. **Pha scale** với hơn 30.000 logging schema: mỗi schema được phân loại theo consumer downstream, chỉ schema mà mọi consumer đã hỗ trợ Tulip mới được chọn. Script tự chọn schema chưa migrate, có tool dò mất dữ liệu, sau cùng chạy hằng ngày theo lịch.
6. **Phần con người**: giao task cho team sớm để có thời gian chuẩn bị, hướng dẫn migration được cập nhật liên tục kèm video demo, nhóm hỗ trợ và office hours.

## Vì sao
- Mixed mode bỏ yêu cầu đổi format nguyên tử, đồng thời cho phép rate limit rollout và chạy shadow logger trên stream thật.
- Reader trả object có cấu trúc thì đổi wire format không còn chạm tới code của consumer.
- Kết quả theo biểu đồ của bài: số logging schema gần như không đổi trong khi số byte được log giảm đáng kể.
- Cái giá theo bài: bộ chuyển format ở consumer tốn CPU, chỉ là cách để kéo phần long tail đi tiếp.

## Bài học cho SWE
- Khi đổi wire format trên một stream có nhiều producer và consumer, cho hai format cùng tồn tại với một tiền tố không thể có trong format cũ, vì đổi đồng loạt là không thể.
- Khi có consumer đọc thẳng format thô, đưa chúng sang một library đọc trả object trước khi đổi producer, vì đó là phần dễ vỡ nhất của migration.
- Khi migration có hàng chục nghìn đơn vị, chỉ tự động chọn những đơn vị mà mọi consumer đã sẵn sàng, vì chọn sai một schema là mất dữ liệu ở phía đọc.

## Liên quan
- [[migration-khong-downtime]] · [[pipeline-du-lieu-va-analytics]] · [[quan-ly-fleet-va-migrate-code]]
- [[meta-2022-tulip]] · [[meta-2019-scribe]]
