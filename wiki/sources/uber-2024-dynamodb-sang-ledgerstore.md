---
type: "source"
company: "Uber"
year: 2024
year_note: "Ngày trên trang: 2024-04-11."
stage: "4. Điều chỉnh"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.uber.com/blog/migrating-from-dynamodb-to-ledgerstore/"
tags: "Backfill, Shadow validation, Spark, Rate control, Ledger"
concepts: ["migration-khong-downtime", "ledger-va-doi-soat-tien"]
fulltext: true
---
# Chuyển hơn một nghìn tỉ bản ghi sổ cái, và cách biết khi nào là đủ đúng (Uber, 2024)

**[[uber]] · 2024 · 4. Điều chỉnh · Độ khó: Nâng cao** — [bài gốc](https://www.uber.com/blog/migrating-from-dynamodb-to-ledgerstore/)

> Số liệu là theo Uber, 2024.

## Bối cảnh
Gulfstream, nền tảng thanh toán ra đời năm 2017, dùng DynamoDB. Vì đắt, DynamoDB chỉ giữ 12 tuần gần nhất, phần cũ nằm ở blob store. Tới 2021 dữ liệu ở ba nơi. Đích là một kho duy nhất, LedgerStore: 1,2 PB bản ghi (đã nén) và 0,5 PB index.

## Hai kiểu kiểm tra bù cho nhau
- **Shadow validation:** so response cũ với response lấy từ LedgerStore trên traffic thật. Nó thử luôn được tải, latency và code đọc mới. Nhưng traffic thật chủ yếu chạm dữ liệu gần đây.
- **Offline validation:** so toàn bộ LedgerStore với bản dump bằng Spark, có job so **760 tỉ bản ghi**. Nó bắt được lỗi trong cold data. Bản ghi thiếu được backfill thêm, rồi so lại.

## Đặt cả mức trên cho độ đúng
Mục tiêu là từ 99,99% tới **99,9999%**, và không cố hơn. Lý do:
- Ở 1.000 phép so mỗi giây, xác nhận sáu số 9 mất hơn một ngày; bảy số 9 mất 12 ngày.
- Index trễ vài giây tạo ra báo lệch giả.
- Có mức trên thì được phép bỏ qua vấn đề nhỏ hơn nó nhiều lần.

Uber chấp nhận có thể còn hơn một triệu bản ghi lỗi, vì khoản tiết kiệm lớn hơn chi phí đó.

## Cách chạy backfill
1. Chia thành lô vài phút, mỗi lô idempotent và ghi thống kê ra file.
2. Tăng tốc từng nấc, tìm bottleneck rồi mới tăng tiếp.
3. Tự chỉnh tốc độ kiểu tăng cộng, giảm nhân theo sức khoẻ hệ thống, luôn có trần.
4. Có nút dừng khẩn. Đang có incident thì dừng, kể cả khi backfill không phải nguyên nhân.
5. Bản ghi hỏng để riêng và theo dõi tỉ lệ; tỉ lệ cao thì dừng để tìm bug.

Log cũng phải rate limit, nếu không backfill làm nghẽn hệ thống log.

## Cutover
Bật dần trong vài tuần, thiếu thì đọc lại từ DynamoDB. Từng dòng log fallback được kiểm trước khi bỏ fallback. DynamoDB còn được giữ thêm một tháng, rồi backup lần cuối và xoá.

## Cái giá
Cả việc mất hai năm, không có downtime.

## Bài học cho SWE
- Khi đặt mục tiêu độ đúng cho migration thì tính thời gian cần để đo được nó (vì thêm một số 9 là thời gian đo tăng gấp mười).
- Khi chỉ có shadow traffic thì thêm một lượt so toàn bộ (vì traffic thật hầu như không đọc dữ liệu cũ).

## Liên quan
- [[migration-khong-downtime]] · [[ledger-va-doi-soat-tien]]
- [[uber-2024-ledgerstore-index]] (phần một: thiết kế index)
